# S1+S2 full_lr-a1: 5-fold cross-validation on train (official evaluator)

| Group | Gold | Predicted | P | R | F1 |
|---|---|---|---|---|---|
| all | 5824 | 6536 | 70.33 | 78.93 | 74.39 |
| seen | 4457 | 5636 | 72.98 | 92.28 | 81.50 |
| unseen | 1367 | 900 | 53.78 | 35.41 | 42.70 |
| discontinuous | 224 | 75 | 72.00 | 24.11 | 36.12 |
| VID | 3140 | 3445 | 65.95 | 72.36 | 69.01 |
| LVC.full | 2679 | 3089 | 68.95 | 79.51 | 73.86 |

Unseen F1 per fold: 43.61, 50.68, 40.28, 34.35, 44.00
