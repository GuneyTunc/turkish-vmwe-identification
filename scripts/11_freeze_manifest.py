"""Step 11: record or verify the frozen system (artifacts that are not in git).

Without arguments, writes results/frozen/manifest.json (SHA-256 of models, dictionary, background
counts, train/dev data, config and evaluator) and backs the models up to models/frozen/.
With --verify, recomputes the hashes and fails on any difference. The test file is not touched.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import shutil
from importlib.metadata import version
from pathlib import Path

from vmwe import load_config

PACKAGES = ("numpy", "pandas", "scikit-learn", "joblib", "pyarrow", "stanza", "torch")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def artifacts(cfg: dict) -> dict[str, Path]:
    paths = cfg["paths"]
    models, data = Path(paths["models_dir"]), Path(paths["parseme_dir"])
    return {
        "model_lr": models / "s1_lr.joblib",
        "model_hgb": models / "s1_hgb.joblib",
        "dictionary_titles": Path(paths["lexicon_dir"]) / "viki_deyimler.txt",
        "dictionary_entries": Path(paths["lexicon_dir"]) / "viki_deyimler.jsonl",
        "background_db": Path(paths["background_db"]),
        "train": data / "train.cupt",
        "dev": data / "dev.cupt",
        "config": Path(paths["results_dir"]).parent / "configs" / "default.yaml",
        "evaluator": Path(paths["parseme_tools"]) / "evaluate.py",
    }


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    cfg = load_config()
    out = Path(cfg["paths"]["results_dir"]) / "frozen" / "manifest.json"
    current = {name: sha256(p) for name, p in artifacts(cfg).items()}

    if args.verify:
        recorded = json.loads(out.read_text(encoding="utf-8"))["sha256"]
        changed = [k for k in recorded if recorded[k] != current.get(k)]
        if changed:
            raise SystemExit(f"Frozen artifacts changed: {', '.join(changed)}")
        print(f"All {len(recorded)} frozen artifacts match.")
        return

    if out.exists():
        raise SystemExit(f"{out} already exists; the system is frozen. Use --verify.")
    out.parent.mkdir(parents=True, exist_ok=True)
    manifest = {"python": platform.python_version(),
                "packages": {p: version(p) for p in PACKAGES}, "sha256": current}
    out.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    backup = Path(cfg["paths"]["models_dir"]) / "frozen"
    backup.mkdir(exist_ok=True)
    for name in ("model_lr", "model_hgb"):
        shutil.copy2(artifacts(cfg)[name], backup / artifacts(cfg)[name].name)
    print(out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
