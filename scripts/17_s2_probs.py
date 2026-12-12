"""Step 17: out-of-fold S2 (BERTurk) tag probabilities for the S1+S2 hybrid. Runs on Colab; never reads test.

The hybrid classifier may only see S2 probabilities from a model that was not trained on the
sentence in question, so one model is trained per job:

  fold<f>    train minus fold f          -> probabilities for fold f
  pair<a><b> train minus folds a and b   -> probabilities for folds a and b
  full       all of train                -> probabilities for dev (reuses models/s2_berturk)

Folds are those of vmwe.cv (sentence i belongs to fold i % 5). In the cross-validated hybrid,
outer fold f is predicted with fold<f>, and its training sentences of fold g with pair<f><g>.
The dev-stage hybrid is trained on fold<g> probabilities and applied with full.
Each job writes results/s2_probs/<job>.parquet (split, sent, tok, one column per tag) and is
skipped when that file exists, so an interrupted run resumes where it stopped.
"""

from __future__ import annotations

import argparse
import itertools
import json
import time
from pathlib import Path

import pandas as pd

from vmwe import load_config
from vmwe.cupt import load_split
from vmwe.cv import K
from vmwe.systems import s2_berturk

EPOCHS = 5  # best epoch on dev (results/s2/dev/best.json)


def jobs() -> list[str]:
    return [f"fold{f}" for f in range(K)] + [f"pair{a}{b}" for a, b in itertools.combinations(range(K), 2)]


def held_folds(job: str) -> tuple[int, ...]:
    return tuple(int(c) for c in job[4:]) if job.startswith(("fold", "pair")) else ()


def frame(split: str, index: list[int], probs) -> pd.DataFrame:
    parts = []
    for i, p in zip(index, probs):
        df = pd.DataFrame(p, columns=s2_berturk.TAGS)
        df.insert(0, "tok", range(1, len(p) + 1))
        df.insert(0, "sent", i)
        df.insert(0, "split", split)
        parts.append(df)
    return pd.concat(parts, ignore_index=True)


def full_model(cfg, train, epochs: int):
    """The dev-stage model if it was trained for exactly `epochs` epochs, else a new one."""
    model_dir = Path(cfg["paths"]["models_dir"]) / "s2_berturk"
    best = Path(cfg["paths"]["results_dir"]) / "s2" / "dev" / "best.json"
    if model_dir.exists() and best.exists() and json.loads(best.read_text())["best_epoch"] == epochs:
        import torch
        from transformers import AutoModelForTokenClassification, AutoTokenizer

        print(f"full: reusing {model_dir}", flush=True)
        device = "cuda" if torch.cuda.is_available() else "cpu"
        model = AutoModelForTokenClassification.from_pretrained(model_dir).to(device)
        return model, AutoTokenizer.from_pretrained(model_dir), device
    print(f"full: training on {len(train):,} sentences for {epochs} epochs", flush=True)
    return s2_berturk.train_model(train, epochs, cfg["seed"])


def run_job(cfg, job: str, train, dev, epochs: int) -> pd.DataFrame:
    if job == "full":
        model, tokenizer, device = full_model(cfg, train, epochs)
        return frame("dev", list(range(len(dev))), s2_berturk.token_probs(model, tokenizer, dev, device))
    held = held_folds(job)
    fit = [s for i, s in enumerate(train) if i % K not in held]
    index = [i for i in range(len(train)) if i % K in held]
    print(f"{job}: training on {len(fit):,} sentences for {epochs} epochs", flush=True)
    model, tokenizer, device = s2_berturk.train_model(fit, epochs, cfg["seed"])
    return frame("train", index, s2_berturk.token_probs(model, tokenizer, [train[i] for i in index], device))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--epochs", type=int, default=EPOCHS)
    ap.add_argument("--only", nargs="*", help="run only these jobs (default: all)")
    ap.add_argument("--limit", type=int, help="smoke test: use only this many train sentences")
    args = ap.parse_args()
    cfg = load_config()
    train, dev = load_split(cfg, "train"), load_split(cfg, "dev")
    tag = ""
    if args.limit:
        train, dev, tag = train[:args.limit], dev[:64], "_smoke"
    out = Path(cfg["paths"]["results_dir"]) / f"s2_probs{tag}"
    out.mkdir(parents=True, exist_ok=True)

    todo = args.only or jobs() + ["full"]
    for n, job in enumerate(todo, 1):
        path = out / f"{job}.parquet"
        if path.exists():
            print(f"[{n}/{len(todo)}] {job}: done, skipping", flush=True)
            continue
        started = time.time()
        print(f"[{n}/{len(todo)}] {job}", flush=True)
        df = run_job(cfg, job, train, dev, args.epochs)
        tmp = path.with_suffix(".tmp")
        df.to_parquet(tmp, index=False)
        tmp.replace(path)  # only complete files count as done
        print(f"[{n}/{len(todo)}] {job}: {len(df):,} tokens in {(time.time() - started) / 60:.1f} min",
              flush=True)
    (out / "epochs.txt").write_text(str(args.epochs))


if __name__ == "__main__":
    main()
