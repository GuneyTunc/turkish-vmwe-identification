"""Step 10: S1 improvement experiments on dev (never reads test).

Crosses {train lexicon, train lexicon + Vikisözlük idioms} with {one threshold, separate
thresholds for seen and unseen types}. Scores come from the official evaluator. Because the
thresholds are tuned on dev, each setting is also scored by cross-validation over dev sentences
(thresholds chosen on 4 folds, applied to the 5th), repeated 50 times.
Does not touch models/ or results/s1/. Output: results/experiments/.
"""

from __future__ import annotations

import importlib
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

from vmwe import load_config
from vmwe.background import BackgroundStats
from vmwe.candidates import generate
from vmwe.cupt import load_split, write_cupt
from vmwe.dictionary import load_dictionary
from vmwe.evaluate import run_official
from vmwe.features import CATEGORICAL, NUMERIC, build_rows
from vmwe.lexicon import build_train_lexicon, kfold_lexicons
from vmwe.predict import resolve
from vmwe.systems.s1_hybrid import make_model, predict_mwes

parse_scores = importlib.import_module("06_train_s1").parse_scores
THRESHOLDS = np.round(np.arange(0.05, 0.96, 0.025), 3)
REPEATS, FOLDS = 50, 5


def features(cfg, bg, train, dev, items):
    max_dist = cfg["candidates"]["lexicon_max_depth"]
    rows = []
    for held, lex in kfold_lexicons(train, 5, max_dist):
        lex.add_dictionary(items)
        sents = [train[i] for i in held]
        rows += build_rows(sents, generate(sents, cfg, lex), lex, bg, cfg, sent_offset=held)
    train_df = pd.DataFrame(rows).sort_values(["sent_idx", "token_ids"]).reset_index(drop=True)
    lex = build_train_lexicon(train, max_dist)
    lex.add_dictionary(items)
    return train_df, pd.DataFrame(build_rows(dev, generate(dev, cfg, lex), lex, bg, cfg))


def count_table(df, proba, mask, dev):
    """(true positives, predictions) per threshold and sentence for the candidates in `mask`."""
    gold = [{m.token_ids for m in s.gold_mwes()} for s in dev]
    per_sent = defaultdict(list)
    for si, ids, p, keep in zip(df.sent_idx, df.token_ids, proba, mask):
        if keep:
            per_sent[si].append((tuple(map(int, ids.split())), "", float(p)))
    tp = np.zeros((len(THRESHOLDS), len(dev)))
    n = np.zeros_like(tp)
    for si, scored in per_sent.items():
        score = {ids: p for ids, _, p in scored}
        for m in resolve(scored):  # greedy by score, so thresholding survivors is equivalent
            ok = score[m.token_ids] >= THRESHOLDS
            n[:, si] += ok
            tp[:, si] += ok & (m.token_ids in gold[si])
    return tp, n


def best_thresholds(tables, sentences, n_gold):
    """Indices into THRESHOLDS (one per table) maximising F1 on `sentences`."""
    tp = n = np.zeros(())
    for k, (t_tp, t_n) in enumerate(tables):
        shape = [1] * len(tables)
        shape[k] = len(THRESHOLDS)
        tp = tp + t_tp[:, sentences].sum(1).reshape(shape)
        n = n + t_n[:, sentences].sum(1).reshape(shape)
    f = 2 * tp / np.maximum(n + n_gold[sentences].sum(), 1)
    return np.unravel_index(np.argmax(f), f.shape)


def cross_validated_f1(tables, n_gold, seed):
    rng = np.random.default_rng(seed)
    scores = []
    for _ in range(REPEATS):
        order = rng.permutation(len(n_gold))
        tp = n = 0.0
        for fold in range(FOLDS):
            held = order[fold::FOLDS]
            rest = np.setdiff1d(order, held)
            for (t_tp, t_n), i in zip(tables, best_thresholds(tables, rest, n_gold)):
                tp += t_tp[i, held].sum()
                n += t_n[i, held].sum()
        scores.append(200 * tp / (n + n_gold.sum()))
    return float(np.mean(scores)), float(np.std(scores))


def main() -> None:
    cfg = load_config()
    light = set(cfg["light_verbs"])
    data_dir = Path(cfg["paths"]["parseme_dir"])
    out_root = Path(cfg["paths"]["results_dir"]) / "experiments"
    train, dev = load_split(cfg, "train"), load_split(cfg, "dev")
    bg = BackgroundStats(Path(cfg["paths"]["background_db"]))
    items = load_dictionary(Path(cfg["paths"]["lexicon_dir"]) / "viki_deyimler.jsonl")
    n_gold = np.array([len(s.gold_mwes()) for s in dev])

    cols = ["MWE F1", "Unseen F1", "Unseen R", "Seen F1", "Discontinuous F1", "VID F1", "LVC.full F1"]
    rows = []
    base = [c for c in NUMERIC if c != "in_dict"]
    for lex_name, lex_items, numeric in (("train", [], base), ("train+dict", items, base + ["in_dict"])):
        train_df, dev_df = features(cfg, bg, train, dev, lex_items)
        seen = dev_df.seen.to_numpy() > 0
        for kind in ("lr", "hgb"):
            model = make_model(kind, cfg["seed"], numeric).fit(train_df[numeric + CATEGORICAL], train_df.label)
            proba = model.predict_proba(dev_df[numeric + CATEGORICAL])[:, 1]
            settings = {"single": [np.ones(len(dev_df), bool)], "seen/unseen": [seen, ~seen]}
            for thr_name, masks in settings.items():
                tables = [count_table(dev_df, proba, m, dev) for m in masks]
                chosen = [float(THRESHOLDS[i]) for i in best_thresholds(tables, np.arange(len(dev)), n_gold)]
                accept = proba >= (chosen[0] if len(chosen) == 1 else np.where(seen, chosen[0], chosen[1]))
                preds = predict_mwes(dev_df[accept], proba[accept], 0.0, len(dev), light)
                out = out_root / f"{lex_name}_{kind}_{thr_name.replace('/', '-')}"
                out.mkdir(parents=True, exist_ok=True)
                write_cupt(out / "pred.cupt", dev, preds)
                s = parse_scores(run_official(cfg, data_dir / "dev.cupt", out / "pred.cupt", out,
                                              data_dir / "train.cupt"))
                cv, sd = cross_validated_f1(tables, n_gold, cfg["seed"])
                rows.append([lex_name, kind.upper(), thr_name, " / ".join(f"{t:.3f}" for t in chosen)]
                            + [f"{s[c]:.2f}" for c in cols] + [f"{cv:.2f} ± {sd:.2f}", len(dev_df)])
                print(rows[-1], flush=True)

    header = ["Lexicon", "Model", "Threshold", "Chosen"] + cols + ["CV MWE F1", "Dev candidates"]
    lines = ["# S1 experiments on dev", "",
             "Official evaluator scores with thresholds tuned on all of dev; 'CV MWE F1' tunes them",
             f"on {FOLDS - 1}/{FOLDS} of dev and scores the rest (mean ± sd over {REPEATS} repeats).", "",
             "| " + " | ".join(header) + " |", "|---" * len(header) + "|"]
    lines += ["| " + " | ".join(map(str, r)) + " |" for r in rows]
    (out_root / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
