"""Step 4: background verb–dependent counts from Turkish Wikipedia, parsed with Stanza on the GPU.

Long-running and resumable: progress is stored in the SQLite database together with the counts.
Raw text is streamed from Hugging Face and never written to disk.

    python scripts/04_build_background.py                 # full run (config max_tokens)
    python scripts/04_build_background.py --max-tokens 20000 --db data/processed/smoke.sqlite
    python scripts/04_build_background.py --report        # sanity report on the finished counts
"""

from __future__ import annotations

import argparse
import itertools
import time
from pathlib import Path

from vmwe import load_config
from vmwe.background import BackgroundStats, CountStore, extract_pairs
from vmwe.cupt import load_split

MIN_PARAGRAPH_CHARS = 40
MAX_PARAGRAPH_CHARS = 2000

# Known VMWE pairs from the report and plausible literal pairs, for the sanity report.
PROBE_PAIRS = [
    ("düş", "göz", "VID 'gözden düşmek'"),
    ("al", "tavır", "VID 'tavır almak'"),
    ("at", "adım", "VID 'adım atmak'"),
    ("et", "kabul", "LVC 'kabul etmek'"),
    ("ver", "karar", "LVC 'karar vermek'"),
    ("düş", "el", "literal-ish 'elden düşmek'"),
    ("al", "kitap", "literal 'kitap almak'"),
    ("oku", "kitap", "literal 'kitap okumak'"),
]


def paragraphs(text: str):
    for para in text.split("\n"):
        para = para.strip()
        if len(para) < MIN_PARAGRAPH_CHARS or " " not in para:
            continue
        yield para[:MAX_PARAGRAPH_CHARS]


def corpus_sentences(cfg) -> set[str]:
    """Texts of PARSEME train/dev sentences, excluded from the background counts."""
    texts = set()
    for split in ("train", "dev"):
        for s in load_split(cfg, split):
            if s.text:
                texts.add(s.text.strip().lower())
    return texts


def build(cfg: dict, db: Path, max_tokens: int, batch_docs: int, flush_every: int) -> None:
    import stanza
    from datasets import load_dataset

    bg = cfg["background"]
    model_dir = str(cfg["paths"]["stanza_dir"])
    stanza.download("tr", model_dir=model_dir, processors="tokenize,mwt,pos,lemma,depparse")
    nlp = stanza.Pipeline("tr", dir=model_dir, processors="tokenize,mwt,pos,lemma,depparse",
                          use_gpu=True, download_method=None, logging_level="WARN",
                          pos_batch_size=3000, depparse_batch_size=3000, lemma_batch_size=3000)
    exclude = corpus_sentences(cfg)

    store = CountStore(db)
    progress = {k: store.meta(k) for k in ("articles_done", "words_done", "sentences_done", "excluded")}
    if progress["words_done"] >= max_tokens:
        print(f"Already done: {progress['words_done']:,} words (limit {max_tokens:,}).")
        return
    print(f"Resuming at article {progress['articles_done']:,}, {progress['words_done']:,} words")

    stream = load_dataset(bg["dataset"], bg["config"], split="train", streaming=True)
    articles = itertools.islice(iter(stream), progress["articles_done"], None)
    start, start_words = time.time(), progress["words_done"]
    pending: list[str] = []
    since_flush = 0

    def parse_pending() -> None:
        docs = nlp.bulk_process([stanza.Document([], text=t) for t in pending])
        for doc in docs:
            for sent in doc.sentences:
                progress["sentences_done"] += 1
                progress["words_done"] += len(sent.words)
                if sent.text.strip().lower() in exclude:
                    progress["excluded"] += 1
                    continue
                store.add(extract_pairs(sent.words, cfg))
        pending.clear()

    for article in articles:
        pending.extend(paragraphs(article["text"]))
        progress["articles_done"] += 1
        since_flush += 1
        if len(pending) >= batch_docs:
            parse_pending()
        if since_flush >= flush_every or progress["words_done"] >= max_tokens:
            if pending:
                parse_pending()
            store.flush(progress)
            since_flush = 0
            rate = (progress["words_done"] - start_words) / max(time.time() - start, 1e-9)
            print(f"articles {progress['articles_done']:,} | words {progress['words_done']:,} "
                  f"| {rate:,.0f} words/s | excluded {progress['excluded']}", flush=True)
        if progress["words_done"] >= max_tokens:
            break
    if pending:
        parse_pending()
    store.flush(progress)
    store.close()
    print(f"Done: {progress['words_done']:,} words from {progress['articles_done']:,} articles.")


def report(cfg: dict, db: Path) -> None:
    import sqlite3

    stats = BackgroundStats(db)
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    meta = dict(conn.execute("SELECT k, v FROM meta"))
    rels = conn.execute("SELECT rel, c FROM rel_counts ORDER BY c DESC LIMIT 15").fetchall()
    n_pairs = conn.execute("SELECT COUNT(*) FROM pair_counts").fetchone()[0]
    size_mb = db.stat().st_size / 2**20
    lines = ["# Background statistics (Turkish Wikipedia, Stanza)", "",
             f"- Words parsed: {meta.get('words_done', 0):,} "
             f"({meta.get('sentences_done', 0):,} sentences, {meta.get('articles_done', 0):,} articles)",
             f"- Sentences skipped because they occur in PARSEME train/dev: {meta.get('excluded', 0)}",
             f"- Pair events: {stats.total:,}; distinct (verb, dependent) pairs: {n_pairs:,}",
             f"- Database size: {size_mb:,.1f} MB", "",
             "## Most frequent relations", ""]
    lines += [f"- `{r}`: {c:,}" for r, c in rels]
    lines += ["", "## Probe pairs", "",
              "| Verb | Dependent | Note | Count | NPMI | LLR | t | Fixedness (1-H) | Top-signature share |",
              "|---|---|---|---|---|---|---|---|---|"]
    for verb, dep, note in PROBE_PAIRS:
        f = stats.features(verb, dep)
        lines.append(f"| {verb} | {dep} | {note} | {f['bg_count']} | {f['npmi']:.3f} | {f['llr']:.1f} "
                     f"| {f['t_score']:.2f} | {f['fix_entropy']:.3f} | {f['fix_top']:.3f} |")
    out = Path(cfg["paths"]["results_dir"]) / "background" / "report.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


def main() -> None:
    cfg = load_config()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--db", type=Path, default=cfg["paths"]["background_db"])
    ap.add_argument("--max-tokens", type=float, default=cfg["background"]["max_tokens"])
    ap.add_argument("--batch-docs", type=int, default=cfg["background"]["stanza_batch_size"])
    ap.add_argument("--flush-every", type=int, default=500, help="articles between flushes")
    ap.add_argument("--report", action="store_true", help="only write the sanity report")
    args = ap.parse_args()
    if args.report:
        report(cfg, args.db)
    else:
        build(cfg, args.db, int(args.max_tokens), args.batch_docs, args.flush_every)


if __name__ == "__main__":
    main()
