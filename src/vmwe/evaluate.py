"""Wrapper around the official PARSEME evaluation script."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def run_official(cfg: dict, gold: Path, pred: Path, out_dir: Path, train: Path | None = None) -> str:
    """Run tools/parseme/evaluate.py and save its report as score.txt in `out_dir`."""
    script = Path(cfg["paths"]["parseme_tools"]) / "evaluate.py"
    if not script.exists():
        raise FileNotFoundError(f"Official evaluation script not found: {script}")
    cmd = [sys.executable, str(script), "--gold", str(gold), "--pred", str(pred)]
    if train is not None:
        cmd += ["--train", str(train)]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                          cwd=script.parent)
    if proc.returncode != 0:
        raise RuntimeError(f"evaluate.py failed:\n{proc.stderr}")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "score.txt").write_text(proc.stdout, encoding="utf-8")
    return proc.stdout
