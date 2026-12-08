"""Paired sentence-level bootstrap for MWE-based F1 (exact token-set match)."""

from __future__ import annotations

import numpy as np

from .cupt import Sentence


def sentence_counts(gold: list[Sentence], pred: list[Sentence]) -> np.ndarray:
    """Rows of (true positives, predicted, gold) per sentence."""
    if len(gold) != len(pred):
        raise ValueError("gold and prediction files differ in length")
    rows = []
    for g, p in zip(gold, pred):
        gs = {m.token_ids for m in g.gold_mwes()}
        ps = {m.token_ids for m in p.gold_mwes()}
        rows.append((len(gs & ps), len(ps), len(gs)))
    return np.array(rows, dtype=float)


def f1(totals: np.ndarray) -> np.ndarray:
    """F1 from summed (tp, predicted, gold) in the last axis."""
    return 2 * totals[..., 0] / np.maximum(totals[..., 1] + totals[..., 2], 1)


def bootstrap_f1(counts: dict[str, np.ndarray], n_boot: int = 10000, seed: int = 13):
    """F1 of every system on the same resampled sentence sets, so differences are paired."""
    rng = np.random.default_rng(seed)
    n = len(next(iter(counts.values())))
    out = {name: np.empty(n_boot) for name in counts}
    for b in range(n_boot):
        weights = np.bincount(rng.integers(0, n, n), minlength=n)
        for name, c in counts.items():
            out[name][b] = f1(weights @ c)
    return out
