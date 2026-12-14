"""Step 7: one-off final evaluation on the test split.

This is the only script allowed to read test.cupt. Each system may be evaluated once: a lock file
in results/test/ records the run, and later runs for the same system are refused.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
from pathlib import Path

from vmwe import load_config
from vmwe.cupt import load_split, write_cupt
from vmwe.evaluate import run_official
from vmwe.lexicon import build_train_lexicon

SYSTEMS = ("s0", "s1", "s1-hgb", "s2", "s1s2")


def get_predictor(system: str):
    """Return predict(cfg, train, test) for an implemented system; fail before test is read."""
    if system == "s0":
        from vmwe.systems import s0_seen2seen

        def run(cfg, train, test):
            lexicon = build_train_lexicon(train, cfg["candidates"]["lexicon_max_depth"])
            return s0_seen2seen.predict(test, lexicon)
        return run
    if system in ("s1", "s1-hgb"):
        import joblib

        from vmwe.background import BackgroundStats
        from vmwe.dictionary import build_s1_lexicon, dictionary_path
        from vmwe.systems import s1_hybrid

        kind = "lr" if system == "s1" else "hgb"
        cfg = load_config()
        model_path = Path(cfg["paths"]["models_dir"]) / f"s1_{kind}.joblib"
        if not model_path.exists():
            raise SystemExit(f"{model_path} missing; run scripts/06_train_s1.py first. Test was not read.")
        for needed in (dictionary_path(cfg), Path(cfg["paths"]["background_db"])):
            if not needed.exists():
                raise SystemExit(f"{needed} missing. Test was not read.")
        bundle = joblib.load(model_path)

        def run(cfg, train, test):
            lexicon = build_s1_lexicon(cfg, train)
            bg = BackgroundStats(Path(cfg["paths"]["background_db"]))
            return s1_hybrid.predict_sentences(test, cfg, lexicon, bg, bundle)
        return run
    if system == "s2":
        cfg = load_config()
        model_dir = Path(cfg["paths"]["models_dir"]) / "s2_berturk"
        if not (model_dir / "model.safetensors").exists():
            raise SystemExit(f"{model_dir} missing (download it from Drive). Test was not read.")
        import torch
        from transformers import AutoModelForTokenClassification, AutoTokenizer

        from vmwe.systems import s2_berturk

        def run(cfg, train, test):
            device = "cuda" if torch.cuda.is_available() else "cpu"
            model = AutoModelForTokenClassification.from_pretrained(model_dir).to(device)
            return s2_berturk.predict(model, AutoTokenizer.from_pretrained(model_dir), test, device)
        return run
    if system == "s1s2":
        import json

        import joblib

        from vmwe.background import BackgroundStats
        from vmwe.dictionary import build_s1_lexicon
        from vmwe.systems import s1_s2

        cfg = load_config()
        bundle_path = Path(cfg["paths"]["models_dir"]) / "frozen" / "s1h_frozen.joblib"
        manifest = Path(cfg["paths"]["results_dir"]) / "frozen" / "hybrid_manifest.json"
        model_dir = Path(cfg["paths"]["models_dir"]) / "s2_berturk"
        if not bundle_path.exists() or not manifest.exists():
            raise SystemExit("Hybrid is not frozen; run scripts/20_freeze_hybrid.py. Test was not read.")
        if not any(k.startswith("s2_model_") for k in json.loads(manifest.read_text())["sha256"]):
            raise SystemExit("S2 model not recorded; run scripts/20_freeze_hybrid.py --add-s2-model. "
                             "Test was not read.")
        import subprocess
        import sys

        check = subprocess.run([sys.executable, "scripts/20_freeze_hybrid.py", "--verify"],
                               capture_output=True, text=True)
        if check.returncode != 0:
            raise SystemExit(f"Frozen hybrid check failed: {check.stderr.strip()} Test was not read.")
        import torch
        from transformers import AutoModelForTokenClassification, AutoTokenizer

        from vmwe.systems.s2_berturk import token_probs

        bundle = joblib.load(bundle_path)

        def run(cfg, train, test):
            device = "cuda" if torch.cuda.is_available() else "cpu"
            model = AutoModelForTokenClassification.from_pretrained(model_dir).to(device)
            probs = token_probs(model, AutoTokenizer.from_pretrained(model_dir), test, device)
            lexicon = build_s1_lexicon(cfg, train)
            bg = BackgroundStats(Path(cfg["paths"]["background_db"]))
            return s1_s2.predict_sentences(test, cfg, lexicon, bg, bundle, probs)
        return run
    raise SystemExit(f"System {system} is not implemented yet; the test split was not read.")


def analyze_saved() -> None:
    """Post-hoc statistics on the saved test predictions; runs no system and changes none.

    Paired bootstrap over sentences, and a rescoring with "unseen" defined against train+dev
    (the PARSEME 1.2 shared task convention). Output: results/test/analysis.md.
    """
    from itertools import combinations

    import numpy as np

    from vmwe.bootstrap import bootstrap_f1, f1, sentence_counts
    from vmwe.cupt import read_cupt

    cfg = load_config()
    results = Path(cfg["paths"]["results_dir"]) / "test"
    names = {"S0": "s0", "S1-LR": "s1", "S1-HGB": "s1-hgb", "S2": "s2", "S1+S2": "s1s2"}
    missing = [d for d in names.values() if not (results / d / "pred.cupt").exists()]
    if missing:
        raise SystemExit(f"No saved predictions for {missing}. Test was not read.")
    test = load_split(cfg, "test", allow_test=True)
    counts = {n: sentence_counts(test, read_cupt(results / d / "pred.cupt")) for n, d in names.items()}
    boot = bootstrap_f1(counts)

    lines = ["# Post-hoc analysis of the saved test predictions", "",
             "## Sentence bootstrap of MWE F1 (10,000 resamples, 95% percentile interval)", "",
             "| System | F1 | 95% interval |", "|---|---|---|"]
    for n in names:
        lo, hi = np.percentile(boot[n], [2.5, 97.5]) * 100
        lines.append(f"| {n} | {100 * f1(counts[n].sum(0)):.2f} | {lo:.2f} – {hi:.2f} |")
    lines += ["", "| Difference (paired) | Mean | 95% interval | Share of resamples <= 0 |", "|---|---|---|---|"]
    for a, b in combinations(names, 2):
        diff = (boot[b] - boot[a]) * 100
        lo, hi = np.percentile(diff, [2.5, 97.5])
        lines.append(f"| {b} − {a} | {diff.mean():.2f} | {lo:.2f} – {hi:.2f} | {np.mean(diff <= 0):.4f} |")

    data_dir = Path(cfg["paths"]["parseme_dir"])
    train_dev = Path(cfg["paths"]["processed_dir"]).resolve() / "train_dev.cupt"
    write_cupt(train_dev, load_split(cfg, "train") + load_split(cfg, "dev"))
    lines += ["", "## Unseen defined against train+dev", "",
              "| System | Unseen gold | Unseen P | Unseen R | Unseen F1 | Seen F1 |", "|---|---|---|---|---|---|"]
    for n, d in names.items():
        report = run_official(cfg, (data_dir / "test.cupt").resolve(), (results / d / "pred.cupt").resolve(),
                              results / d / "train_dev", train_dev)
        u = re.search(r"Unseen-in-train: MWE-based: P=\S+?=([\d.]+) R=\d+/(\d+)=([\d.]+) F=([\d.]+)", report)
        seen = re.search(r"\* Seen-in-train: MWE-based: .*F=([\d.]+)", report)
        lines.append(f"| {n} | {u[2]} | {100 * float(u[1]):.2f} | {100 * float(u[3]):.2f} | "
                     f"{100 * float(u[4]):.2f} | {100 * float(seen[1]):.2f} |")
    (results / "analysis.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--system", choices=SYSTEMS)
    ap.add_argument("--analyze-saved", action="store_true",
                    help="Statistics on already saved test predictions; runs no system.")
    ap.add_argument("--confirm-final", action="store_true",
                    help="Required: confirms this is the single final test run for the system.")
    args = ap.parse_args()
    if args.analyze_saved:
        analyze_saved()
        return
    if not args.system:
        ap.error("--system is required")
    if not args.confirm_final:
        raise SystemExit("Refusing to touch the test split without --confirm-final.")

    cfg = load_config()
    out_dir = Path(cfg["paths"]["results_dir"]) / "test" / args.system
    lock = Path(cfg["paths"]["results_dir"]) / "test" / f"{args.system}.lock"
    if lock.exists():
        raise SystemExit(f"{args.system} was already evaluated on test ({lock.read_text().strip()}). "
                         "The test split may be used only once per system.")

    predictor = get_predictor(args.system)
    data_dir = Path(cfg["paths"]["parseme_dir"])
    train = load_split(cfg, "train")
    test = load_split(cfg, "test", allow_test=True)
    lock.parent.mkdir(parents=True, exist_ok=True)
    lock.write_text(f"run started {dt.datetime.now().isoformat(timespec='seconds')}\n", encoding="utf-8")

    out_dir.mkdir(parents=True, exist_ok=True)
    pred_path = out_dir / "pred.cupt"
    write_cupt(pred_path, test, predictor(cfg, train, test))
    print(run_official(cfg, data_dir / "test.cupt", pred_path, out_dir, data_dir / "train.cupt"))


if __name__ == "__main__":
    main()
