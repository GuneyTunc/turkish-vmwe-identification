"""Background co-occurrence statistics from parsed Turkish Wikipedia.

Raw text is streamed and parsed with Stanza; only verb–dependent pair counts (in the same two
directions used for candidate generation) and the dependent's morphological signatures are kept,
in an SQLite database. Runs can be interrupted and resumed.
"""

from __future__ import annotations

import sqlite3
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from .association import fixedness, llr, npmi, t_score
from .normalize import norm_lemma, signature

SCHEMA = """
CREATE TABLE IF NOT EXISTS pair_counts (verb TEXT, dep TEXT, c INTEGER, PRIMARY KEY (verb, dep));
CREATE TABLE IF NOT EXISTS pair_morph_counts (verb TEXT, dep TEXT, sig TEXT, c INTEGER,
                                              PRIMARY KEY (verb, dep, sig));
CREATE TABLE IF NOT EXISTS rel_counts (rel TEXT PRIMARY KEY, c INTEGER);
CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v INTEGER);
"""


def _deprel_ok(deprel: str, allowed: set[str]) -> bool:
    return deprel in allowed or deprel.split(":")[0] in allowed


@dataclass
class PairEvent:
    verb: str
    dep: str
    sig: str
    rel: str  # "down:<deprel>" (dependent of the verb) or "up:<deprel>" (verb hangs off it)


def extract_pairs(words: list, cfg: dict) -> list[PairEvent]:
    """Pairs from one parsed sentence; `words` expose id, lemma, upos, feats, head, deprel."""
    child_rels = set(cfg["candidates"]["deprels"])
    head_rels = set(cfg["candidates"]["head_deprels"])
    dep_upos = set(cfg["candidates"]["dep_upos"])
    light = set(cfg["light_verbs"])
    by_id = {w.id: w for w in words}
    out = []
    for v in words:
        vl = norm_lemma(v.lemma or "")
        if not vl or not (v.upos == "VERB" or (v.upos == "AUX" and vl in light)):
            continue
        for c in words:
            if c.head == v.id and c.upos in dep_upos and _deprel_ok(c.deprel or "", child_rels):
                dl = norm_lemma(c.lemma or "")
                if dl:
                    out.append(PairEvent(vl, dl, signature(c.feats or "_"), f"down:{c.deprel}"))
        if v.head and _deprel_ok(v.deprel or "", head_rels):
            h = by_id.get(v.head)
            if h is not None and h.upos in dep_upos:
                dl = norm_lemma(h.lemma or "")
                if dl:
                    out.append(PairEvent(vl, dl, signature(h.feats or "_"), f"up:{v.deprel}"))
    return out


class CountStore:
    """Accumulates counts in memory and flushes them to SQLite together with progress metadata."""

    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(path)
        self.conn.executescript(SCHEMA)
        self.pairs: Counter = Counter()
        self.morph: Counter = Counter()
        self.rels: Counter = Counter()

    def meta(self, key: str, default: int = 0) -> int:
        row = self.conn.execute("SELECT v FROM meta WHERE k = ?", (key,)).fetchone()
        return row[0] if row else default

    def add(self, events: list[PairEvent]) -> None:
        for e in events:
            self.pairs[(e.verb, e.dep)] += 1
            self.morph[(e.verb, e.dep, e.sig)] += 1
            self.rels[e.rel] += 1

    def flush(self, progress: dict[str, int]) -> None:
        """Write pending counts and progress in one transaction (consistent on interruption)."""
        with self.conn:
            self.conn.executemany(
                "INSERT INTO pair_counts VALUES (?, ?, ?) "
                "ON CONFLICT(verb, dep) DO UPDATE SET c = c + excluded.c",
                [(v, d, c) for (v, d), c in self.pairs.items()])
            self.conn.executemany(
                "INSERT INTO pair_morph_counts VALUES (?, ?, ?, ?) "
                "ON CONFLICT(verb, dep, sig) DO UPDATE SET c = c + excluded.c",
                [(v, d, s, c) for (v, d, s), c in self.morph.items()])
            self.conn.executemany(
                "INSERT INTO rel_counts VALUES (?, ?) ON CONFLICT(rel) DO UPDATE SET c = c + excluded.c",
                list(self.rels.items()))
            self.conn.executemany(
                "INSERT INTO meta VALUES (?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v",
                list(progress.items()))
        self.pairs.clear()
        self.morph.clear()
        self.rels.clear()

    def close(self) -> None:
        self.conn.close()


class BackgroundStats:
    """Read-only access to the finished counts: association and fixedness for a (verb, dep) pair."""

    def __init__(self, path: Path):
        self.conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        cur = self.conn.cursor()
        self.total = cur.execute("SELECT COALESCE(SUM(c), 0) FROM pair_counts").fetchone()[0]
        self.verb_marg = dict(cur.execute("SELECT verb, SUM(c) FROM pair_counts GROUP BY verb"))
        self.dep_marg = dict(cur.execute("SELECT dep, SUM(c) FROM pair_counts GROUP BY dep"))
        self._sig_cache: dict[tuple[str, str], Counter] = {}

    def pair(self, verb: str, dep: str) -> int:
        row = self.conn.execute("SELECT c FROM pair_counts WHERE verb = ? AND dep = ?",
                                (verb, dep)).fetchone()
        return row[0] if row else 0

    def signatures(self, verb: str, dep: str) -> Counter:
        key = (verb, dep)
        if key not in self._sig_cache:
            self._sig_cache[key] = Counter(dict(self.conn.execute(
                "SELECT sig, c FROM pair_morph_counts WHERE verb = ? AND dep = ?", key)))
        return self._sig_cache[key]

    def features(self, verb: str, dep: str) -> dict[str, float]:
        """NPMI, LLR, t-score and fixedness for the pair (neutral values when unseen)."""
        sigs = self.signatures(verb, dep)
        pair = sum(sigs.values())  # equals pair_counts.c: every event adds one signature
        left = self.verb_marg.get(verb, 0)
        right = self.dep_marg.get(dep, 0)
        fix_entropy, fix_top = fixedness(sigs.values())
        if pair == 0 or self.total == 0:
            return {"bg_count": 0, "npmi": -1.0, "llr": 0.0, "t_score": 0.0,
                    "fix_entropy": 0.0, "fix_top": 0.0}
        return {"bg_count": pair, "npmi": npmi(pair, left, right, self.total),
                "llr": llr(pair, left, right, self.total),
                "t_score": t_score(pair, left, right, self.total),
                "fix_entropy": fix_entropy, "fix_top": fix_top}
