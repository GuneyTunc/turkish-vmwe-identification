"""Step 5: candidate feature tables for train (5-fold lexicons) and dev (full train lexicon),
each with the Vikisözlük idioms added.

Writes data/processed/features_<split>.parquet. Requires the background database (step 4) and the idiom dictionary (step 9).
"""

from __future__ import annotations

import time
from pathlib import Path

import pandas as pd

from vmwe import load_config
from vmwe.background import BackgroundStats
from vmwe.candidates import generate
from vmwe.cupt import load_split
from vmwe.dictionary import build_s1_lexicon, kfold_s1_lexicons
from vmwe.features import build_rows


def main() -> None:
    cfg = load_config()
    train = load_split(cfg, "train")
    dev = load_split(cfg, "dev")
    bg = BackgroundStats(Path(cfg["paths"]["background_db"]))
    processed = Path(cfg["paths"]["processed_dir"])
    start = time.time()

    rows = []
    for fold, (held, lex) in enumerate(kfold_s1_lexicons(cfg, train, 5)):
        held_sents = [train[i] for i in held]
        rows += [dict(r, fold=fold) for r in build_rows(held_sents, generate(held_sents, cfg, lex),
                                                        lex, bg, cfg, sent_offset=held)]
        print(f"train fold {fold}: {len(rows):,} rows ({time.time() - start:.0f}s)", flush=True)
    train_df = pd.DataFrame(rows).sort_values(["sent_idx", "token_ids"]).reset_index(drop=True)

    lex = build_s1_lexicon(cfg, train)
    dev_df = pd.DataFrame(build_rows(dev, generate(dev, cfg, lex), lex, bg, cfg))

    train_df.to_parquet(processed / "features_train.parquet", index=False)
    dev_df.to_parquet(processed / "features_dev.parquet", index=False)
    for name, df in (("train", train_df), ("dev", dev_df)):
        print(f"{name}: {len(df):,} candidates, {int(df['label'].sum()):,} positives, "
              f"seen share among positives {df.loc[df.label == 1, 'seen'].mean():.1%}")


if __name__ == "__main__":
    main()
