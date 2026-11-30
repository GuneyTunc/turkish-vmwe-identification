"""Turkish-aware normalisation of lemmas and morphological features."""

from __future__ import annotations

import unicodedata

_CIRCUMFLEX = str.maketrans({"â": "a", "î": "i", "û": "u", "Â": "A", "Î": "İ", "Û": "U"})
# Features that define the "morphological signature" of a non-verbal VMWE component.
SIGNATURE_FEATS = ("Case", "Number", "Number[psor]", "Person[psor]")


def tr_lower(text: str) -> str:
    """Lowercase with Turkish dotted/dotless i rules (I -> ı, İ -> i)."""
    return text.replace("I", "ı").replace("İ", "i").lower()


def norm_lemma(lemma: str) -> str:
    """Normalise a lemma for type matching: NFC, Turkish lowercase, drop circumflexes."""
    lemma = unicodedata.normalize("NFC", lemma.strip())
    return tr_lower(lemma.translate(_CIRCUMFLEX))


def parse_feats(feats: str) -> dict[str, str]:
    if not feats or feats == "_":
        return {}
    out = {}
    for item in feats.split("|"):
        if "=" in item:
            k, v = item.split("=", 1)
            out[k] = v
    return out


def signature(feats: str | dict[str, str]) -> str:
    """Compact signature such as 'Case=Abl|Person[psor]=3' (only SIGNATURE_FEATS, fixed order)."""
    d = parse_feats(feats) if isinstance(feats, str) else feats
    return "|".join(f"{k}={d[k]}" for k in SIGNATURE_FEATS if k in d)


def case_of(feats: str | dict[str, str]) -> str:
    d = parse_feats(feats) if isinstance(feats, str) else feats
    return d.get("Case", "")
