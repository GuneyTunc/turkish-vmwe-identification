"""Per-candidate feature rows for the S1 classifier (report Table 2).

Type-level features come from the training lexicon (which must not contain the candidate's own
sentence, see `kfold_lexicons`) and from the background counts; instance-level features describe
how this particular occurrence looks in its sentence.
"""

from __future__ import annotations

import math
from collections import defaultdict

from .candidates import Candidate
from .cupt import Sentence
from .lexicon import Lexicon
from .normalize import norm_lemma, parse_feats, signature

MODIFIER_RELS = {"amod", "det", "nummod", "nmod", "nmod:poss"}
# Derivational endings of Turkish verbal nouns (-mA, -Iş, -Im); a rough eventive-noun cue.
VERBAL_NOUN_ENDINGS = ("ma", "me", "ış", "iş", "uş", "üş", "ım", "im", "um", "üm")

NUMERIC = [
    "n_tokens", "gap", "discontinuous", "src_dep", "src_lex",
    "seen", "in_dict", "log_n_gold", "idiomaticity", "seen_lvc_share", "canon_match",
    "anchor_light", "anchor_aux", "anchor_log_prior", "anchor_idiom",
    "comp_log_prior", "comp_idiom", "comp_lvc_share",
    "bg_log_count", "bg_npmi", "bg_log_llr", "bg_t", "bg_fix_entropy", "bg_fix_top",
    "bg_sig_share", "bg_sig_is_top",
    "has_modifier", "has_subject", "verb_neg", "verb_passive", "comp_plural", "verbal_noun",
]
CATEGORICAL = ["rel", "comp_upos", "comp_case"]


class LexiconPriors:
    """Aggregates over lexicon entries keyed by verb lemma and by non-verbal component lemma.

    They let unseen types borrow evidence from seen types sharing a component
    (e.g. an unseen "X + almak" when "almak" often heads VMWEs).
    """

    def __init__(self, lexicon: Lexicon):
        self.anchor = defaultdict(lambda: [0, 0, 0])  # n_gold, n_matched, n_matched_gold
        self.comp = defaultdict(lambda: [0, 0, 0, 0])  # ... plus LVC.full count
        for e in lexicon.entries.values():
            if not e.in_train:
                continue
            a = self.anchor[e.anchor]
            a[0] += e.n_gold
            a[1] += e.n_matched
            a[2] += e.n_matched_gold
            for lemma in set(e.others):
                c = self.comp[lemma]
                c[0] += e.n_gold
                c[1] += e.n_matched
                c[2] += e.n_matched_gold
                c[3] += e.categories.get("LVC.full", 0)

    def anchor_stats(self, lemma: str) -> tuple[float, float]:
        n_gold, n_m, n_mg = self.anchor.get(lemma, (0, 0, 0))
        return math.log1p(n_gold), (n_mg / n_m if n_m else 0.0)

    def comp_stats(self, lemma: str) -> tuple[float, float, float]:
        n_gold, n_m, n_mg, n_lvc = self.comp.get(lemma, (0, 0, 0, 0))
        return (math.log1p(n_gold), (n_mg / n_m if n_m else 0.0),
                (n_lvc / n_gold if n_gold else 0.0))


def is_verbal_noun(lemma: str) -> bool:
    return len(lemma) >= 5 and lemma.endswith(VERBAL_NOUN_ENDINGS)


def main_component(sent: Sentence, cand: Candidate) -> int:
    """The non-verbal component that best represents the pair: directly linked to the verb if any."""
    others = [i for i in cand.token_ids if i != cand.anchor_id]
    if not others:  # single-token VMWE type (rare: 5 in train)
        return cand.anchor_id
    anchor = sent.token(cand.anchor_id)
    for i in others:
        if sent.token(i).head == cand.anchor_id or anchor.head == i:
            return i
    return others[0]


def relation(sent: Sentence, anchor_id: int, comp_id: int) -> str:
    comp, anchor = sent.token(comp_id), sent.token(anchor_id)
    if comp.head == anchor_id:
        return f"down:{comp.deprel}"
    if anchor.head == comp_id:
        return f"up:{anchor.deprel}"
    return "indirect"


