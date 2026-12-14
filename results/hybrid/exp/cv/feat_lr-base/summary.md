# S1+S2 feat_lr-base: 5-fold cross-validation on train (official evaluator)

| Group | Gold | Predicted | P | R | F1 |
|---|---|---|---|---|---|
| all | 5824 | 6220 | 71.72 | 76.60 | 74.08 |
| seen | 4457 | 5561 | 73.22 | 91.36 | 81.29 |
| unseen | 1367 | 659 | 59.03 | 28.46 | 38.40 |
| discontinuous | 224 | 73 | 67.12 | 21.88 | 33.00 |
| VID | 3140 | 3232 | 68.25 | 70.25 | 69.24 |
| LVC.full | 2679 | 2986 | 69.86 | 77.86 | 73.65 |

Unseen F1 per fold: 35.89, 46.27, 35.32, 31.55, 42.06
