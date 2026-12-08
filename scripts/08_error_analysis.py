"""Step 8: S1 error analysis on dev (never reads test).

Follows every gold VMWE through the pipeline (candidate generation -> classifier threshold ->
overlap resolution -> category) and summarises the false positives. Uses the saved models and the
dev feature table; changes nothing. Output: results/s1/dev/error_analysis.md.
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path

import joblib
import pandas as pd

from vmwe import load_config
from vmwe.cupt import load_split
from vmwe.dictionary import build_s1_lexicon
from vmwe.features import CATEGORICAL, NUMERIC, relation
from vmwe.normalize import norm_lemma
from vmwe.systems.s1_hybrid import mwe_f1, predict_mwes

KINDS = ("hgb", "lr")
STAGES = ["not a candidate", "below threshold", "lost in overlap", "found, wrong category", "correct"]


def table(header: list[str], rows: list[list]) -> list[str]:
    out = ["| " + " | ".join(header) + " |", "|---" * len(header) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return out + [""]


def key_of(sent, ids) -> tuple[str, ...]:
    return tuple(sorted(norm_lemma(sent.token(i).lemma) for i in ids))


def text_of(sent, ids) -> str:
    return " ".join(sent.token(i).form for i in ids)


def miss_reason(sent, ids, light: set[str]) -> str:
    """Why dependency generation did not propose this gold token set."""
    if len(ids) != 2:
        return f"{len(ids)} components"
    toks = [sent.token(i) for i in ids]
    verbs = [t for t in toks if t.upos == "VERB" or (t.upos == "AUX" and norm_lemma(t.lemma) in light)]
    if not verbs:
        return "no verbal component by UPOS"
    v = verbs[-1]
    c = next(t for t in toks if t.id != v.id)
    rel = relation(sent, v.id, c.id)
    if rel == "indirect":
        return "components not directly linked"
    return f"{rel}, component UPOS {c.upos}"


def main() -> None:
    cfg = load_config()
    light = set(cfg["light_verbs"])
    processed = Path(cfg["paths"]["processed_dir"])
    train, dev = load_split(cfg, "train"), load_split(cfg, "dev")
    lexicon = build_s1_lexicon(cfg, train)
    train_types = {k for k, e in lexicon.entries.items() if e.in_train}
    df = pd.read_parquet(processed / "features_dev.parquet")
    cand_index = {(r.sent_idx, tuple(map(int, r.token_ids.split()))): i
                  for i, r in enumerate(df.itertuples())}

    gold = []  # one record per gold VMWE
    for si, sent in enumerate(dev):
        for m in sent.gold_mwes():
            gold.append({
                "si": si, "ids": m.token_ids, "cat": m.category,
                "seen": key_of(sent, m.token_ids) in train_types,
                "disc": max(m.token_ids) - min(m.token_ids) + 1 > len(m.token_ids),
                "cand": cand_index.get((si, m.token_ids)),
            })
    groups = [
        ("all", lambda g: True),
        ("seen", lambda g: g["seen"]),
        ("unseen", lambda g: not g["seen"]),
        ("continuous", lambda g: not g["disc"]),
        ("discontinuous", lambda g: g["disc"]),
        ("VID", lambda g: g["cat"] == "VID"),
        ("LVC.full", lambda g: g["cat"] == "LVC.full"),
    ]

    out = ["# S1 error analysis on dev", "",
           "Seen/unseen here means the normalised lemma multiset occurs in train; the official",
           "evaluator's definition can differ slightly.", ""]

    reasons = Counter(miss_reason(dev[g["si"]], g["ids"], light) for g in gold if g["cand"] is None)
    out += ["## Gold VMWEs missing from the candidates (same for both models)", ""]
    out += table(["Reason", "Count"], [[k, v] for k, v in reasons.most_common()])

    for kind in KINDS:
        bundle = joblib.load(Path(cfg["paths"]["models_dir"]) / f"s1_{kind}.joblib")
        thr = bundle["threshold"]
        proba = bundle["model"].predict_proba(df[NUMERIC + CATEGORICAL])[:, 1]
        preds = predict_mwes(df, proba, thr, len(dev), light)
        p, r, f = mwe_f1(dev, preds)
        pred_cat = {(si, m.token_ids): m.category for si, ms in enumerate(preds) for m in ms}

        for g in gold:
            key = (g["si"], g["ids"])
            g["p"] = None if g["cand"] is None else float(proba[g["cand"]])
            if key in pred_cat:
                g["stage"] = "correct" if pred_cat[key] == g["cat"] else "found, wrong category"
            elif g["cand"] is None:
                g["stage"] = "not a candidate"
            elif g["p"] < thr:
                g["stage"] = "below threshold"
            else:
                g["stage"] = "lost in overlap"

        out += [f"## {kind.upper()} (threshold {thr:.3f}; MWE P {p:.4f}, R {r:.4f}, F {f:.4f})", "",
                "### Where gold VMWEs end up", ""]
        rows = []
        for name, keep in groups:
            sub = [g for g in gold if keep(g)]
            c = Counter(g["stage"] for g in sub)
            rows.append([name, len(sub)] + [c[s] for s in STAGES])
        out += table(["Group", "Gold"] + STAGES, rows)

        out += ["### Probability of gold candidates rejected by the threshold", ""]
        bins = [(0.0, 0.1), (0.1, 0.5), (0.5, thr)]
        rows = []
        for name, keep in groups[1:5]:
            ps = [g["p"] for g in gold if keep(g) and g["stage"] == "below threshold"]
            rows.append([name] + [sum(lo <= x < hi for x in ps) for lo, hi in bins])
        out += table(["Group"] + [f"[{lo:.2f}, {hi:.2f})" for lo, hi in bins], rows)

        gold_sets: dict[int, list[set]] = {}
        for g in gold:
            gold_sets.setdefault(g["si"], []).append(set(g["ids"]))
        exact = {(g["si"], g["ids"]) for g in gold}
        fps = [(si, ids) for si, ids in pred_cat if (si, ids) not in exact]
        partial = [x for x in fps if any(set(x[1]) & s for s in gold_sets.get(x[0], []))]
        unseen_fp = [x for x in fps if key_of(dev[x[0]], x[1]) not in train_types]
        disc_fp = [x for x in fps if max(x[1]) - min(x[1]) + 1 > len(x[1])]
        out += ["### False positives", ""]
        out += table(["Kind", "Count"], [
            ["all", len(fps)], ["overlapping a gold VMWE (boundary error)", len(partial)],
            ["no overlap with gold", len(fps) - len(partial)], ["unseen type", len(unseen_fp)],
            ["discontinuous", len(disc_fp)]])

        by_type = Counter(key_of(dev[si], ids) for si, ids in fps)
        rows = []
        for key, n in by_type.most_common(15):
            e = lexicon.get(key)
            tp = sum(1 for g in gold if (g["si"], g["ids"]) in pred_cat and key_of(dev[g["si"]], g["ids"]) == key)
            rows.append([" + ".join(key), n, tp, f"{e.idiomaticity:.2f}" if e and e.in_train else "-"])
        out += table(["Type", "False positives", "True positives", "Train idiomaticity"], rows)
        verbs = Counter(df.iloc[cand_index[x]].verb_lemma for x in fps)
        out += table(["Verb lemma", "False positives"], [[k, v] for k, v in verbs.most_common(10)])

        wrong = [g for g in gold if g["stage"] == "found, wrong category"]
        conf = Counter((g["cat"], pred_cat[(g["si"], g["ids"])], "seen" if g["seen"] else "unseen")
                       for g in wrong)
        out += ["### Category errors", ""]
        out += table(["Gold", "Predicted", "Type", "Count"], [[*k, v] for k, v in conf.most_common()])

        out += ["### Examples", ""]
        for title, sel in [
            ("Missed unseen (highest probability)", lambda g: not g["seen"] and g["stage"] == "below threshold"),
            ("Missed seen (highest probability)", lambda g: g["seen"] and g["stage"] == "below threshold"),
            ("Missed discontinuous", lambda g: g["disc"] and g["stage"] in STAGES[:3]),
        ]:
            sub = sorted((g for g in gold if sel(g)), key=lambda g: -(g["p"] or 0.0))[:12]
            out += [f"**{title}**", ""]
            out += table(["Tokens", "Lemmas", "Gold", "p"], [
                [text_of(dev[g["si"]], g["ids"]), " + ".join(key_of(dev[g["si"]], g["ids"])), g["cat"],
                 "-" if g["p"] is None else f"{g['p']:.3f}"] for g in sub])

    path = Path(cfg["paths"]["results_dir"]) / "s1" / "dev" / "error_analysis.md"
    path.write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
