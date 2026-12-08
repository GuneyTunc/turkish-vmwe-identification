"""Step 14: 5-fold cross-validated scores of S0 and S1 on train (see vmwe/cv.py).

Everything is rebuilt inside each fold: lexicon, inner out-of-fold training features, classifier.
The decision threshold of a fold is chosen on the other folds' held-out probabilities.
The frozen models are neither read nor written. Output: results/cv/<system>/summary.md.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from vmwe import load_config
from vmwe.background import BackgroundStats
from vmwe.candidates import generate
from vmwe.cupt import load_split
from vmwe.cv import K, score_folds, split
from vmwe.dictionary import build_s1_lexicon, kfold_s1_lexicons
from vmwe.features import CATEGORICAL, NUMERIC, build_rows
from vmwe.lexicon import build_train_lexicon
from vmwe.systems import s0_seen2seen
from vmwe.systems.s1_hybrid import choose_threshold, make_model, predict_mwes


def fold_probabilities(cfg, bg, train):
    """Per fold: held-out candidate table with one probability column per classifier."""
    tables = []
    for fold in range(K):
        rest, held = split(train, fold)
        rows = []
        for idx, lex in kfold_s1_lexicons(cfg, rest, 5):
            sents = [rest[i] for i in idx]
            rows += build_rows(sents, generate(sents, cfg, lex), lex, bg, cfg, sent_offset=idx)
        inner = pd.DataFrame(rows).sort_values(["sent_idx", "token_ids"]).reset_index(drop=True)
        lex = build_s1_lexicon(cfg, rest)
        table = pd.DataFrame(build_rows(held, generate(held, cfg, lex), lex, bg, cfg))
        columns = NUMERIC + CATEGORICAL
        for kind in ("lr", "hgb"):
            model = make_model(kind, cfg["seed"]).fit(inner[columns], inner.label)
            table[f"p_{kind}"] = model.predict_proba(table[columns])[:, 1]
        tables.append(table)
        print(f"fold {fold}: {len(table):,} held-out candidates", flush=True)
    return tables


def main() -> None:
    cfg = load_config()
    light = set(cfg["light_verbs"])
    out = Path(cfg["paths"]["results_dir"]) / "cv"
    train = load_split(cfg, "train")

    preds = []
    for fold in range(K):
        rest, held = split(train, fold)
        lex = build_train_lexicon(rest, cfg["candidates"]["lexicon_max_depth"])
        preds.append(s0_seen2seen.predict(held, lex))
    print(score_folds(cfg, train, preds, out / "s0", "S0"))

    tables = fold_probabilities(cfg, BackgroundStats(Path(cfg["paths"]["background_db"])), train)
    work = Path(cfg["paths"]["processed_dir"]) / "cv"
    work.mkdir(parents=True, exist_ok=True)
    for fold, table in enumerate(tables):
        table.to_parquet(work / f"s1_fold{fold}.parquet", index=False)

    for kind in ("lr", "hgb"):
        preds, thresholds = [], []
        for fold in range(K):
            others, sentences = [], []
            for j in range(K):
                if j == fold:
                    continue
                others.append(tables[j].assign(sent_idx=tables[j].sent_idx + len(sentences)))
                sentences += split(train, j)[1]
            other = pd.concat(others, ignore_index=True)
            threshold, _ = choose_threshold(other, other[f"p_{kind}"].to_numpy(), sentences, light)
            thresholds.append(threshold)
            table = tables[fold]
            preds.append(predict_mwes(table, table[f"p_{kind}"].to_numpy(), threshold,
                                      len(split(train, fold)[1]), light))
        name = f"S1-{kind.upper()}"
        print(score_folds(cfg, train, preds, out / f"s1-{kind}", name))
        print(f"{name} thresholds per fold: {thresholds}")


if __name__ == "__main__":
    main()
