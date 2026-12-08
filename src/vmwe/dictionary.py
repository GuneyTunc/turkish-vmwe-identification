"""External idiom dictionary: lemmatised entries in the form `Lexicon.add_dictionary` expects."""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

from .lexicon import Lexicon, build_train_lexicon, kfold_lexicons
from .normalize import norm_lemma, signature

Item = tuple[str, tuple[str, ...], dict[str, str]]  # anchor lemma, other lemmas, signatures


def form_lemmas(sentences) -> dict[str, str]:
    """Most frequent annotated lemma of every non-verbal word form in `sentences` (train)."""
    counts: dict[str, Counter] = defaultdict(Counter)
    for sent in sentences:
        for t in sent.tokens:
            if t.upos not in ("VERB", "AUX"):
                counts[norm_lemma(t.form)][norm_lemma(t.lemma)] += 1
    return {form: c.most_common(1)[0][0] for form, c in counts.items()}


def to_item(words, forms: list[str], known: dict[str, str]) -> Item:
    """Convert the parsed words of an infinitive idiom ("göze almak") into a dictionary item.

    The verb lemma is the infinitive without -mAk, which is more reliable than lemmatising an
    isolated phrase. Other lemmas follow the training annotation when the form occurs there
    (`known`), else the parser; signatures come from the parser.
    """
    anchor = norm_lemma(forms[-1])[:-3]
    rest = words[:-1] if len(words) == len(forms) else words[:len(forms) - 1]
    others = tuple(known.get(norm_lemma(w.text), norm_lemma(w.lemma or w.text)) for w in rest)
    sigs = {lemma: signature(w.feats or "_") for lemma, w in zip(others, rest)}
    return anchor, others, sigs


def load_dictionary(path: str | Path) -> list[Item]:
    items = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            items.append((d["anchor"], tuple(d["others"]), d["sigs"]))
    return items


def dictionary_path(cfg: dict) -> Path:
    return Path(cfg["paths"]["lexicon_dir"]) / "viki_deyimler.jsonl"


def build_s1_lexicon(cfg: dict, train) -> Lexicon:
    """Training lexicon plus the idiom dictionary, as used by S1 (S0 stays train-only)."""
    lex = build_train_lexicon(train, cfg["candidates"]["lexicon_max_depth"])
    lex.add_dictionary(load_dictionary(dictionary_path(cfg)))
    return lex


def kfold_s1_lexicons(cfg: dict, train, k: int = 5):
    """`kfold_lexicons` with the idiom dictionary added to every fold."""
    items = load_dictionary(dictionary_path(cfg))
    for held, lex in kfold_lexicons(train, k, cfg["candidates"]["lexicon_max_depth"]):
        lex.add_dictionary(items)
        yield held, lex
