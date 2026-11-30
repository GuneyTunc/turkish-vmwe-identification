"""S0: Seen2Seen-style baseline — accept every tree-connected occurrence of a training type."""

from __future__ import annotations

from ..cupt import MWE, Sentence
from ..lexicon import Lexicon
from ..predict import resolve


def predict(sentences: list[Sentence], lexicon: Lexicon) -> list[list[MWE]]:
    out = []
    for sent in sentences:
        scored = []
        for entry, ids in lexicon.find(sent):
            if not entry.in_train:
                continue
            # Prefer longer, more frequent types when matches overlap.
            scored.append((ids, entry.majority_category, len(ids) + entry.n_gold / 1e6))
        out.append(resolve(scored))
    return out
