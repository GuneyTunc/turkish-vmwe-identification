"""S1+S2 hybrid: the S1 classifier with BERTurk's tag probabilities as extra evidence.

Two additions to S1, measured separately:
  feat        every S1 candidate gets S2 features (how strongly BERTurk tags its tokens)
  full        MWEs decoded from S2 that S1's dependency/lexicon generator missed become
              candidates too (S1's generator covers only about 70% of unseen expressions)
  full30/10   as full, plus spans of lower-confidence decodings (non-O probability >= 0.3 / 0.1)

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
# Lower-confidence decodings that add S2-only candidates: a token is tagged when its non-O
# probability reaches the level's minimum (level 0 is the plain argmax decoding).
RELAXED = (0.3, 0.1)
# numeric inputs and the highest S2 candidate level each variant admits (-1: none)
VARIANTS = {"feat": NUMERIC + S2_NUMERIC[:-1], "full": NUMERIC + S2_NUMERIC,
            "full30": NUMERIC + S2_NUMERIC, "full10": NUMERIC + S2_NUMERIC}
MAX_LEVEL = {"feat": -1, "full": 0, "full30": 1, "full10": 2}
O = TAG_ID["O"]
B = [TAG_ID[t] for t in TAGS if t.startswith("B-")]
VID_TAGS = [TAG_ID[t] for t in TAGS if t.endswith("-VID")]
LVC_TAGS = [TAG_ID[t] for t in TAGS if t.endswith("-LVC.full")]


def load_probs(path: str | Path, split: str) -> dict[int, np.ndarray]:
    """sentence index -> (n_tokens, len(TAGS)) probabilities, from a scripts/17 parquet file."""
    df = pd.read_parquet(path)
    df = df[df["split"] == split].sort_values(["sent", "tok"])
    values = df[TAGS].to_numpy(dtype=np.float32)
    starts = np.flatnonzero(np.r_[True, df["sent"].to_numpy()[1:] != df["sent"].to_numpy()[:-1]])
    bounds = list(starts) + [len(df)]
    sents = df["sent"].to_numpy()
    return {int(sents[a]): values[a:b] for a, b in zip(bounds[:-1], bounds[1:])}


def decode_relaxed(probs: np.ndarray, min_tagged: float) -> list:
    """Tag every token whose non-O probability is at least `min_tagged` with its best non-O tag."""
    from .s2_berturk import decode_tags

    rest = probs.copy()
    rest[:, O] = -1.0
    tags = [TAGS[int(rest[i].argmax())] if 1.0 - probs[i, O] >= min_tagged else "O"
            for i in range(len(probs))]
    return decode_tags(tags)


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
        # bookkeeping (not a model input): S2's VID share of the tagged mass, for category tests
        "s2_vid_share": float(probs[[i - 1 for i in ids]][:, VID_TAGS].sum()
                              / max(probs[[i - 1 for i in ids]][:, VID_TAGS + LVC_TAGS].sum(), 1e-9)),
    }


def hybrid_rows(sentences: list[Sentence], cfg: dict, lexicon, bg, probs: list[np.ndarray],
                sent_offset: list[int] | None = None) -> list[dict]:
    """S1 feature rows for S1 and S2 candidates, plus S2 features; `probs` aligns with `sentences`."""
    cands = generate(sentences, cfg, lexicon)
    have = {(c.sent_idx, c.token_ids) for c in cands}
    decoded = [{m.token_ids for m in decode_probs(p)} for p in probs]
    level: dict[tuple[int, tuple[int, ...]], int] = {}
    for si, sent in enumerate(sentences):
        gold = {m.token_ids: m.category for m in sent.gold_mwes()}
        spans = [decoded[si]] + [{m.token_ids for m in decode_relaxed(probs[si], t)} for t in RELAXED]
        for lv, found in enumerate(spans):
            for ids in sorted(found):
                if (si, ids) not in have:
                    have.add((si, ids))
                    level[si, ids] = lv
                    cands.append(Candidate(si, ids, anchor_of(sent, ids), {"s2"}, gold.get(ids)))
    rows = build_rows(sentences, cands, lexicon, bg, cfg, sent_offset)
    for cand, row in zip(cands, rows):
        row.update(s2_features(cand.token_ids, probs[cand.sent_idx], decoded[cand.sent_idx]))
        row["s2_only"] = float(cand.sources == {"s2"})
        row["s2_level"] = level.get((cand.sent_idx, cand.token_ids), -1)
    return rows


def included(df: pd.DataFrame, variant: str) -> np.ndarray:
    """Rows a variant uses: all S1 candidates plus S2-only candidates up to its level."""
    return ((df["s2_only"] == 0) | (df["s2_level"] <= MAX_LEVEL[variant])).to_numpy()


def variant_rows(df: pd.DataFrame, variant: str) -> pd.DataFrame:
    return df[included(df, variant)].reset_index(drop=True)


def columns(variant: str) -> list[str]:
    return VARIANTS[variant] + CATEGORICAL


def category(row: dict, light_verbs: set[str], s2_category: bool) -> str:
    """Seen types keep their training majority; unseen ones follow S2 (or the light-verb rule)."""
    from ..categorize import categorize

    seen_cat = row.get("seen_category")
    if not s2_category or (isinstance(seen_cat, str) and seen_cat):
        return categorize(row, light_verbs)
    return "VID" if row["s2_vid_share"] >= 0.5 else "LVC.full"


def decide(df: pd.DataFrame, proba: np.ndarray, threshold: float, n_sentences: int,
           light_verbs: set[str], s2_category: bool = True) -> list[list]:
    """Accepted candidates -> non-overlapping MWEs per sentence (as s1_hybrid.predict_mwes)."""
    from ..predict import resolve

    per_sent: dict[int, list] = {}
    for row, p in zip(df.to_dict("records"), proba):
        if p >= threshold:
            ids = tuple(int(i) for i in row["token_ids"].split())
            per_sent.setdefault(row["sent_idx"], []).append(
                (ids, category(row, light_verbs, s2_category), float(p)))
    return [resolve(per_sent.get(i, [])) for i in range(n_sentences)]


def predict_sentences(sentences: list[Sentence], cfg: dict, lexicon, bg, bundle: dict,
                      probs: list[np.ndarray]) -> list[list]:
    """End-to-end hybrid prediction with a frozen bundle and S2 probabilities for `sentences`."""
    df = pd.DataFrame(hybrid_rows(sentences, cfg, lexicon, bg, probs))
    if df.empty:
        return [[] for _ in sentences]
    proba = bundle["model"].predict_proba(df[bundle["columns"]])[:, 1]
    proba[~included(df, bundle["variant"])] = 0.0
    return decide(df, proba, bundle["threshold"], len(sentences), set(cfg["light_verbs"]),
                  bundle["s2_category"])
