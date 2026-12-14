"""Step 19: decision-stage experiments on the S1+S2 hybrid tables of scripts/18. Never reads test.

  A1 split thresholds: one threshold for candidates seen in training, another for unseen ones
     (on the yardstick each fold's pair is chosen on the other folds; on dev, on dev itself).
  A2 S2 category: unseen candidates take VID / LVC.full from BERTurk's tag probabilities
     instead of the light-verb rule (seen candidates keep their training majority category).

The classifiers and their probabilities are those of scripts/18; only the decision changes.
Outputs: results/hybrid/exp/{cv,dev}/<system>-<setting>/, results/hybrid/exp/summary.md.
"""

from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd

from vmwe import load_config
from vmwe.categorize import categorize
from vmwe.cupt import MWE, load_split, write_cupt
from vmwe.cv import K, parse_counts, prf, score_folds, split
from vmwe.evaluate import run_official
from vmwe.predict import resolve
from vmwe.systems.s1_s2 import VARIANTS

GRID = np.round(np.arange(0.05, 0.96, 0.025), 3)
SETTINGS = {"base": (False, False), "a1": (True, False), "a2": (False, True), "a1a2": (True, True)}
GROUPS = ["all", "seen", "unseen", "discontinuous", "VID", "LVC.full"]


class Decider:
    """Fast repeated decisions over one candidate table (one row per candidate)."""

    def __init__(self, df: pd.DataFrame, sentences, light: set[str]):
        self.sent = df["sent_idx"].to_numpy()
        self.ids = [tuple(int(i) for i in t.split()) for t in df["token_ids"]]
        self.seen = df["seen"].to_numpy() == 1
        rows = df.to_dict("records")
        self.rule_cat = [categorize(r, light) for r in rows]
        s2_cat = np.where(df["s2_vid_share"].to_numpy() >= 0.5, "VID", "LVC.full")
        self.s2_cat = [c if s else s2 for c, s, s2 in zip(self.rule_cat, self.seen, s2_cat)]
        self.gold = [{m.token_ids for m in s.gold_mwes()} for s in sentences]
        self.n = len(sentences)

    def predict(self, proba, t_seen, t_unseen, s2_category=False) -> list[list[MWE]]:
        accept = np.where(self.seen, proba >= t_seen, proba >= t_unseen)
        cats = self.s2_cat if s2_category else self.rule_cat
        per_sent: dict[int, list] = {}
        for r in np.flatnonzero(accept):
            per_sent.setdefault(self.sent[r], []).append((self.ids[r], cats[r], float(proba[r])))
        return [resolve(per_sent.get(i, [])) for i in range(self.n)]

    def f1(self, proba, t_seen, t_unseen) -> float:
        tp = n_pred = n_gold = 0
        for gold, pred in zip(self.gold, self.predict(proba, t_seen, t_unseen)):
            got = {m.token_ids for m in pred}
            tp += len(gold & got)
            n_pred += len(got)
            n_gold += len(gold)
        return 2 * tp / max(n_pred + n_gold, 1)

    def choose(self, proba, split_thresholds: bool) -> tuple[float, float]:
        """Best single threshold; with `split_thresholds`, coordinate ascent from it."""
        single = max(GRID, key=lambda t: self.f1(proba, t, t))
        t_s = t_u = float(single)
        if split_thresholds:
            for _ in range(2):
                t_u = float(max(GRID, key=lambda t: self.f1(proba, t_s, t)))
                t_s = float(max(GRID, key=lambda t: self.f1(proba, t, t_u)))
        return t_s, t_u


def systems() -> list[str]:
    return [f"{v}_{k}" for v in VARIANTS for k in ("lr", "hgb")]


def run_cv(cfg, train, light, out: Path) -> dict[str, str]:
    work = Path(cfg["paths"]["processed_dir"]) / "cv"
    tables = [pd.read_parquet(work / f"s1h_fold{f}.parquet") for f in range(K)]
    held = [split(train, f)[1] for f in range(K)]
    deciders = [Decider(t, h, light) for t, h in zip(tables, held)]
    others = []
    for f in range(K):  # the other folds' tables as one, for choosing thresholds
        parts, sents = [], []
        for j in range(K):
            if j != f:
                parts.append(tables[j].assign(sent_idx=tables[j].sent_idx + len(sents)))
                sents += held[j]
        others.append(Decider(pd.concat(parts, ignore_index=True), sents, light))
    log = {}
    for system in systems():
        col = "p_" + system
        by_split = {sp: [others[f].choose(_proba(tables, f, col), sp) for f in range(K)]
                    for sp in (False, True)}
        chosen = {s: by_split[sp] for s, (sp, _) in SETTINGS.items()}
        for setting, (split_, s2cat) in SETTINGS.items():
            preds = [deciders[f].predict(tables[f][col].to_numpy(), *chosen[setting][f], s2cat)
                     for f in range(K)]
            name = f"{system}-{setting}"
            score_folds(cfg, train, preds, out / name, f"S1+S2 {name}")
            log[name] = ", ".join(f"{a:.3f}/{b:.3f}" for a, b in chosen[setting])
        print(f"cv {system}: done", flush=True)
    return log


def _proba(tables, f, col) -> np.ndarray:
    return np.concatenate([tables[j][col].to_numpy() for j in range(K) if j != f])


