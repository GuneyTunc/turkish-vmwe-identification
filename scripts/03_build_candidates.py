"""Step 3: generate candidates for train (k-fold lexicons) and dev (full train lexicon).

Writes data/processed/candidates_<split>.parquet and results/candidates/coverage.md.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from vmwe import load_config
from vmwe.candidates import Candidate, coverage, generate
from vmwe.cupt import load_split
from vmwe.lexicon import build_train_lexicon, kfold_lexicons


def to_frame(cands: list[Candidate]) -> pd.DataFrame:
    return pd.DataFrame({
        "sent_idx": [c.sent_idx for c in cands],
        "token_ids": [" ".join(map(str, c.token_ids)) for c in cands],
        "anchor_id": [c.anchor_id for c in cands],
        "src_dep": [int("dep" in c.sources) for c in cands],
        "src_lex": [int("lex" in c.sources) for c in cands],
        "gold_category": [c.gold_category for c in cands],
        "label": [c.label for c in cands],
    })


def main() -> None:
    cfg = load_config()
    max_dist = cfg["candidates"]["lexicon_max_depth"]
    train = load_split(cfg, "train")
    dev = load_split(cfg, "dev")

    train_cands: list[Candidate] = []
    for held, lex in kfold_lexicons(train, 5, max_dist):
        held_sents = [train[i] for i in held]
        for c in generate(held_sents, cfg, lex):
            c.sent_idx = held[c.sent_idx]  # back to global sentence index
            train_cands.append(c)
    train_cands.sort(key=lambda c: (c.sent_idx, c.token_ids))
    dev_cands = generate(dev, cfg, build_train_lexicon(train, max_dist))

    processed = Path(cfg["paths"]["processed_dir"])
    processed.mkdir(parents=True, exist_ok=True)
    to_frame(train_cands).to_parquet(processed / "candidates_train.parquet", index=False)
    to_frame(dev_cands).to_parquet(processed / "candidates_dev.parquet", index=False)

    reports = {"train (5-fold lexicons)": coverage(train, train_cands),
               "dev": coverage(dev, dev_cands)}
    for name, cands in (("train (5-fold lexicons)", train_cands), ("dev", dev_cands)):
        reports[name]["by_source"] = {
            "dep_only": sum(1 for c in cands if c.sources == {"dep"}),
            "lex_only": sum(1 for c in cands if c.sources == {"lex"}),
            "both": sum(1 for c in cands if c.sources == {"dep", "lex"}),
        }
        reports[name]["positives_by_source"] = {
            "dep_only": sum(1 for c in cands if c.label and c.sources == {"dep"}),
            "lex_only": sum(1 for c in cands if c.label and c.sources == {"lex"}),
            "both": sum(1 for c in cands if c.label and c.sources == {"dep", "lex"}),
        }

    out_dir = Path(cfg["paths"]["results_dir"]) / "candidates"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "coverage.json").write_text(json.dumps(reports, indent=2), encoding="utf-8")
    lines = ["# Candidate coverage", ""]
    for name, r in reports.items():
        lines += [f"## {name}", "",
                  f"- Gold VMWEs covered exactly: {r['covered']} / {r['gold']} (**{r['recall']:.1%}**)",
                  f"- Candidates: {r['n_candidates']} (positives: {r['covered']})",
                  f"- By source: {r['by_source']}",
                  f"- Positives by source: {r['positives_by_source']}",
                  "- Coverage by VMWE length: " + ", ".join(
                      f"{k} tokens: {v['covered']}/{v['gold']}" for k, v in r["by_length"].items()),
                  ""]
    (out_dir / "coverage.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
