"""Stanza parses as cupt Sentences, so the frozen systems can run on unannotated text."""

from __future__ import annotations

from .cupt import Sentence, _build

PROCESSORS = "tokenize,mwt,pos,lemma,depparse"


def pipeline(cfg: dict, pretokenized: bool = False):
    import stanza

    processors = "tokenize,pos,lemma,depparse" if pretokenized else PROCESSORS
    return stanza.Pipeline("tr", dir=str(cfg["paths"]["stanza_dir"]), processors=processors,
                           tokenize_pretokenized=pretokenized, use_gpu=True,
                           download_method=None, logging_level="WARN")


def _columns(word) -> list[str]:
    """LEMMA, UPOS, XPOS, FEATS, HEAD, DEPREL of a Stanza word."""
    return [word.lemma or word.text, word.upos or "_", word.xpos or "_", word.feats or "_",
            str(word.head), word.deprel or "_"]


def to_sentence(words) -> Sentence:
    """A sentence from free text; token ids follow Stanza's syntactic words."""
    return _build(["\t".join([str(w.id), w.text, *_columns(w), "_", "_", "*"]) for w in words])


def reparse(nlp, sentences: list[Sentence]) -> list[Sentence]:
    """Keep gold tokenisation and MWE labels; replace morphology and syntax with Stanza's."""
    doc = nlp([[t.form for t in s.tokens] for s in sentences])
    out = []
    for sent, parsed in zip(sentences, doc.sentences):
        lines = list(sent.lines)
        for tok, word in zip(sent.tokens, parsed.words, strict=True):
            cols = lines[sent.token_line[tok.id]].split("\t")
            cols[2:8] = _columns(word)
            lines[sent.token_line[tok.id]] = "\t".join(cols)
        out.append(_build(lines))
    return out