def candidate_features(sent: Sentence, cand: Candidate, lexicon: Lexicon, priors: LexiconPriors,
                       bg, light_verbs: set[str]) -> dict:
    ids = cand.token_ids
    anchor = sent.token(cand.anchor_id)
    comp_id = main_component(sent, cand)
    comp = sent.token(comp_id)
    v_lemma, c_lemma = norm_lemma(anchor.lemma), norm_lemma(comp.lemma)
    c_sig = signature(comp.feats)
    c_feats, v_feats = parse_feats(comp.feats), parse_feats(anchor.feats)

    # --- type level: training lexicon ---
    key = tuple(sorted(norm_lemma(sent.token(i).lemma) for i in ids))
    entry = lexicon.get(key)
    seen = entry is not None and entry.in_train
    canon = 0.0
    if seen:
        others = [i for i in ids if i != cand.anchor_id]
        hits = [signature(sent.token(i).feats) == entry.canonical_signature(norm_lemma(sent.token(i).lemma))
                for i in others]
        canon = sum(hits) / len(hits) if hits else 1.0
    anchor_prior, anchor_idiom = priors.anchor_stats(v_lemma)
    comp_prior, comp_idiom, comp_lvc = priors.comp_stats(c_lemma)

    # --- type level: background counts ---
    bgf = bg.features(v_lemma, c_lemma)
    sigs = bg.signatures(v_lemma, c_lemma) if bgf["bg_count"] else {}
    n_sig = sum(sigs.values())
    sig_share = sigs.get(c_sig, 0) / n_sig if n_sig else 0.0
    sig_is_top = float(bool(sigs) and max(sigs, key=sigs.get) == c_sig)

    # --- instance level ---
    members = set(ids)
    has_mod = any(t.head in members and t.id not in members and t.deprel in MODIFIER_RELS
                  for t in sent.tokens if t.head != cand.anchor_id)
    has_subj = any(t.head == cand.anchor_id and t.id not in members and t.deprel.startswith("nsubj")
                   for t in sent.tokens)
    span = max(ids) - min(ids) + 1

    return {
        "n_tokens": len(ids),
        "gap": span - len(ids),
        "discontinuous": float(span > len(ids)),
        "src_dep": float("dep" in cand.sources),
        "src_lex": float("lex" in cand.sources),
        "seen": float(seen),
        "log_n_gold": math.log1p(entry.n_gold) if seen else 0.0,
        "idiomaticity": entry.idiomaticity if seen else 0.0,
        "seen_lvc_share": (entry.categories.get("LVC.full", 0) / entry.n_gold) if seen else 0.0,
        "canon_match": canon,
        "in_dict": float(entry is not None and entry.in_dict),
        "anchor_light": float(v_lemma in light_verbs),
        "anchor_aux": float(anchor.upos == "AUX"),
        "anchor_log_prior": anchor_prior,
        "anchor_idiom": anchor_idiom,
        "comp_log_prior": comp_prior,
        "comp_idiom": comp_idiom,
        "comp_lvc_share": comp_lvc,
        "bg_log_count": math.log1p(bgf["bg_count"]),
        "bg_npmi": bgf["npmi"],
        "bg_log_llr": math.log1p(bgf["llr"]),
        "bg_t": math.copysign(math.log1p(abs(bgf["t_score"])), bgf["t_score"]),
        "bg_fix_entropy": bgf["fix_entropy"],
        "bg_fix_top": bgf["fix_top"],
        "bg_sig_share": sig_share,
        "bg_sig_is_top": sig_is_top,
        "has_modifier": float(has_mod),
        "has_subject": float(has_subj),
        "verb_neg": float(v_feats.get("Polarity") == "Neg"),
        "verb_passive": float("Pass" in v_feats.get("Voice", "")),
        "comp_plural": float(c_feats.get("Number") == "Plur"),
        "verbal_noun": float(is_verbal_noun(c_lemma)),
        "rel": ("single" if len(ids) == 1 else "multi" if len(ids) > 2
                else relation(sent, cand.anchor_id, comp_id)),
        "comp_upos": comp.upos,
        "comp_case": c_feats.get("Case", "None"),
        # bookkeeping (not model inputs)
        "verb_lemma": v_lemma,
        "comp_lemma": c_lemma,
        "seen_category": entry.majority_category if seen else None,
    }


def build_rows(sentences: list[Sentence], cands: list[Candidate], lexicon: Lexicon, bg,
               cfg: dict, sent_offset: list[int] | None = None) -> list[dict]:
    """Feature rows for `cands`; `sent_offset` maps local sentence indices to global ones."""
    priors = LexiconPriors(lexicon)
    light = set(cfg["light_verbs"])
    rows = []
    for c in cands:
        sent = sentences[c.sent_idx]
        row = candidate_features(sent, c, lexicon, priors, bg, light)
        row.update({
            "sent_idx": sent_offset[c.sent_idx] if sent_offset else c.sent_idx,
            "token_ids": " ".join(map(str, c.token_ids)),
            "anchor_id": c.anchor_id,
            "label": c.label,
            "gold_category": c.gold_category,
        })
        rows.append(row)
    return rows
