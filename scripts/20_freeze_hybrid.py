"""Step 20: freeze the S1+S2 hybrid (full variant, HGB, single threshold, S2 category for unseen).

Without arguments: writes the frozen bundle models/frozen/s1h_frozen.joblib and
results/frozen/hybrid_manifest.json (SHA-256 of the bundle, the S2 probability files it was
trained on, dictionary, background counts, train/dev, config, evaluator). Refuses to overwrite.
--add-s2-model: once the dev-stage BERTurk model is in models/s2_berturk/ (downloaded from Drive),
checks that it reproduces results/s2_probs/full.parquet on dev and records its file hashes.
--verify: recomputes every recorded hash. The test file is not touched.
"""

from __future__ import annotations

import argparse
import json
import platform
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import joblib

from vmwe import load_config

FROZEN = {"variant": "full", "kind": "hgb", "s2_category": True}
PACKAGES = ("numpy", "pandas", "scikit-learn", "joblib", "pyarrow", "torch", "transformers")


def sha256(path: Path) -> str:
    import hashlib

    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def artifacts(cfg: dict) -> dict[str, Path]:
    paths = cfg["paths"]
    models, data = Path(paths["models_dir"]), Path(paths["parseme_dir"])
    probs = Path(paths["results_dir"]) / "s2_probs"
    out = {
        "bundle": models / "frozen" / "s1h_frozen.joblib",
        "dictionary_entries": Path(paths["lexicon_dir"]) / "viki_deyimler.jsonl",
        "background_db": Path(paths["background_db"]),
        "train": data / "train.cupt",
        "dev": data / "dev.cupt",
        "config": Path(paths["results_dir"]).parent / "configs" / "default.yaml",
        "evaluator": Path(paths["parseme_tools"]) / "evaluate.py",
    }
    out |= {f"s2_probs_{p.stem}": p for p in sorted(probs.glob("*.parquet"))}
    return out


def s2_model_files(cfg: dict) -> dict[str, Path]:
    model_dir = Path(cfg["paths"]["models_dir"]) / "s2_berturk"
    return {f"s2_model_{p.name}": p for p in sorted(model_dir.glob("*")) if p.is_file()}


def package_versions() -> dict[str, str]:
    out = {}
    for p in PACKAGES:
        try:
            out[p] = version(p)
        except PackageNotFoundError:
            out[p] = "not installed"
    return out


def add_s2_model(cfg: dict, out: Path) -> None:
    import numpy as np
    import torch
    from transformers import AutoModelForTokenClassification, AutoTokenizer

    from vmwe.cupt import load_split
    from vmwe.systems.s1_s2 import load_probs
    from vmwe.systems.s2_berturk import token_probs

    files = s2_model_files(cfg)
    if not files:
        raise SystemExit("models/s2_berturk/ is empty; download output/models/s2_berturk from Drive first.")
    model_dir = Path(cfg["paths"]["models_dir"]) / "s2_berturk"
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = AutoModelForTokenClassification.from_pretrained(model_dir).to(device)
    tokenizer = AutoTokenizer.from_pretrained(model_dir)
    dev = load_split(cfg, "dev")
    got = token_probs(model, tokenizer, dev, device)
    ref = load_probs(Path(cfg["paths"]["results_dir"]) / "s2_probs" / "full.parquet", "dev")
    diff = max(float(np.abs(got[i] - ref[i]).max()) for i in range(len(dev)))
    agree = np.mean([np.array_equal(got[i].argmax(-1), ref[i].argmax(-1)) for i in range(len(dev))])
    print(f"dev: max probability difference {diff:.2e}, sentences with identical tags {agree:.2%}")
    if diff > 1e-2 or agree < 0.995:
        raise SystemExit("This model does not reproduce the probabilities the hybrid was built on.")
    manifest = json.loads(out.read_text(encoding="utf-8"))
    manifest["sha256"] |= {k: sha256(p) for k, p in files.items()}
    manifest["s2_model_check"] = {"max_prob_diff": diff, "identical_tag_share": float(agree)}
    manifest["packages"] = package_versions()
    out.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"recorded {len(files)} S2 model files")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--add-s2-model", action="store_true")
    args = ap.parse_args()
    cfg = load_config()
    out = Path(cfg["paths"]["results_dir"]) / "frozen" / "hybrid_manifest.json"

    if args.verify:
        recorded = json.loads(out.read_text(encoding="utf-8"))["sha256"]
        paths = artifacts(cfg) | s2_model_files(cfg)
        changed = [k for k, h in recorded.items() if k not in paths or sha256(paths[k]) != h]
        if changed:
            raise SystemExit(f"Frozen hybrid artifacts changed or missing: {', '.join(changed)}")
        has_model = any(k.startswith("s2_model_") for k in recorded)
        print(f"All {len(recorded)} frozen hybrid artifacts match"
              + ("." if has_model else " (S2 model not recorded yet: run --add-s2-model)."))
        return
    if args.add_s2_model:
        add_s2_model(cfg, out)
        return

    if out.exists():
        raise SystemExit(f"{out} already exists; the hybrid is frozen. Use --verify.")
    source = Path(cfg["paths"]["models_dir"]) / f"s1h_{FROZEN['variant']}_{FROZEN['kind']}.joblib"
    bundle = joblib.load(source) | FROZEN
    target = artifacts(cfg)["bundle"]
    target.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(bundle, target)
    manifest = {"python": platform.python_version(), "packages": package_versions(),
                "system": FROZEN | {"threshold": bundle["threshold"], "source": source.name},
                "sha256": {name: sha256(p) for name, p in artifacts(cfg).items()}}
    out.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in manifest.items() if k != "sha256"}, indent=2))
    print(f"{len(manifest['sha256'])} artifacts recorded in {out}")


if __name__ == "__main__":
    main()
