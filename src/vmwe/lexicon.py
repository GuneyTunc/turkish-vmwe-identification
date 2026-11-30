"""VMWE type lexicon built from annotated training data (and optional dictionaries)."""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, field

from .cupt import Sentence
from .normalize import norm_lemma, signature
from .tree import adjacency, match_lemmas

VERBAL_UPOS = {"VERB", "AUX"}

TypeKey = tuple[str, ...]  # sorted multiset of normalised lemmas


@dataclass
class LexEntry:
    key: TypeKey
    anchor: str  # lemma of the verbal component, used to look up occurrences
    others: tuple[str, ...]  # remaining component lemmas
    categories: Counter = field(default_factory=Counter)
    n_gold: int = 0  # annotated occurrences in the source data
    n_matched: int = 0  # tree-connected co-occurrences of the lemmas (annotated or not)
    n_matched_gold: int = 0  # of those, how many coincide with an annotation
    signatures: dict[str, Counter] = field(default_factory=lambda: defaultdict(Counter))
    in_train: bool = False
    in_dict: bool = False

    @property
    def idiomaticity(self) -> float:
        """Share of tree-connected co-occurrences that are annotated as this VMWE."""
        if self.n_matched == 0:
            return 1.0 if self.n_gold else 0.0
        return self.n_matched_gold / self.n_matched

    @property
    def majority_category(self) -> str | None:
        return self.categories.most_common(1)[0][0] if self.categories else None

    def canonical_signature(self, lemma: str) -> str | None:
        sigs = self.signatures.get(lemma)
        return sigs.most_common(1)[0][0] if sigs else None


def _pick_anchor(tokens) -> int:
    """Index of the verbal component; falls back to the last token (Turkish is verb-final)."""
    for i, t in enumerate(tokens):
        if t.upos in VERBAL_UPOS:
            return i
    return len(tokens) - 1


class Lexicon:
    def __init__(self, max_dist: int = 2):
        self.entries: dict[TypeKey, LexEntry] = {}
        self.max_dist = max_dist
        self._by_anchor: dict[str, list[LexEntry]] | None = None

    def __contains__(self, key: TypeKey) -> bool:
        return key in self.entries

    def get(self, key: TypeKey) -> LexEntry | None:
        return self.entries.get(key)

    def by_anchor(self) -> dict[str, list[LexEntry]]:
        if self._by_anchor is None:
            idx: dict[str, list[LexEntry]] = defaultdict(list)
            for e in self.entries.values():
                idx[e.anchor].append(e)
            self._by_anchor = idx
        return self._by_anchor

    # ---------- construction ----------
    def add_gold(self, sentences: list[Sentence]) -> None:
        for sent in sentences:
            for mwe in sent.gold_mwes():
                toks = [sent.token(i) for i in mwe.token_ids]
                lemmas = [norm_lemma(t.lemma) for t in toks]
                key = tuple(sorted(lemmas))
                a = _pick_anchor(toks)
                entry = self.entries.get(key)
                if entry is None:
                    others = tuple(sorted(lemmas[:a] + lemmas[a + 1:]))
                    entry = self.entries[key] = LexEntry(key, lemmas[a], others)
                entry.in_train = True
                entry.n_gold += 1
                entry.categories[mwe.category] += 1
                for i, t in enumerate(toks):
                    if i != a:
                        entry.signatures[lemmas[i]][signature(t.feats)] += 1
        self._by_anchor = None

    def add_dictionary(self, items: list[tuple[str, tuple[str, ...], dict[str, str]]]) -> None:
        """Add dictionary types: (anchor_lemma, other_lemmas, {lemma: canonical signature})."""
        for anchor, others, sigs in items:
            key = tuple(sorted((anchor,) + tuple(others)))
            entry = self.entries.get(key)
            if entry is None:
                entry = self.entries[key] = LexEntry(key, anchor, tuple(sorted(others)))
                for lemma, sig in sigs.items():
                    entry.signatures[lemma][sig] += 1
            entry.in_dict = True
        self._by_anchor = None

    def count_matches(self, sentences: list[Sentence]) -> None:
        """Count tree-connected co-occurrences of every type to estimate idiomaticity."""
        for e in self.entries.values():
            e.n_matched = e.n_matched_gold = 0
        for sent in sentences:
            gold = {m.token_ids for m in sent.gold_mwes()}
            for entry, ids in self.find(sent):
                entry.n_matched += 1
                if ids in gold:
                    entry.n_matched_gold += 1

    # ---------- lookup ----------
    def find(self, sent: Sentence) -> list[tuple[LexEntry, tuple[int, ...]]]:
        """All lexicon types occurring in `sent` with tree-connected components."""
        index = self.by_anchor()
        lemma_of = {t.id: norm_lemma(t.lemma) for t in sent.tokens}
        adj = None
        found = []
        for t in sent.tokens:
            entries = index.get(lemma_of[t.id])
            if not entries:
                continue
            if adj is None:
                adj = adjacency(sent)
            for entry in entries:
                ids = match_lemmas(sent, adj, t.id, entry.others, lemma_of, self.max_dist)
                if ids is not None:
                    found.append((entry, ids))
        return found


def build_train_lexicon(train: list[Sentence], max_dist: int = 2) -> Lexicon:
    lex = Lexicon(max_dist)
    lex.add_gold(train)
    lex.count_matches(train)
    return lex


def kfold_lexicons(train: list[Sentence], k: int = 5, max_dist: int = 2):
    """Yield (held-out sentence indices, lexicon built from the other folds).

    Training candidates must be described with a lexicon that has not seen them; otherwise every
    training positive looks "seen" and the classifier never learns to handle unseen types.
    """
    folds = [list(range(i, len(train), k)) for i in range(k)]
    for held in folds:
        held_set = set(held)
        rest = [s for i, s in enumerate(train) if i not in held_set]
        yield held, build_train_lexicon(rest, max_dist)