def run_dev(cfg, train, light, out: Path) -> dict[str, str]:
    work = Path(cfg["paths"]["processed_dir"])
    dev = load_split(cfg, "dev")
    df = pd.read_parquet(work / "hybrid_dev.parquet")
    gold, known = work / "hybrid_dev_gold.cupt", work / "hybrid_dev_train.cupt"
    decider = Decider(df, dev, light)
    log = {}
    for system in systems():
        proba = df["p_" + system].to_numpy()
        for setting, (split_, s2cat) in SETTINGS.items():
            t = decider.choose(proba, split_)
            name = f"{system}-{setting}"
            (out / name).mkdir(parents=True, exist_ok=True)
            write_cupt(out / name / "pred.cupt", dev, decider.predict(proba, *t, s2cat))
            run_official(cfg, gold.resolve(), (out / name / "pred.cupt").resolve(), out / name,
                         known.resolve())
            log[name] = f"{t[0]:.3f}/{t[1]:.3f}"
    return log


def scores(path: Path) -> dict[str, tuple[float, float, float]]:
    """group -> (P, R, F1) in percent, from an evaluator report or a cv summary.md."""
    text = path.read_text(encoding="utf-8")
    if path.name == "summary.md":
        out = {}
        for m in re.finditer(r"\| (\S+) \| \d+ \| \d+ \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", text):
            out[m.group(1)] = tuple(float(x) for x in m.groups()[1:])
        return out
    counts = parse_counts(text)
    return {g: tuple(100 * x for x in prf(counts[g])) for g in GROUPS}


def table(paths: dict[str, Path], thresholds: dict[str, str], title: str) -> list[str]:
    lines = [f"## {title}", "", "| System | " + " | ".join(GROUPS)
             + " | unseen P | unseen R | thresholds seen/unseen |", "|---" * (len(GROUPS) + 4) + "|"]
    for name, path in paths.items():
        sc = scores(path)
        lines.append(f"| {name} | " + " | ".join(f"{sc[g][2]:.2f}" for g in GROUPS)
                     + f" | {sc['unseen'][0]:.2f} | {sc['unseen'][1]:.2f} | {thresholds[name]} |")
    return lines + [""]


def labelled_counts(gold, pred) -> np.ndarray:
    """Per sentence (tp, predicted, gold) where a match needs the same tokens and category."""
    rows = []
    for g, q in zip(gold, pred):
        gs = {(m.token_ids, m.category) for m in g.gold_mwes()}
        ps = {(m.token_ids, m.category) for m in q.gold_mwes()}
        rows.append((len(gs & ps), len(ps), len(gs)))
    return np.array(rows, dtype=float)


def bootstrap(cfg, train) -> str:
    """Paired sentence bootstrap on the pooled yardstick predictions (10,000 resamples)."""
    from vmwe.bootstrap import bootstrap_f1, f1, sentence_counts
    from vmwe.cupt import read_cupt

    res = Path(cfg["paths"]["results_dir"]) / "hybrid" / "exp" / "cv"
    gold = [s for f in range(K) for s in split(train, f)[1]]
    pred = {n: [s for f in range(K) for s in read_cupt(res / n / f"fold{f}" / "pred.cupt")]
            for n in ("full_hgb-base", "full_hgb-a2", "full30_hgb-base", "full10_hgb-base",
                      "full_lr-base", "full_lr-a2", "full_hgb-a1")}
    tests = [("unlabelled", "full30_hgb-base", "full_hgb-base", sentence_counts),
             ("unlabelled", "full10_hgb-base", "full_hgb-base", sentence_counts),
             ("unlabelled", "full_hgb-a1", "full_hgb-base", sentence_counts),
             ("labelled", "full_hgb-a2", "full_hgb-base", labelled_counts),
             ("labelled", "full_lr-a2", "full_lr-base", labelled_counts)]
    lines = ["# Paired bootstrap of the decision-stage experiments (yardstick predictions)", "",
             f"Sentences: {len(gold):,}; 10,000 resamples; 95% percentile interval.",
             "unlabelled = official global MWE F1 (category ignored); labelled = tokens and category must match.", "",
             "| F1 | A | B | F1(A) - F1(B) | 95% interval |", "|---|---|---|---|---|"]
    for kind, a, b, fn in tests:
        counts = {a: fn(gold, pred[a]), b: fn(gold, pred[b])}
        boot = bootstrap_f1(counts)
        point = 100 * (f1(counts[a].sum(0)) - f1(counts[b].sum(0)))
        lo, hi = 100 * np.percentile(boot[a] - boot[b], [2.5, 97.5])
        lines.append(f"| {kind} | {a} | {b} | {point:+.2f} | [{lo:+.2f}, {hi:+.2f}] |")
    return "\n".join(lines) + "\n"


def main() -> None:
    import sys

    cfg = load_config()
    light = set(cfg["light_verbs"])
    train = load_split(cfg, "train")
    out = Path(cfg["paths"]["results_dir"]) / "hybrid" / "exp"
    if "--bootstrap" in sys.argv:  # only the significance tests, on saved predictions
        report = bootstrap(cfg, train)
        (out / "bootstrap.md").write_text(report, encoding="utf-8")
        print(report)
        return
    cv_log = run_cv(cfg, train, light, out / "cv")
    dev_log = run_dev(cfg, train, light, out / "dev")

    lines = ["# S1+S2 hybrid: decision-stage experiments (A1 split thresholds, A2 S2 category)", "",
             "Settings: base = single threshold, light-verb category rule; a1 = separate thresholds for",
             "seen/unseen candidates; a2 = S2 category for unseen candidates; a1a2 = both.",
             "Yardstick thresholds are chosen on the other folds (per-fold pairs listed); dev thresholds on dev.", ""]
    for name, log in (("cv", cv_log), ("dev", dev_log)):
        file = "summary.md" if name == "cv" else "score.txt"
        title = "5-fold yardstick on train" if name == "cv" else "Dev"
        lines += table({n: out / name / n / file for n in log}, log, title)
    (out / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
