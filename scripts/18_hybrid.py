"""Step 18: S1+S2 hybrid (vmwe/systems/s1_s2.py) on the 5-fold yardstick and on dev. Never reads test.

Needs results/s2_probs/ from scripts/17 (Colab). Runs locally on CPU (~30 min) because the
features need the background database. Variants (see vmwe/systems/s1_s2.py): feat, full,
full30, full10, each with LR and HGB. The frozen S1 models are neither read nor written.
Outputs: results/cv/s1h-<variant>-<kind>/, results/hybrid/dev/<variant>-<kind>/,
results/hybrid/summary.md, models/s1h_<variant>_<kind>.joblib.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from vmwe import load_config
from vmwe.background import BackgroundStats
from vmwe.cupt import load_split, write_cupt
from vmwe.cv import K, parse_counts, prf, score_folds, split
from vmwe.dictionary import build_s1_lexicon, kfold_s1_lexicons
from vmwe.evaluate import run_official
from vmwe.systems.s1_hybrid import choose_threshold, make_model, predict_mwes
from vmwe.systems.s1_s2 import VARIANTS, columns, hybrid_rows, included, load_probs

KINDS = ("lr", "hgb")
SYSTEMS = [(v, k) for v in VARIANTS for k in KINDS]
TAG = ""  # "_smoke" with --limit: every output path gets this suffix


def fit_predict(train_df, table, variant, kind, seed) -> np.ndarray:
    cols = columns(variant)
    fit = train_df[included(train_df, variant)]
    model = make_model(kind, seed, VARIANTS[variant]).fit(fit[cols], fit["label"])
    proba = model.predict_proba(table[cols])[:, 1]
    proba[~included(table, variant)] = 0.0  # candidates this variant does not generate
    return model, proba


def frame(rows) -> pd.DataFrame:
    return pd.DataFrame(rows).sort_values(["sent_idx", "token_ids"]).reset_index(drop=True)


def cv_tables(cfg, bg, train, probs_dir: Path) -> list[pd.DataFrame]:
    fold_p = {f: load_probs(probs_dir / f"fold{f}.parquet", "train") for f in range(K)}
    pair_p = {}
    for a in range(K):
        for b in range(a + 1, K):
            pair_p[a, b] = load_probs(probs_dir / f"pair{a}{b}.parquet", "train")
    tables = []
    for fold in range(K):
        outer = [i for i in range(len(train)) if i % K != fold]
        rest = [train[i] for i in outer]
        rows = []
        for idx, lex in kfold_s1_lexicons(cfg, rest, 5):
            glob = [outer[i] for i in idx]
            probs = [pair_p[tuple(sorted((fold, g % K)))][g] for g in glob]
            rows += hybrid_rows([train[g] for g in glob], cfg, lex, bg, probs, sent_offset=idx)
        inner = frame(rows)
        held_idx = list(range(fold, len(train), K))
        table = pd.DataFrame(hybrid_rows([train[g] for g in held_idx], cfg, build_s1_lexicon(cfg, rest),
                                         bg, [fold_p[fold][g] for g in held_idx]))
        for variant, kind in SYSTEMS:
            table[f"p_{variant}_{kind}"] = fit_predict(inner, table, variant, kind, cfg["seed"])[1]
        tables.append(table)
        print(f"fold {fold}: {len(table):,} held-out candidates "
              f"({int(table.s2_only.sum()):,} from S2 only)", flush=True)
    return tables


def run_cv(cfg, train, tables, light) -> None:
    out = Path(cfg["paths"]["results_dir"]) / "cv"
    for variant, kind in SYSTEMS:
        col = f"p_{variant}_{kind}"
        preds, thresholds = [], []
        for fold in range(K):
            others, sentences = [], []
            for j in range(K):
                if j != fold:
                    others.append(tables[j].assign(sent_idx=tables[j].sent_idx + len(sentences)))
                    sentences += split(train, j)[1]
            other = pd.concat(others, ignore_index=True)
            threshold, _ = choose_threshold(other, other[col].to_numpy(), sentences, light)
            thresholds.append(threshold)
            preds.append(predict_mwes(tables[fold], tables[fold][col].to_numpy(), threshold,
                                      len(split(train, fold)[1]), light))
        name = f"S1+S2 {variant} ({kind.upper()})"
        report = score_folds(cfg, train, preds, out / f"s1h-{variant}-{kind}{TAG}", name)
        print(report + f"thresholds per fold: {thresholds}\n", flush=True)


def run_dev(cfg, bg, train, dev, probs_dir: Path, light) -> None:
    fold_p = {f: load_probs(probs_dir / f"fold{f}.parquet", "train") for f in range(K)}
    full = load_probs(probs_dir / "full.parquet", "dev")
    rows = []
    for held, lex in kfold_s1_lexicons(cfg, train, 5):
        rows += hybrid_rows([train[g] for g in held], cfg, lex, bg, [fold_p[g % K][g] for g in held],
                            sent_offset=held)
    train_df = frame(rows)
    dev_df = pd.DataFrame(hybrid_rows(dev, cfg, build_s1_lexicon(cfg, train), bg,
                                      [full[i] for i in range(len(dev))]))
    print(f"dev: {len(dev_df):,} candidates ({int(dev_df.s2_only.sum()):,} from S2 only), "
          f"{int(dev_df.label.sum())} positives", flush=True)
    results = Path(cfg["paths"]["results_dir"]) / f"hybrid{TAG}" / "dev"
    work = Path(cfg["paths"]["processed_dir"])
    gold, known = work / f"hybrid{TAG}_dev_gold.cupt", work / f"hybrid{TAG}_dev_train.cupt"
    write_cupt(gold, dev)
    write_cupt(known, train)
    models = Path(cfg["paths"]["models_dir"])
    for variant, kind in SYSTEMS:
        model, proba = fit_predict(train_df, dev_df, variant, kind, cfg["seed"])
        threshold, curve = choose_threshold(dev_df, proba, dev, light)
        out_dir = results / f"{variant}-{kind}"
        out_dir.mkdir(parents=True, exist_ok=True)
        write_cupt(out_dir / "pred.cupt", dev, predict_mwes(dev_df, proba, threshold, len(dev), light))
        run_official(cfg, gold.resolve(), (out_dir / "pred.cupt").resolve(), out_dir, known.resolve())
        pd.DataFrame(curve, columns=["threshold", "P", "R", "F1"]).to_csv(out_dir / "threshold_curve.csv",
                                                                          index=False)
        joblib.dump({"model": model, "threshold": threshold, "kind": kind, "variant": variant,
                     "columns": columns(variant)}, models / f"s1h_{variant}_{kind}{TAG}.joblib")
        dev_df[f"p_{variant}_{kind}"] = proba
        print(f"dev {variant}-{kind}: threshold {threshold:.3f}", flush=True)
    dev_df.to_parquet(work / f"hybrid{TAG}_dev.parquet", index=False)  # for scripts/19


def cv_row(path: Path) -> dict[str, tuple[str, str, str]]:
    """group -> (P, R, F1) strings from a cv summary.md."""
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| (\S+) \| \d+ \| \d+ \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", line)
        if m:
            rows[m.group(1)] = m.groups()[1:]
    return rows


def summary(cfg) -> str:
    res = Path(cfg["paths"]["results_dir"])
    names = {"S1-LR": "s1-lr", "S1-HGB": "s1-hgb", "S2": "s2"}
    names |= {f"S1+S2 {v} ({k.upper()})": f"s1h-{v}-{k}{TAG}" for v, k in SYSTEMS}
    groups = ["all", "seen", "unseen", "discontinuous", "VID", "LVC.full"]
    lines = ["# S1+S2 hybrid: comparison (train 5-fold yardstick and dev; test not used)", "",
             "## 5-fold cross-validation on train (MWE-based F1; unseen also P/R)", "",
             "| System | " + " | ".join(groups) + " | unseen P | unseen R |", "|---" * (len(groups) + 3) + "|"]
    for name, d in names.items():
        path = res / "cv" / d / "summary.md"
        if path.exists():
            r = cv_row(path)
            lines.append(f"| {name} | " + " | ".join(r[g][2] for g in groups)
                         + f" | {r['unseen'][0]} | {r['unseen'][1]} |")
    dev_paths = {"S1-LR": res / "s1/dev/lr", "S1-HGB": res / "s1/dev/hgb", "S2": res / "s2/dev"}
    dev_paths |= {f"S1+S2 {v} ({k.upper()})": res / f"hybrid{TAG}/dev/{v}-{k}" for v, k in SYSTEMS}
    lines += ["", "## Dev (official evaluator; thresholds of S1 and S1+S2 chosen on dev)", "",
              "| System | " + " | ".join(groups) + " | unseen P | unseen R |", "|---" * (len(groups) + 3) + "|"]
    for name, path in dev_paths.items():
        if (path / "score.txt").exists():
            counts = parse_counts((path / "score.txt").read_text(encoding="utf-8"))
            f1 = [f"{100 * prf(counts[g])[2]:.2f}" for g in groups]
            p, r, _ = prf(counts["unseen"])
            lines.append(f"| {name} | " + " | ".join(f1) + f" | {100 * p:.2f} | {100 * r:.2f} |")
    return "\n".join(lines) + "\n"


def cv_bootstrap(cfg, train) -> str:
    """Paired sentence bootstrap of overall MWE F1 on the pooled fold predictions."""
    from vmwe.bootstrap import bootstrap_f1, f1, sentence_counts
    from vmwe.cupt import read_cupt

    res = Path(cfg["paths"]["results_dir"]) / "cv"
    names = {"S1-HGB": "s1-hgb", "S2": "s2"} | {f"{v}-{k}": f"s1h-{v}-{k}{TAG}" for v, k in SYSTEMS}
    gold = [s for f in range(K) for s in split(train, f)[1]]
    counts = {n: sentence_counts(gold, [s for f in range(K) for s in read_cupt(res / d / f"fold{f}" / "pred.cupt")])
              for n, d in names.items()}
    boot = bootstrap_f1(counts)
    pairs = [(f"{v}-{k}", "S1-HGB") for v, k in SYSTEMS] + [(f"{v}-{k}", "S2") for v, k in SYSTEMS]
    pairs += [("full-hgb", "full-lr"), ("full-hgb", "feat-hgb"), ("full-lr", "feat-lr")]
    lines = ["# Paired bootstrap on the 5-fold predictions (overall MWE F1, 10,000 sentence resamples)", "",
             f"Sentences: {len(gold):,}. 95% percentile intervals.", "",
             "| A | B | F1(A) - F1(B) | 95% interval |", "|---|---|---|---|"]
    for a, b in pairs:
        point = 100 * (f1(counts[a].sum(0)) - f1(counts[b].sum(0)))
        lo, hi = 100 * np.percentile(boot[a] - boot[b], [2.5, 97.5])
        lines.append(f"| {a} | {b} | {point:+.2f} | [{lo:+.2f}, {hi:+.2f}] |")
    return "\n".join(lines) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--stage", choices=("cv", "dev", "bootstrap", "all"), default="all")
    ap.add_argument("--reuse", action="store_true", help="cv: reuse the cached fold tables")
    ap.add_argument("--limit", type=int, help="smoke test: first N train sentences, results/s2_probs_smoke")
    args = ap.parse_args()
    global TAG
    cfg = load_config()
    light = set(cfg["light_verbs"])
    train, dev = load_split(cfg, "train"), load_split(cfg, "dev")
    if args.limit:
        train, dev, TAG = train[:args.limit], dev[:64], "_smoke"
    probs_dir = Path(cfg["paths"]["results_dir"]) / f"s2_probs{TAG}"
    bg = BackgroundStats(Path(cfg["paths"]["background_db"]))
    work = Path(cfg["paths"]["processed_dir"]) / "cv"
    work.mkdir(parents=True, exist_ok=True)

    if args.stage in ("cv", "all"):
        cache = [work / f"s1h{TAG}_fold{f}.parquet" for f in range(K)]
        if args.reuse and all(p.exists() for p in cache):
            tables = [pd.read_parquet(p) for p in cache]
        else:
            tables = cv_tables(cfg, bg, train, probs_dir)
            for table, path in zip(tables, cache):
                table.to_parquet(path, index=False)
        run_cv(cfg, train, tables, light)
    if args.stage in ("dev", "all"):
        run_dev(cfg, bg, train, dev, probs_dir, light)
    out = Path(cfg["paths"]["results_dir"]) / f"hybrid{TAG}"
    out.mkdir(parents=True, exist_ok=True)
    if args.stage in ("bootstrap", "all"):
        boot = cv_bootstrap(cfg, train)
        (out / "bootstrap.md").write_text(boot, encoding="utf-8")
        print(boot)
    report = summary(cfg)
    (out / "summary.md").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
