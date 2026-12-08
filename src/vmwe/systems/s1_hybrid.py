"""S1: hybrid system — dependency/lexicon candidates, explainable features, a binary classifier.

The classifier decides whether a candidate occurrence is a VMWE; `categorize` then assigns
VID or LVC.full, and overlapping accepted candidates are resolved greedily by probability.
"""

from __future__ import annotations

from collections import defaultdict

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from ..categorize import categorize
from ..cupt import MWE, Sentence
from ..features import CATEGORICAL, NUMERIC, build_rows
from ..predict import resolve


def make_model(kind: str, seed: int, numeric: list[str] = NUMERIC) -> Pipeline:
    onehot = OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=20,
                           sparse_output=False)
    pre = ColumnTransformer([("num", StandardScaler(), numeric), ("cat", onehot, CATEGORICAL)])
    if kind == "lr":
        clf = LogisticRegression(class_weight="balanced", max_iter=5000, C=1.0)
    elif kind == "hgb":
        clf = HistGradientBoostingClassifier(class_weight="balanced", max_iter=300,
                                             learning_rate=0.05, random_state=seed)
    else:
        raise ValueError(kind)
    return Pipeline([("pre", pre), ("clf", clf)])


def predict_mwes(df: pd.DataFrame, proba: np.ndarray, threshold: float, n_sentences: int,
                 light_verbs: set[str]) -> list[list[MWE]]:
    """Accepted candidates (proba >= threshold) -> non-overlapping MWEs per sentence."""
    per_sent: dict[int, list] = defaultdict(list)
    for row, p in zip(df.to_dict("records"), proba):
        if p >= threshold:
            ids = tuple(int(i) for i in row["token_ids"].split())
            per_sent[row["sent_idx"]].append((ids, categorize(row, light_verbs), float(p)))
    return [resolve(per_sent.get(i, [])) for i in range(n_sentences)]


def mwe_f1(sentences: list[Sentence], preds: list[list[MWE]]) -> tuple[float, float, float]:
    """Category-agnostic exact-match MWE P/R/F1 (the official 'MWE-based' global score)."""
    tp = n_pred = n_gold = 0
    for sent, pred in zip(sentences, preds):
        gold = {m.token_ids for m in sent.gold_mwes()}
        got = {m.token_ids for m in pred}
        tp += len(gold & got)
        n_pred += len(got)
        n_gold += len(gold)
    p = tp / n_pred if n_pred else 0.0
    r = tp / n_gold if n_gold else 0.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def choose_threshold(df, proba, sentences, light_verbs) -> tuple[float, list[tuple]]:
    """Sweep thresholds and keep the one with the best MWE F1 on `sentences` (dev only)."""
    curve = []
    for t in np.round(np.arange(0.05, 0.96, 0.025), 3):
        preds = predict_mwes(df, proba, t, len(sentences), light_verbs)
        curve.append((float(t), *mwe_f1(sentences, preds)))
    best = max(curve, key=lambda x: x[3])
    return best[0], curve


def predict_sentences(sentences: list[Sentence], cfg: dict, lexicon, bg, bundle: dict) -> list[list[MWE]]:
    """End-to-end S1 prediction with a trained bundle {"model", "threshold"} (used for test)."""
    from ..candidates import generate

    df = pd.DataFrame(build_rows(sentences, generate(sentences, cfg, lexicon), lexicon, bg, cfg))
    if df.empty:
        return [[] for _ in sentences]
    proba = bundle["model"].predict_proba(df[NUMERIC + CATEGORICAL])[:, 1]
    return predict_mwes(df, proba, bundle["threshold"], len(sentences), set(cfg["light_verbs"]))
