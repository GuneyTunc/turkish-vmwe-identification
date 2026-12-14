"""Step 12: how much do the frozen systems lose when morphology and syntax come from Stanza?

Dev only. Gold tokenisation is kept; LEMMA/UPOS/XPOS/FEATS/HEAD/DEPREL are replaced by Stanza's.
Models, thresholds and lexicons stay as frozen (trained on the corpus annotation).
Output: results/parsed_input/.
"""

from __future__ import annotations

import importlib
from pathlib import Path

from vmwe import load_config
from vmwe.cupt import load_split, write_cupt
from vmwe.evaluate import run_official
from vmwe.normalize import norm_lemma
from vmwe.parse import pipeline, reparse

get_predictor = importlib.import_module("07_final_test").get_predictor
parse_scores = importlib.import_module("06_train_s1").parse_scores


def main() -> None:
    cfg = load_config()
    data_dir = Path(cfg["paths"]["parseme_dir"])
    out_root = Path(cfg["paths"]["results_dir"]) / "parsed_input"
    train, dev = load_split(cfg, "train"), load_split(cfg, "dev")
    parsed = reparse(pipeline(cfg, pretokenized=True), dev)

    pairs = [(g, p) for a, b in zip(dev, parsed) for g, p in zip(a.tokens, b.tokens)]
    agree = {
        "lemma": sum(norm_lemma(g.lemma) == norm_lemma(p.lemma) for g, p in pairs),
        "UPOS": sum(g.upos == p.upos for g, p in pairs),
        "head": sum(g.head == p.head for g, p in pairs),
    }
    cols = ["MWE F1", "Token F1", "Seen F1", "Unseen F1", "Discontinuous F1", "VID F1", "LVC.full F1"]
    lines = ["# Frozen systems on dev with Stanza morphology and syntax", "",
             "Agreement with the corpus columns: "
             + ", ".join(f"{k} {100 * v / len(pairs):.1f}%" for k, v in agree.items()), "",
             "| System | Input | " + " | ".join(cols) + " |", "|---" * (len(cols) + 2) + "|"]
    for name, system in (("S0", "s0"), ("S1-LR", "s1"), ("S1-HGB", "s1-hgb"), ("S2", "s2"),
                         ("S1+S2", "s1s2")):
        predict = get_predictor(system)
        for label, sents in (("corpus", dev), ("Stanza", parsed)):
            out = out_root / f"{system}_{label.lower()}"
            out.mkdir(parents=True, exist_ok=True)
            write_cupt(out / "pred.cupt", dev, predict(cfg, train, sents))
            s = parse_scores(run_official(cfg, data_dir / "dev.cupt", out / "pred.cupt", out,
                                          data_dir / "train.cupt"))
            lines.append(f"| {name} | {label} | " + " | ".join(f"{s[c]:.2f}" for c in cols) + " |")
    (out_root / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
