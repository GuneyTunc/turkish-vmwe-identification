"""Candidate generation: dependency-based pairs plus lexicon matches."""

from __future__ import annotations

from dataclasses import dataclass, field

from .cupt import Sentence
from .lexicon import Lexicon
from .normalize import norm_lemma


@dataclass
class Candidate:
    sent_idx: int
    token_ids: tuple[int, ...]
    anchor_id: int  # verbal head of the candidate
    sources: set[str] = field(default_factory=set)  # {"dep", "lex"}
    gold_category: str | None = None  # set when the token set equals a gold VMWE

    @property
    def label(self) -> int:
        return int(self.gold_category is not None)


def _deprel_ok(deprel: str, allowed: set[str]) -> bool:
    return deprel in allowed or deprel.split(":")[0] in allowed


def dependency_candidates(sent: Sentence, sent_idx: int, cfg: dict) -> list[Candidate]:
    """Pair every verb (and light-verb AUX) with directly linked non-verbal words, both ways.

    Downward: a dependent of the verb in `deprels` ("tavır aldı", obj).
    Upward: the verb's own head when the verb hangs off it via `head_deprels` ("kabul etti",
    where the verb is compound:lvc of the noun).
    """
    child_rels = set(cfg["candidates"]["deprels"])
    head_rels = set(cfg["candidates"]["head_deprels"])
    dep_upos = set(cfg["candidates"]["dep_upos"])
    light = set(cfg["light_verbs"])
    out = []
    for v in sent.tokens:
        is_verb = v.upos == "VERB" or (v.upos == "AUX" and norm_lemma(v.lemma) in light)
        if not is_verb:
            continue
        for c in sent.tokens:
            if c.head == v.id and c.upos in dep_upos and _deprel_ok(c.deprel, child_rels):
                out.append(Candidate(sent_idx, tuple(sorted((c.id, v.id))), v.id, {"dep"}))
        if v.head and _deprel_ok(v.deprel, head_rels):
            h = sent.token(v.head)
            if h.upos in dep_upos:
                out.append(Candidate(sent_idx, tuple(sorted((h.id, v.id))), v.id, {"dep"}))
    return out


def lexicon_candidates(sent: Sentence, sent_idx: int, lexicon: Lexicon) -> list[Candidate]:
    out = []
    for entry, ids in lexicon.find(sent):
        anchor = next(i for i in ids if norm_lemma(sent.token(i).lemma) == entry.anchor)
        out.append(Candidate(sent_idx, ids, anchor, {"lex"}))
    return out


def generate(sentences: list[Sentence], cfg: dict, lexicon: Lexicon) -> list[Candidate]:
    """Union of both sources, de-duplicated by token set, labelled against gold annotations."""
    result: list[Candidate] = []
    for si, sent in enumerate(sentences):
        merged: dict[tuple[int, ...], Candidate] = {}
        for cand in dependency_candidates(sent, si, cfg) + lexicon_candidates(sent, si, lexicon):
            prev = merged.get(cand.token_ids)
            if prev is None:
                merged[cand.token_ids] = cand
            else:
                prev.sources |= cand.sources
        gold = {m.token_ids: m.category for m in sent.gold_mwes()}
        for ids, cand in merged.items():
            cand.gold_category = gold.get(ids)
            result.append(cand)
    return result


def coverage(sentences: list[Sentence], candidates: list[Candidate]) -> dict:
    """Share of gold VMWEs whose exact token set appears among the candidates."""
    cand_sets = {(c.sent_idx, c.token_ids) for c in candidates}
    total = covered = 0
    by_len: dict[int, list[int]] = {}
    for si, sent in enumerate(sentences):
        for m in sent.gold_mwes():
            hit = (si, m.token_ids) in cand_sets
            total += 1
            covered += hit
            stats = by_len.setdefault(len(m.token_ids), [0, 0])
            stats[0] += 1
            stats[1] += hit
    return {
        "gold": total,
        "covered": covered,
        "recall": covered / total if total else 0.0,
        "n_candidates": len(candidates),
        "by_length": {k: {"gold": v[0], "covered": v[1]} for k, v in sorted(by_len.items())},
    }
