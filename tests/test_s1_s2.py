import numpy as np
import pandas as pd

from vmwe.lexicon import build_train_lexicon
from vmwe.systems.s1_s2 import (VARIANTS, anchor_of, decode_relaxed, hybrid_rows, load_probs, s2_features,
                                variant_rows)
from vmwe.systems.s2_berturk import TAG_ID, TAGS

from test_features import _bg


def _probs(n: int, tags: dict[int, str]) -> np.ndarray:
    """Confident probabilities: `tags` maps 1-based token ids to a tag, the rest are O."""
    p = np.full((n, len(TAGS)), 0.01, dtype=np.float32)
    for i in range(1, n + 1):
        p[i - 1, TAG_ID[tags.get(i, "O")]] = 0.96
    return p


def test_load_probs_groups_rows_by_sentence(tmp_path):
    df = pd.DataFrame({"split": ["train"] * 3 + ["dev"], "sent": [7, 7, 9, 0], "tok": [2, 1, 1, 1]})
    for j, tag in enumerate(TAGS):
        df[tag] = [0.1 * j, 0.2 * j, 0.3 * j, 0.0]
    df.to_parquet(tmp_path / "p.parquet")
    probs = load_probs(tmp_path / "p.parquet", "train")
    assert sorted(probs) == [7, 9]
    assert probs[7].shape == (2, len(TAGS))
    assert np.isclose(probs[7][0, 1], 0.2) and np.isclose(probs[7][1, 1], 0.1)  # sorted by tok


def test_anchor_prefers_verb(sample):
    assert anchor_of(sample[0], (5, 8)) == 8
    assert anchor_of(sample[0], (4, 5)) == 5  # no verb: last token


def test_s2_features_measure_tagging_strength():
    p = _probs(4, {1: "B-VID", 3: "I-VID"})
    f = s2_features((1, 3), p, {(1, 3)})
    assert f["s2_exact"] == 1.0 and f["s2_min"] > 0.9 and f["s2_first_b"] > 0.9
    g = s2_features((2, 3), p, {(1, 3)})
    assert g["s2_exact"] == 0.0 and g["s2_min"] < 0.1


def test_hybrid_rows_add_s2_only_candidates(sample, cfg, tmp_path):
    lex = build_train_lexicon(sample[1:])  # the idiom is not in the lexicon
    probs = [_probs(len(sample[0].tokens), {4: "B-VID", 5: "I-VID"}),
             _probs(len(sample[1].tokens), {})]
    rows = hybrid_rows(sample, cfg, lex, _bg(tmp_path, cfg), probs)
    extra = [r for r in rows if r["s2_only"] == 1.0]
    assert [(r["sent_idx"], r["token_ids"], r["label"]) for r in extra] == [(0, "4 5", 0)]
    assert extra[0]["s2_exact"] == 1.0 and extra[0]["src_dep"] == 0.0
    df = pd.DataFrame(rows)
    assert set(VARIANTS["full"]) <= set(df.columns)
    assert len(variant_rows(df, "feat")) == len(df) - 1
    gold = df[(df.sent_idx == 0) & (df.token_ids == "5 8")].iloc[0]
    assert gold["label"] == 1 and gold["s2_only"] == 0.0 and gold["s2_exact"] == 0.0


def test_relaxed_decoding_tags_weaker_tokens():
    p = _probs(3, {1: "B-VID"})
    p[1] = [0.75, 0.05, 0.15, 0.03, 0.02]  # non-O mass 0.25: below 0.3, above 0.1
    assert decode_relaxed(p, 0.3) == []
    assert [m.token_ids for m in decode_relaxed(p, 0.1)] == [(1, 2)]


def test_variants_admit_s2_levels():
    df = pd.DataFrame({"s2_only": [0.0, 1.0, 1.0, 1.0], "s2_level": [-1, 0, 1, 2]})
    assert [len(variant_rows(df, v)) for v in ("feat", "full", "full30", "full10")] == [1, 2, 3, 4]
