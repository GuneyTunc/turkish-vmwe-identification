"""Association measures over 2x2 co-occurrence tables and morphological fixedness."""

from __future__ import annotations

import math
from collections.abc import Iterable


def contingency(pair: int, left: int, right: int, total: int) -> tuple[int, int, int, int]:
    """Return (o11, o12, o21, o22) for pair count and marginal counts."""
    o11 = pair
    o12 = left - pair
    o21 = right - pair
    o22 = total - left - right + pair
    return o11, o12, o21, o22


def npmi(pair: int, left: int, right: int, total: int) -> float:
    """Normalised PMI in [-1, 1]; -1 when the pair never occurs."""
    if pair == 0:
        return -1.0
    p_xy = pair / total
    pmi = math.log(p_xy / ((left / total) * (right / total)))
    return pmi / -math.log(p_xy) if p_xy < 1 else 1.0


def t_score(pair: int, left: int, right: int, total: int) -> float:
    if pair == 0:
        return 0.0
    expected = left * right / total
    return (pair - expected) / math.sqrt(pair)


def llr(pair: int, left: int, right: int, total: int) -> float:
    """Dunning's log-likelihood ratio (G^2) for the 2x2 table."""
    obs = contingency(pair, left, right, total)
    rows = (obs[0] + obs[1], obs[2] + obs[3])
    cols = (obs[0] + obs[2], obs[1] + obs[3])
    expected = (rows[0] * cols[0] / total, rows[0] * cols[1] / total,
                rows[1] * cols[0] / total, rows[1] * cols[1] / total)
    g2 = 0.0
    for o, e in zip(obs, expected):
        if o > 0 and e > 0:
            g2 += o * math.log(o / e)
    return 2.0 * g2


def fixedness(signature_counts: Iterable[int]) -> tuple[float, float]:
    """Morphological fixedness of a pair from counts of its noun's signatures.

    Returns (1 - normalised entropy, share of the most frequent signature); both are 1.0 for a
    completely frozen form and lower for freely varying ones (simplified from Fazly et al. 2009).
    """
    counts = [c for c in signature_counts if c > 0]
    n = sum(counts)
    if n == 0:
        return 0.0, 0.0
    top = max(counts) / n
    if len(counts) == 1:
        return 1.0, top
    entropy = -sum((c / n) * math.log(c / n) for c in counts)
    return 1.0 - entropy / math.log(len(counts)), top
