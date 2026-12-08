"""Category assignment for accepted candidates (architecture decision 4).

Seen types keep their majority training category. Unseen types: a light verb with an eventive
noun is LVC.full, everything else is VID. A noun counts as eventive if it occurs as the noun of
LVC.full types more often than of VID types in training. A light verb with a noun that training
says nothing about defaults to LVC.full: among out-of-fold unseen training positives with such
nouns, 244 are LVC.full and 55 VID (the -mA/-Iş/-Im ending alone missed most of them).
"""

from __future__ import annotations

LVC, VID = "LVC.full", "VID"


def categorize(row: dict, light_verbs: set[str]) -> str:
    seen_cat = row.get("seen_category")
    if isinstance(seen_cat, str) and seen_cat:
        return seen_cat
    if row["verb_lemma"] not in light_verbs:
        return VID
    if row["comp_log_prior"] > 0:  # the noun occurs in training VMWEs
        return LVC if row["comp_lvc_share"] > 0.5 else VID
    return LVC
