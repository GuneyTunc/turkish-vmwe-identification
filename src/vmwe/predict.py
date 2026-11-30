"""Turning scored candidates into non-conflicting per-sentence MWE predictions."""

from __future__ import annotations

from .cupt import MWE


def resolve(scored: list[tuple[tuple[int, ...], str, float]]) -> list[MWE]:
    """Greedy selection: highest score first; drop candidates sharing a token with a kept one.

    `scored` holds (token_ids, category, score) for accepted candidates of one sentence.
    """
    kept: list[MWE] = []
    used: set[int] = set()
    for ids, cat, _ in sorted(scored, key=lambda x: (-x[2], -len(x[0]), x[0])):
        if used.intersection(ids):
            continue
        kept.append(MWE(cat, ids))
        used.update(ids)
    return sorted(kept, key=lambda m: m.token_ids)
