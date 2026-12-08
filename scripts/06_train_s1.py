"""Step 6: train S1 (logistic regression, plus HistGradientBoosting for comparison) and score on dev.

Train on the 5-fold train feature table, pick the decision threshold on dev (MWE F1), write
dev predictions, score them with the official evaluator and report coefficients and permutation
importances. Outputs: models/s1_<kind>.joblib, results/s1/dev/<kind>/, results/s1/dev/summary.md.
"""

from __future__ import annotations

import re
from pathlib import Path

import joblib
import pandas as pd
from sklearn.inspection import permutation_importance

from vmwe import load_config
from vmwe.cupt import load_split, write_cupt
from vmwe.evaluate import run_official
from vmwe.features import CATEGORICAL, NUMERIC
from vmwe.systems.s1_hybrid import choose_threshold, make_model, mwe_f1, predict_mwes

KINDS = ("lr", "hgb")
SCORE_LINES = {
    "MWE F1": r"## Global evaluation\n\* MWE-based: .*F=([\d.]+)",
    "Token F1": r"\* Tok-based: .*F=([\d.]+)",
    "Seen F1": r"\* Seen-in-train: MWE-based: .*F=([\d.]+)",
    "Unseen F1": r"\* Unseen-in-train: MWE-based: .*F=([\d.]+)",
    "Unseen R": r"\* Unseen-in-train: MWE-based: .*R=\d+/\d+=([\d.]+)",
    "Continuous F1": r"\* Continuous: MWE-based: .*F=([\d.]+)",
    "Discontinuous F1": r"\* Discontinuous: MWE-based: .*F=([\d.]+)",
    "VID F1": r"\* VID: MWE-based: .*F=([\d.]+)",
    "LVC.full F1": r"\* LVC.full: MWE-based: .*F=([\d.]+)",
}


def parse_scores(report: str) -> dict[str, float]:
    out = {}
    for name, pat in SCORE_LINES.items():
        m = re.search(pat, report)
        out[name] = float(m.group(1)) * 100 if m else float("nan")
    return out


def main() -> None:
    cfg = load_config()
    seed = cfg["seed"]
    light = set(cfg["light_verbs"])
    processed = Path(cfg["paths"]["processed_dir"])
    results = Path(cfg["paths"]["results_dir"])
    data_dir = Path(cfg["paths"]["parseme_dir"])
    models_dir = Path(cfg["paths"]["models_dir"])
    models_dir.mkdir(parents=True, exist_ok=True)

    train_df = pd.read_parquet(processed / "features_train.parquet")
    dev_df = pd.read_parquet(processed / "features_dev.parquet")
    dev = load_split(cfg, "dev")
    X_train, y_train = train_df[NUMERIC + CATEGORICAL], train_df["label"]
    X_dev, y_dev = dev_df[NUMERIC + CATEGORICAL], dev_df["label"]

    scores = {"S0": parse_scores((results / "s0" / "dev" / "score.txt").read_text(encoding="utf-8"))}
    for kind in KINDS:
        out_dir = results / "s1" / "dev" / kind
        out_dir.mkdir(parents=True, exist_ok=True)
        model = make_model(kind, seed).fit(X_train, y_train)
        proba = model.predict_proba(X_dev)[:, 1]
        threshold, curve = choose_threshold(dev_df, proba, dev, light)
        preds = predict_mwes(dev_df, proba, threshold, len(dev), light)
        print(f"{kind}: threshold {threshold:.3f}, internal MWE P/R/F {mwe_f1(dev, preds)}")

        write_cupt(out_dir / "pred.cupt", dev, preds)
        report = run_official(cfg, data_dir / "dev.cupt", out_dir / "pred.cupt", out_dir,
                              data_dir / "train.cupt")
        scores[f"S1-{kind.upper()}"] = parse_scores(report)
        joblib.dump({"model": model, "threshold": threshold, "kind": kind}, models_dir / f"s1_{kind}.joblib")
        pd.DataFrame(curve, columns=["threshold", "P", "R", "F1"]).to_csv(
            out_dir / "threshold_curve.csv", index=False)

        lines = [f"# S1 ({kind}) on dev", "",
                 f"- Threshold chosen on dev (MWE F1): {threshold:.3f}",
                 f"- Candidates: {len(dev_df)}, positives: {int(y_dev.sum())}", ""]
        imp = permutation_importance(model, X_dev, y_dev, scoring="average_precision",
                                     n_repeats=5, random_state=seed)
        order = imp.importances_mean.argsort()[::-1]
        lines += ["## Permutation importance (dev, average precision drop)", "",
                  "| Feature | Mean | Std |", "|---|---|---|"]
        lines += [f"| {X_dev.columns[i]} | {imp.importances_mean[i]:.4f} | {imp.importances_std[i]:.4f} |"
                  for i in order]
        if kind == "lr":
            names = model.named_steps["pre"].get_feature_names_out()
            coefs = model.named_steps["clf"].coef_[0]
            coef_df = pd.DataFrame({"feature": names, "coef": coefs})
            coef_df = coef_df.reindex(coef_df.coef.abs().sort_values(ascending=False).index)
            lines += ["", "## Logistic regression coefficients (standardised inputs)", "",
                      "| Feature | Coefficient |", "|---|---|"]
            lines += [f"| {r.feature} | {r.coef:+.3f} |" for r in coef_df.itertuples()]
        (out_dir / "model_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    cols = list(SCORE_LINES)
    summary = ["# Dev results: S0 vs S1 (official PARSEME evaluate.py)", "",
               "Thresholds for S1 were chosen on dev, so S1 dev scores are slightly optimistic.", "",
               "| System | " + " | ".join(cols) + " |", "|---" * (len(cols) + 1) + "|"]
    summary += [f"| {name} | " + " | ".join(f"{s[c]:.2f}" for c in cols) + " |"
                for name, s in scores.items()]
    summary.append("")
    (results / "s1" / "dev" / "summary.md").write_text("\n".join(summary), encoding="utf-8")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
