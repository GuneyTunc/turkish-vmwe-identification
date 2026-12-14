"""Step 13: do the frozen systems separate idiomatic from literal uses?

Data: coltekin/turkish-idioms (CC BY 4.0), data/raw/turkish_idioms/turkish-idioms.tsv. Rows that
have both an idiomatic example and a literal-use sentence give one pair. Sentences are parsed with
Stanza and the frozen systems (S0, S1, S2 and the S1+S2 hybrid) run unchanged. The target idiom counts as detected when a predicted
MWE contains the lemma of its verb and at least one other lemma of the idiom.
Pairs whose lemmas Stanza does not recover in both sentences are reported separately.
Output: results/literal/summary.md.
"""

from __future__ import annotations

import csv
import importlib
import re
from pathlib import Path

from vmwe import load_config
from vmwe.cupt import load_split
from vmwe.lexicon import build_train_lexicon
from vmwe.normalize import norm_lemma
from vmwe.parse import pipeline, to_sentence

get_predictor = importlib.import_module("07_final_test").get_predictor
EMPTY = {"", "-", "na"}


def load_pairs(path: Path) -> list[tuple[str, str, str]]:
    with open(path, encoding="utf-8") as f:
        rows = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        return [(r["idiom"], r["sample"].strip(), r["literal"].strip()) for r in rows
                if (r["sample"] or "").strip().lower() not in EMPTY
                and (r["literal"] or "").strip().lower() not in EMPTY]


def idiom_lemmas(nlp, forms: list[str]) -> list[tuple[set[str], str]]:
    """(other lemmas/forms, verb lemma) per idiom; bracketed optional parts are dropped."""
    cleaned = [re.sub(r"\([^)]*\)", " ", f).split() for f in forms]
    doc = nlp("\n\n".join(" ".join(words) for words in cleaned))
    if len(doc.sentences) != len(cleaned):
        doc_sents = [nlp(" ".join(words)).sentences[0] for words in cleaned]
    else:
        doc_sents = doc.sentences
    out = []
    for words, sent in zip(cleaned, doc_sents):
        verb = norm_lemma(words[-1])
        verb = verb[:-3] if verb.endswith(("mak", "mek")) else verb
        others = {norm_lemma(w.lemma or w.text) for w in sent.words[:-1]}
        others |= {norm_lemma(w) for w in words[:-1]}
        out.append((others, verb))
    return out


def present(sent, others: set[str], verb: str) -> bool:
    keys = [{norm_lemma(t.lemma), norm_lemma(t.form)} for t in sent.tokens]
    return any(verb in k for k in keys) and any(k & others for k in keys)


def detected(sent, mwes, others: set[str], verb: str) -> bool:
    for m in mwes:
        lemmas = [norm_lemma(sent.token(i).lemma) for i in m.token_ids]
        forms = [norm_lemma(sent.token(i).form) for i in m.token_ids]
        if verb in lemmas and (set(lemmas + forms) - {verb}) & others:
            return True
    return False


def sign_test(a: int, b: int) -> float:
    """Exact two-sided binomial sign test of a vs b discordant pairs (p = 1/2)."""
    from math import comb

    n, k = a + b, min(a, b)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0


def main() -> None:
    cfg = load_config()
    pairs = load_pairs(Path(cfg["paths"]["parseme_dir"]).parents[1] / "turkish_idioms" / "turkish-idioms.tsv")
    nlp = pipeline(cfg)
    targets = idiom_lemmas(nlp, [p[0] for p in pairs])
    # A text may be split into several sentences; keep the list of parses per example.
    parses = {col: [[to_sentence(s.words) for s in nlp(p[col]).sentences] for p in pairs] for col in (1, 2)}
    usable = [i for i, (others, verb) in enumerate(targets)
              if all(any(present(s, others, verb) for s in parses[c][i]) for c in (1, 2))]
    train = load_split(cfg, "train")
    train_types = set(build_train_lexicon(train).entries)
    seen = [i for i in usable if any({targets[i][1], o} in [set(t) for t in train_types if len(t) == 2]
                                     for o in targets[i][0])]

    lines = ["# Idiomatic vs literal use (coltekin/turkish-idioms, Stanza parses)", "",
             f"- Pairs with both sentences: {len(pairs)}",
             f"- Pairs where the idiom's lemmas are found in both parses (used): {len(usable)}",
             f"- Of those, two-word type seen in PARSEME train: {len(seen)}", "",
             "Only idiomatic / only literal: pairs flagged in just one of the two sentences. p: exact",
             "two-sided sign test on those pairs (no separation: both directions equally likely).", "",
             "| System | Subset | Pairs | Idiomatic detected | Literal flagged | "
             "Only idiomatic | Only literal | Sign test p | Precision | F1 |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for name, system in (("S0", "s0"), ("S1-LR", "s1"), ("S1-HGB", "s1-hgb"), ("S2", "s2"),
                         ("S1+S2", "s1s2")):
        predict = get_predictor(system)
        hits = {}
        for col in (1, 2):
            flat = [s for group in parses[col] for s in group]
            preds = iter(predict(cfg, train, flat))
            hits[col] = [any([detected(s, next(preds), *targets[i]) for s in group])
                         for i, group in enumerate(parses[col])]
        for label, ids in (("all", usable), ("seen in train", seen),
                           ("not seen", [i for i in usable if i not in set(seen)])):
            n = len(ids)
            tp, fp = sum(hits[1][i] for i in ids), sum(hits[2][i] for i in ids)
            only = sum(hits[1][i] and not hits[2][i] for i in ids)
            only_lit = sum(hits[2][i] and not hits[1][i] for i in ids)
            precision = tp / (tp + fp) if tp + fp else 0.0
            f1 = 2 * tp / (n + tp + fp) if n else 0.0
            lines.append(f"| {name} | {label} | {n} | {tp} ({100 * tp / max(n, 1):.1f}%) | "
                         f"{fp} ({100 * fp / max(n, 1):.1f}%) | {only} | {only_lit} | {sign_test(only, only_lit):.2g} | "
                         f"{100 * precision:.1f} | {100 * f1:.1f} |")
    out = Path(cfg["paths"]["results_dir"]) / "literal" / "summary.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
