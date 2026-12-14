# S1+S2 full30_lr-base: 5-fold cross-validation on train (official evaluator)

| Group | Gold | Predicted | P | R | F1 |
|---|---|---|---|---|---|
| all | 5824 | 6449 | 70.85 | 78.45 | 74.46 |
| seen | 4457 | 5545 | 73.62 | 91.59 | 81.62 |
| unseen | 1367 | 904 | 53.87 | 35.63 | 42.89 |
| discontinuous | 224 | 69 | 72.46 | 22.32 | 34.13 |
| VID | 3140 | 3403 | 66.29 | 71.85 | 68.96 |
| LVC.full | 2679 | 3044 | 69.58 | 79.06 | 74.02 |

Unseen F1 per fold: 43.48, 50.57, 40.09, 35.32, 44.31
