# S0: 5-fold cross-validation on train (official evaluator)

| Group | Gold | Predicted | P | R | F1 |
|---|---|---|---|---|---|
| all | 5824 | 7841 | 54.10 | 72.84 | 62.09 |
| seen | 4457 | 7777 | 54.29 | 94.73 | 69.02 |
| unseen | 1367 | 64 | 31.25 | 1.46 | 2.80 |
| discontinuous | 224 | 1446 | 7.81 | 50.45 | 13.53 |
| VID | 3140 | 3866 | 55.92 | 68.85 | 61.72 |
| LVC.full | 2679 | 3959 | 50.16 | 74.13 | 59.84 |

Unseen F1 per fold: 2.00, 2.16, 2.21, 2.97, 4.47
