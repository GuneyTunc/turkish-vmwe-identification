"""Reading and writing PARSEME .cupt files (CoNLL-U columns + PARSEME:MWE column)."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Iterator

MWE_COL = 10  # 0-based index of the PARSEME:MWE column
NO_MWE = "*"
UNANNOTATED = "_"


@dataclass
class Token:
    id: int
    form: str
    lemma: str
    upos: str
    xpos: str
    feats: str
    head: int | None
    deprel: str
    deps: str
    misc: str
    mwe: str


@dataclass
class MWE:
    category: str
    token_ids: tuple[int, ...]  # sorted, 1-based token ids


@dataclass
class Sentence:
    lines: list[str]  # raw lines (comments, ranges, empty nodes, tokens) for lossless writing
    tokens: list[Token] = field(default_factory=list)
    token_line: dict[int, int] = field(default_factory=dict)  # token id -> index in `lines`

    @property
    def sent_id(self) -> str | None:
        for line in self.lines:
            if line.startswith("# source_sent_id") or line.startswith("# sent_id"):
                return line.split("=", 1)[1].strip()
        return None

    @property
    def text(self) -> str | None:
        for line in self.lines:
            if line.startswith("# text"):
                return line.split("=", 1)[1].strip()
        return None

    def token(self, tid: int) -> Token:
        return self.tokens[tid - 1]

    def children(self, tid: int) -> list[Token]:
        return [t for t in self.tokens if t.head == tid]

    def gold_mwes(self) -> list[MWE]:
        """Collect annotated MWEs from the MWE column. Returns [] if the sentence is unannotated."""
        cats: dict[int, str] = {}
        members: dict[int, list[int]] = {}
        for t in self.tokens:
            if t.mwe in (NO_MWE, UNANNOTATED):
                continue
            for code in t.mwe.split(";"):
                if ":" in code:
                    mid, cat = code.split(":", 1)
                    cats[int(mid)] = cat
                else:
                    mid = code
                members.setdefault(int(mid), []).append(t.id)
        return [MWE(cats.get(m, "UNK"), tuple(sorted(ids))) for m, ids in sorted(members.items())]


def _parse_token(cols: list[str]) -> Token:
    head = None if cols[6] in ("_", "") else int(cols[6])
    return Token(int(cols[0]), cols[1], cols[2], cols[3], cols[4], cols[5],
                 head, cols[7], cols[8], cols[9], cols[MWE_COL])


def iter_cupt(path: str | Path) -> Iterator[Sentence]:
    """Yield sentences; only integer-id lines become Tokens (ranges and empty nodes stay raw)."""
    lines: list[str] = []
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n").rstrip("\r")
            if line == "":
                if lines:
                    yield _build(lines)
                    lines = []
                continue
            lines.append(line)
    if lines:
        yield _build(lines)


def _build(lines: list[str]) -> Sentence:
    sent = Sentence(lines=lines)
    for i, line in enumerate(lines):
        if line.startswith("#"):
            continue
        cols = line.split("\t")
        if not cols[0].isdigit():  # multiword-token range "3-4" or empty node "3.1"
            continue
        tok = _parse_token(cols)
        sent.tokens.append(tok)
        sent.token_line[tok.id] = i
    return sent


def read_cupt(path: str | Path) -> list[Sentence]:
    return list(iter_cupt(path))


def encode_mwe_column(n_tokens: int, mwes: Iterable[MWE]) -> list[str]:
    """Encode predicted MWEs into per-token PARSEME:MWE values ('*' when none)."""
    codes: list[list[str]] = [[] for _ in range(n_tokens)]
    for idx, mwe in enumerate(mwes, start=1):
        for j, tid in enumerate(mwe.token_ids):
            codes[tid - 1].append(f"{idx}:{mwe.category}" if j == 0 else str(idx))
    return [";".join(c) if c else NO_MWE for c in codes]


def write_cupt(path: str | Path, sentences: list[Sentence],
               predictions: list[list[MWE]] | None = None) -> None:
    """Write sentences back; with `predictions`, replace only the MWE column of token lines."""
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for si, sent in enumerate(sentences):
            out = list(sent.lines)
            if predictions is not None:
                values = encode_mwe_column(len(sent.tokens), predictions[si])
                for tok, value in zip(sent.tokens, values):
                    li = sent.token_line[tok.id]
                    cols = out[li].split("\t")
                    cols[MWE_COL] = value
                    out[li] = "\t".join(cols)
            f.write("\n".join(out))
            f.write("\n\n")


class SplitLockedError(RuntimeError):
    """Raised when the test split is requested outside the final-evaluation script."""


def load_split(cfg: dict, split: str, allow_test: bool = False) -> list[Sentence]:
    """Load train/dev (and test only when `allow_test` is passed by scripts/07_final_test.py)."""
    if split == "test" and not allow_test:
        raise SplitLockedError(
            "The test split is reserved for scripts/07_final_test.py (run once per system).")
    path = Path(cfg["paths"]["parseme_dir"]) / f"{split}.cupt"
    return read_cupt(path)
