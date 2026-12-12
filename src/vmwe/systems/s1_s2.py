"""S1+S2 hybrid: the S1 classifier with BERTurk's tag probabilities as extra evidence.

Two additions to S1, measured separately:
  features    every S1 candidate gets S2 features (how strongly BERTurk tags its tokens)
  candidates  MWEs decoded from S2 that S1's dependency/lexicon generator missed become
              candidates too (S1's generator covers only about 70% of unseen expressions)

The probabilities must come from an S2 model that did not train on the sentence (scripts/17).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from ..candidates import Candidate, generate
from ..cupt import Sentence
from ..features import CATEGORICAL, NUMERIC, build_rows
from .s2_berturk import TAG_ID, TAGS, decode_probs

S2_NUMERIC = ["s2_mean", "s2_min", "s2_first_b", "s2_exact", "s2_only"]
VARIANTS = {"feat": NUMERIC + S2_NUMERIC[:-1], "full": NUMERIC + S2_NUMERIC}  # numeric inputs
O = TAG_ID["O"]
B = [TAG_ID[t] for t in TAGS if t.startswith("B-")]


def load_probs(path: str | Path, split: str) -> dict[int, np.ndarray]:
    """sentence index -> (n_tokens, len(TAGS)) probabilities, from a scripts/17 parquet file."""
    df = pd.read_parquet(path)
    df = df[df["split"] == split].sort_values(["sent", "tok"])
    values = df[TAGS].to_numpy(dtype=np.float32)
    starts = np.flatnonzero(np.r_[True, df["sent"].to_numpy()[1:] != df["sent"].to_numpy()[:-1]])
    bounds = list(starts) + [len(df)]
    sents = df["sent"].to_numpy()
    return {int(sents[a]): values[a:b] for a, b in zip(bounds[:-1], bounds[1:])}


def anchor_of(sent: Sentence, ids: tuple[int, ...]) -> int:
    """Verbal head of an S2 span: its last verb, else its last auxiliary, else its last token."""
    for upos in ("VERB", "AUX"):
        verbs = [i for i in ids if sent.token(i).upos == upos]
        if verbs:
            return verbs[-1]
    return ids[-1]


def s2_features(ids: tuple[int, ...], probs: np.ndarray, decoded: set[tuple[int, ...]]) -> dict:
    tagged = 1.0 - probs[[i - 1 for i in ids], O]
    return {
        "s2_mean": float(tagged.mean()),
        "s2_min": float(tagged.min()),
        "s2_first_b": float(probs[ids[0] - 1, B].sum()),
        "s2_exact": float(ids in decoded),
    }


def hybrid_rows(sentences: list[Sentence], cfg: dict, lexicon, bg, probs: list[np.ndarray],
                sent_offset: list[int] | None = None) -> list[dict]:
    """S1 feature rows for S1 and S2 candidates, plus S2 features; `probs` aligns with `sentences`."""
    cands = generate(sentences, cfg, lexicon)
    have = {(c.sent_idx, c.token_ids) for c in cands}
    decoded = [{m.token_ids for m in decode_probs(p)} for p in probs]
    for si, sent in enumerate(sentences):
        gold = {m.token_ids: m.category for m in sent.gold_mwes()}
        for ids in sorted(decoded[si]):
            if (si, ids) not in have:
                cands.append(Candidate(si, ids, anchor_of(sent, ids), {"s2"}, gold.get(ids)))
    rows = build_rows(sentences, cands, lexicon, bg, cfg, sent_offset)
    for cand, row in zip(cands, rows):
        row.update(s2_features(cand.token_ids, probs[cand.sent_idx], decoded[cand.sent_idx]))
        row["s2_only"] = float(cand.sources == {"s2"})
    return rows


def variant_rows(df: pd.DataFrame, variant: str) -> pd.DataFrame:
    """The candidate table a variant uses: 'feat' keeps S1's candidates only."""
    if variant == "feat":
        return df[df["s2_only"] == 0].reset_index(drop=True)
    return df


def columns(variant: str) -> list[str]:
    return VARIANTS[variant] + CATEGORICAL
