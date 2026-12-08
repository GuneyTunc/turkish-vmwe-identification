"""Step 15: train and measure S2 (BERTurk). Runs on Colab or locally; never reads test.

--stage dev  trains on train, scores dev after every epoch, keeps the best epoch's model.
--stage cv   5-fold yardstick on train with that number of epochs (finished folds are skipped).
Outputs: results/s2/dev/, results/cv/s2/, models/s2_berturk/.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from vmwe import load_config
from vmwe.cupt import load_split, read_cupt, write_cupt
from vmwe.cv import K, score_folds, split, with_header
from vmwe.evaluate import run_official
from vmwe.systems import s2_berturk
from vmwe.systems.s1_hybrid import mwe_f1


def run_dev(cfg, train, dev, epochs: int, out: Path, model_dir: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    history = []

    def on_epoch(epoch, model, tokenizer, device):
        preds = s2_berturk.predict(model, tokenizer, dev, device)
        p, r, f = mwe_f1(dev, preds)
        history.append({"epoch": epoch, "P": p, "R": r, "F1": f})
        print(f"  dev MWE P/R/F: {p:.4f} / {r:.4f} / {f:.4f}", flush=True)
        if f >= max(h["F1"] for h in history):
            write_cupt(out / "pred.cupt", dev, preds)
            model.save_pretrained(model_dir)
            tokenizer.save_pretrained(model_dir)

    s2_berturk.train_model(train, epochs, cfg["seed"], on_epoch=on_epoch)
    best = max(history, key=lambda h: h["F1"])
    (out / "best.json").write_text(json.dumps({"best_epoch": best["epoch"], "max_epochs": epochs,
                                               "history": history}, indent=2), encoding="utf-8")
    work = Path(cfg["paths"]["processed_dir"])
    work.mkdir(parents=True, exist_ok=True)
    gold, known = work / "s2_dev_gold.cupt", work / "s2_dev_train.cupt"
    write_cupt(gold, dev)
    write_cupt(known, train)
    print(run_official(cfg, gold.resolve(), (out / "pred.cupt").resolve(), out, known.resolve()))


def run_cv(cfg, train, epochs: int, out: Path) -> None:
    preds = []
    for fold in range(K):
        rest, held = split(train, fold)
        done = out / f"fold{fold}" / "pred.cupt"
        stamp = done.with_name("epochs.txt")
        if done.exists() and stamp.exists() and stamp.read_text().strip() == str(epochs):
            print(f"fold {fold}: already predicted, skipping")
            preds.append([s.gold_mwes() for s in read_cupt(done)])
            continue
        print(f"fold {fold}: training on {len(rest):,} sentences for {epochs} epochs", flush=True)
        model, tokenizer, device = s2_berturk.train_model(rest, epochs, cfg["seed"])
        preds.append(s2_berturk.predict(model, tokenizer, held, device))
        done.parent.mkdir(parents=True, exist_ok=True)
        write_cupt(done, with_header(held, train), preds[-1])
        stamp.write_text(str(epochs))
        del model
    print(score_folds(cfg, train, preds, out, "S2 (BERTurk)"))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--stage", choices=("dev", "cv"), required=True)
    ap.add_argument("--epochs", type=int, help="dev: epochs to try (default 5); cv: default from dev")
    ap.add_argument("--limit", type=int, help="smoke test: use only this many train sentences")
    args = ap.parse_args()
    cfg = load_config()
    results = Path(cfg["paths"]["results_dir"])
    models = Path(cfg["paths"]["models_dir"])
    train, dev = load_split(cfg, "train"), load_split(cfg, "dev")
    tag = ""
    if args.limit:
        train, dev, tag = train[:args.limit], dev[:64], "_smoke"

    dev_dir = results / f"s2{tag}" / "dev"
    if args.stage == "dev":
        run_dev(cfg, train, dev, args.epochs or 5, dev_dir, models / f"s2_berturk{tag}")
    else:
        epochs = args.epochs or json.loads((dev_dir / "best.json").read_text(encoding="utf-8"))["best_epoch"]
        run_cv(cfg, train, epochs, results / "cv" / f"s2{tag}")


if __name__ == "__main__":
    main()
