# Dev results: S0 vs S1 (official PARSEME evaluate.py)

Thresholds for S1 were chosen on dev, so S1 dev scores are slightly optimistic.

| System | MWE F1 | Token F1 | Seen F1 | Unseen F1 | Unseen R | Continuous F1 | Discontinuous F1 | VID F1 | LVC.full F1 |
|---|---|---|---|---|---|---|---|---|---|
| S0 | 62.54 | 65.57 | 68.71 | 1.94 | 1.03 | 70.75 | 16.57 | 62.57 | 61.10 |
| S1-LR | 72.30 | 72.47 | 79.86 | 19.67 | 12.37 | 73.94 | 14.81 | 68.56 | 72.80 |
| S1-HGB | 74.29 | 74.43 | 81.59 | 24.59 | 15.46 | 75.68 | 38.89 | 68.81 | 75.44 |
