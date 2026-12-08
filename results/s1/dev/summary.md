# Dev results: S0 vs S1 (official PARSEME evaluate.py)

Thresholds for S1 were chosen on dev, so S1 dev scores are slightly optimistic.

| System | MWE F1 | Token F1 | Seen F1 | Unseen F1 | Unseen R | Continuous F1 | Discontinuous F1 | VID F1 | LVC.full F1 |
|---|---|---|---|---|---|---|---|---|---|
| S0 | 62.54 | 65.57 | 68.71 | 1.94 | 1.03 | 70.75 | 16.57 | 62.57 | 61.10 |
| S1-LR | 72.31 | 72.36 | 79.95 | 15.79 | 9.28 | 74.06 | 14.29 | 68.03 | 73.35 |
| S1-HGB | 73.71 | 73.88 | 81.90 | 16.22 | 9.28 | 75.49 | 20.69 | 68.09 | 75.65 |
