"""Step 2: S0 (Seen2Seen-style) baseline on the dev split, scored with the official evaluator."""

from __future__ import annotations

from pathlib import Path

from vmwe import load_config
from vmwe.cupt import load_split, write_cupt
from vmwe.evaluate import run_official
from vmwe.lexicon import build_train_lexicon
from vmwe.systems import s0_seen2seen


def main() -> None:
    cfg = load_config()
    data_dir = Path(cfg["paths"]["parseme_dir"])
    train = load_split(cfg, "train")
    dev = load_split(cfg, "dev")
    lexicon = build_train_lexicon(train, cfg["candidates"]["lexicon_max_depth"])
    print(f"Lexicon: {len(lexicon.entries)} training types")

    out_dir = Path(cfg["paths"]["results_dir"]) / "s0" / "dev"
    out_dir.mkdir(parents=True, exist_ok=True)
    pred_path = out_dir / "pred.cupt"
    write_cupt(pred_path, dev, s0_seen2seen.predict(dev, lexicon))
    report = run_official(cfg, data_dir / "dev.cupt", pred_path, out_dir, data_dir / "train.cupt")
    print(report)


if __name__ == "__main__":
    main()
