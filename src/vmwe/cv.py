"""Cross-validation yardstick for unseen VMWEs, shared by every system.

Train is split into K folds (the same interleaved folds as `kfold_lexicons`). A system predicts
each fold after training on the others; the official evaluator scores that fold with the others
as its training file, so "unseen" is relative to what the system could learn from. Counts are
pooled over folds. This gives roughly ten times more unseen examples than dev.
"""

from __future__ import annotations

import re
from pathlib import Path

from .cupt import MWE, Sentence, write_cupt
from .evaluate import run_official

K = 5
GROUPS = {
    "all": "## Global evaluation\n* MWE-based:",
    "seen": "* Seen-in-train: MWE-based:",
    "unseen": "* Unseen-in-train: MWE-based:",
    "discontinuous": "* Discontinuous: MWE-based:",
    "VID": "* VID: MWE-based:",
    "LVC.full": "* LVC.full: MWE-based:",
}
Counts = tuple[int, int, int, int]  # matched predictions, predictions, matched gold, gold


def split(sentences: list[Sentence], fold: int, k: int = K) -> tuple[list[Sentence], list[Sentence]]:
    """(training part, held-out part) of one fold."""
    rest = [s for i, s in enumerate(sentences) if i % k != fold]
    return rest, sentences[fold::k]


def with_header(sentences: list[Sentence], source: list[Sentence]) -> list[Sentence]:
    """Ensure a subset starts with the corpus' global.columns line, which the evaluator requires."""
    header = next(line for line in source[0].lines if line.startswith("# global.columns"))
    first = sentences[0]
    if header in first.lines:
        return sentences
    shifted = Sentence([header, *first.lines], first.tokens,
                       {tid: i + 1 for tid, i in first.token_line.items()})
    return [shifted, *sentences[1:]]


def parse_counts(report: str) -> dict[str, Counts]:
    out = {}
    for name, prefix in GROUPS.items():
        m = re.search(re.escape(prefix) + r" P=(\d+)/(\d+)=\S+ R=(\d+)/(\d+)=", report)
        out[name] = tuple(map(int, m.groups())) if m else (0, 0, 0, 0)
    return out


def prf(c: Counts) -> tuple[float, float, float]:
    p = c[0] / c[1] if c[1] else 0.0
    r = c[2] / c[3] if c[3] else 0.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def score_folds(cfg: dict, train: list[Sentence], predictions: list[list[list[MWE]]],
                out_dir: Path, name: str) -> str:
    """Score fold predictions with the official evaluator and write <out_dir>/summary.md."""
    work = Path(cfg["paths"]["processed_dir"]) / "cv"
    work.mkdir(parents=True, exist_ok=True)
    pooled = {g: [0, 0, 0, 0] for g in GROUPS}
    per_fold_unseen = []
    for fold, preds in enumerate(predictions):
        rest, held = (with_header(part, train) for part in split(train, fold, len(predictions)))
        gold, known = work / f"gold{fold}.cupt", work / f"train{fold}.cupt"
        write_cupt(gold, held)
        write_cupt(known, rest)
        fold_dir = Path(out_dir) / f"fold{fold}"
        fold_dir.mkdir(parents=True, exist_ok=True)
        write_cupt(fold_dir / "pred.cupt", held, preds)
        counts = parse_counts(run_official(cfg, gold.resolve(), (fold_dir / "pred.cupt").resolve(),
                                           fold_dir, known.resolve()))
        for g in GROUPS:
            pooled[g] = [a + b for a, b in zip(pooled[g], counts[g])]
        per_fold_unseen.append(100 * prf(counts["unseen"])[2])

    lines = [f"# {name}: {len(predictions)}-fold cross-validation on train (official evaluator)", "",
             "| Group | Gold | Predicted | P | R | F1 |", "|---|---|---|---|---|---|"]
    for g in GROUPS:
        p, r, f = prf(tuple(pooled[g]))
        lines.append(f"| {g} | {pooled[g][3]} | {pooled[g][1]} | {100 * p:.2f} | {100 * r:.2f} | {100 * f:.2f} |")
    lines += ["", "Unseen F1 per fold: " + ", ".join(f"{x:.2f}" for x in per_fold_unseen)]
    report = "\n".join(lines) + "\n"
    (Path(out_dir) / "summary.md").write_text(report, encoding="utf-8")
    return report
