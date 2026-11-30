"""Step 1: corpus statistics for train/dev, checked against the report (Table 4).

Test counts are taken from the release's own test-stats.md so that test.cupt is never read here.
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

from vmwe import load_config
from vmwe.cupt import load_split
from vmwe.normalize import norm_lemma
from vmwe.tree import adjacency, distances_from

# Numbers reported in NLP_Project_On_Rapor_v2 (Table 4), from Savary et al. (2023).
EXPECTED = {
    "train": {"sentences": 16730, "tokens": 248697, "VMWE": 5824, "VID": 3140, "LVC.full": 2679},
    "dev": {"sentences": 1396, "tokens": 20679, "VMWE": 466, "VID": 250, "LVC.full": 216},
    "test": {"sentences": 4180, "tokens": 62793, "VMWE": 1439, "VID": 751, "LVC.full": 688},
}


def split_stats(sents, max_dist: int) -> tuple[dict, Counter, Counter, Counter]:
    cats, sizes, rels = Counter(), Counter(), Counter()
    words = sum(len(s.tokens) for s in sents)
    ranges = sum(1 for s in sents for line in s.lines if line.split("	", 1)[0].count("-") == 1
                 and not line.startswith("#"))
    # The release's *-stats.md count multiword-token range lines ("6-7") as tokens too.
    stats = {"sentences": len(sents), "tokens": words + ranges, "words": words, "ranges": ranges,
             "VMWE": 0, "discontinuous": 0, "tree_reachable": 0}
    for s in sents:
        adj = None
        for m in s.gold_mwes():
            stats["VMWE"] += 1
            cats[m.category] += 1
            sizes[len(m.token_ids)] += 1
            ids = m.token_ids
            if ids[-1] - ids[0] + 1 != len(ids):
                stats["discontinuous"] += 1
            toks = [s.token(i) for i in ids]
            verbs = [t for t in toks if t.upos in ("VERB", "AUX")]
            anchor = (verbs[0] if verbs else toks[-1]).id
            adj = adj or adjacency(s)
            dist = distances_from(adj, anchor, max_dist)
            if all(i in dist for i in ids):
                stats["tree_reachable"] += 1
            for t in toks:
                if t.id != anchor:
                    rel = t.deprel if t.head == anchor else ("child-of-other" if t.head in ids else "not-direct")
                    rels[f"{t.upos}/{rel}"] += 1
    stats.update({c: cats[c] for c in ("VID", "LVC.full", "MVC")})
    return stats, cats, sizes, rels


def release_test_stats(parseme_dir: Path) -> dict:
    text = (parseme_dir / "test-stats.md").read_text(encoding="utf-8")
    grab = lambda pat: int(re.search(pat, text).group(1))
    return {"sentences": grab(r"Sentences: (\d+)"), "tokens": grab(r"Tokens: (\d+)"),
            "VMWE": grab(r"Total VMWEs: (\d+)"), "VID": grab(r"`VID`: (\d+)"),
            "LVC.full": grab(r"`LVC.full`: (\d+)")}


def main() -> None:
    cfg = load_config()
    max_dist = cfg["candidates"]["lexicon_max_depth"]
    lines = ["# PARSEME 1.3 TR — data statistics", ""]
    ok = True
    observed = {}
    details = {}
    for split in ("train", "dev"):
        stats, cats, sizes, rels = split_stats(load_split(cfg, split), max_dist)
        observed[split] = stats
        details[split] = (sizes, rels)
    observed["test"] = release_test_stats(Path(cfg["paths"]["parseme_dir"]))

    lines += ["| Split | Sentences | Tokens | VMWE | VID | LVC.full | Matches report |",
              "|---|---|---|---|---|---|---|"]
    for split, exp in EXPECTED.items():
        obs = observed[split]
        match = all(obs[k] == v for k, v in exp.items())
        ok &= match
        lines.append(f"| {split} | {obs['sentences']} | {obs['tokens']} | {obs['VMWE']} | "
                     f"{obs['VID']} | {obs['LVC.full']} | {'yes' if match else 'NO'} |")
    lines.append("")
    lines.append("Test counts come from the release's test-stats.md (test.cupt is not read here).")

    for split in ("train", "dev"):
        st = observed[split]
        sizes, rels = details[split]
        lines += ["", f"## {split}", "",
                  f"- Tokens: {st['tokens']} = {st['words']} syntactic words + "
                  f"{st['ranges']} multiword-token range lines (release counting)",
                  f"- Discontinuous VMWEs: {st['discontinuous']} / {st['VMWE']} "
                  f"({st['discontinuous'] / st['VMWE']:.1%})",
                  f"- All components within tree distance {max_dist} of the verbal anchor: "
                  f"{st['tree_reachable']} / {st['VMWE']} ({st['tree_reachable'] / st['VMWE']:.1%})",
                  f"- Components per VMWE: " + ", ".join(f"{k}: {v}" for k, v in sorted(sizes.items())),
                  "- Most frequent non-anchor component UPOS/relation to the anchor:"]
        for rel, n in rels.most_common(15):
            lines.append(f"  - `{rel}`: {n}")

    out = Path(cfg["paths"]["results_dir"]) / "data_stats.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    if not ok:
        raise SystemExit("Statistics do not match the report: check the data version.")


if __name__ == "__main__":
    main()
