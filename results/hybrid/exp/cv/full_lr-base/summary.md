# S1+S2 full_lr-base: 5-fold cross-validation on train (official evaluator)

| Group | Gold | Predicted | P | R | F1 |
|---|---|---|---|---|---|
| all | 5824 | 6445 | 70.92 | 78.49 | 74.51 |
| seen | 4457 | 5549 | 73.65 | 91.70 | 81.69 |
| unseen | 1367 | 896 | 54.02 | 35.41 | 42.78 |
| discontinuous | 224 | 71 | 71.83 | 22.77 | 34.58 |
| VID | 3140 | 3400 | 66.38 | 71.88 | 69.02 |
| LVC.full | 2679 | 3043 | 69.67 | 79.13 | 74.10 |

Unseen F1 per fold: 43.61, 50.80, 40.28, 34.43, 44.18
