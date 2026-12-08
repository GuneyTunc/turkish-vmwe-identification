"""Step 7: one-off final evaluation on the test split.

This is the only script allowed to read test.cupt. Each system may be evaluated once: a lock file
in results/test/ records the run, and later runs for the same system are refused.
"""

from __future__ import annotations

import argparse
import datetime as dt
from pathlib import Path

from vmwe import load_config
from vmwe.cupt import load_split, write_cupt
from vmwe.evaluate import run_official
from vmwe.lexicon import build_train_lexicon

SYSTEMS = ("s0", "s1", "s1-hgb", "s2")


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
    raise SystemExit(f"System {system} is not implemented yet; the test split was not read.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--system", choices=SYSTEMS, required=True)
    ap.add_argument("--confirm-final", action="store_true",
                    help="Required: confirms this is the single final test run for the system.")
    args = ap.parse_args()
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
