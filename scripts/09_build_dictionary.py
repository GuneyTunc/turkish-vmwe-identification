"""Step 9: Turkish idiom dictionary from Vikisözlük (CC BY-SA), lemmatised with Stanza.

Fetches the page titles of "Kategori:Türkçe deyimler" and keeps multiword entries ending in an
infinitive. Writes data/raw/lexicons/viki_deyimler.txt (titles) and .jsonl (lemmatised entries);
neither goes into git. An existing title file is reused, so reruns use the same snapshot.
"""

from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

from vmwe import load_config
from vmwe.cupt import load_split
from vmwe.dictionary import form_lemmas, to_item
from vmwe.lexicon import build_train_lexicon
from vmwe.normalize import norm_lemma

API = "https://tr.wiktionary.org/w/api.php"
CATEGORY = "Kategori:Türkçe deyimler"
WORD = re.compile(r"^[a-zA-ZçğıöşüÇĞİÖŞÜâîûÂÎÛ'’]+$")


def fetch_titles() -> list[str]:
    titles, cont = [], {}
    while True:
        query = {"action": "query", "format": "json", "list": "categorymembers",
                 "cmtitle": CATEGORY, "cmnamespace": 0, "cmlimit": 500, **cont}
        req = urllib.request.Request(f"{API}?{urllib.parse.urlencode(query)}",
                                     headers={"User-Agent": "vmwe-course-project/0.1"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.load(resp)
        titles += [m["title"] for m in data["query"]["categorymembers"]]
        cont = data.get("continue", {})
        if not cont:
            return titles


def is_verbal_idiom(title: str) -> bool:
    words = title.split()
    return (len(words) >= 2 and all(WORD.match(w) for w in words)
            and words[-1].endswith(("mak", "mek")) and len(words[-1]) > 3)


def write_coverage(cfg: dict, n_titles: int, items: list) -> None:
    """How much of the dev VMWE types the dictionary covers (results/dictionary/report.md)."""
    train_types = set(build_train_lexicon(load_split(cfg, "train")).entries)
    keys = {tuple(sorted((anchor,) + others)) for anchor, others, _ in items}
    unseen = [k for s in load_split(cfg, "dev") for m in s.gold_mwes()
              if (k := tuple(sorted(norm_lemma(s.token(i).lemma) for i in m.token_ids))) not in train_types]
    lines = ["# Vikisözlük idiom dictionary", "",
             f"- Category titles: {n_titles}", f"- Verbal multiword entries kept: {len(items)}",
             f"- Distinct lemma types: {len(keys)}", f"- Of those also in train: {len(keys & train_types)}",
             f"- Unseen dev VMWEs: {len(unseen)}, of which in the dictionary: {sum(k in keys for k in unseen)}"]
    path = Path(cfg["paths"]["results_dir"]) / "dictionary" / "report.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


def main() -> None:
    import stanza

    cfg = load_config()
    out_dir = Path(cfg["paths"]["lexicon_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    raw = out_dir / "viki_deyimler.txt"
    if raw.exists():
        titles = raw.read_text(encoding="utf-8").splitlines()
    else:
        titles = fetch_titles()
        raw.write_text("\n".join(titles) + "\n", encoding="utf-8")

    kept = [t for t in titles if is_verbal_idiom(t)]
    nlp = stanza.Pipeline("tr", dir=str(cfg["paths"]["stanza_dir"]),
                          processors="tokenize,mwt,pos,lemma", tokenize_pretokenized=True,
                          use_gpu=True, download_method=None, logging_level="WARN")
    doc = nlp([t.split() for t in kept])
    known = form_lemmas(load_split(cfg, "train"))
    items = [to_item(sent.words, title.split(), known) for title, sent in zip(kept, doc.sentences)]

    path = out_dir / "viki_deyimler.jsonl"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for title, item in zip(kept, items):
            anchor, others, sigs = item
            f.write(json.dumps({"title": title, "anchor": anchor, "others": others, "sigs": sigs},
                               ensure_ascii=False) + "\n")
    print(f"titles: {len(titles)}, verbal multiword entries kept: {len(items)} -> {path}")
    write_coverage(cfg, len(titles), items)


if __name__ == "__main__":
    main()
