# S1 experiments on dev

Official evaluator scores with thresholds tuned on all of dev; 'CV MWE F1' tunes them
on 4/5 of dev and scores the rest (mean ± sd over 50 repeats).

| Lexicon | Model | Threshold | Chosen | MWE F1 | Unseen F1 | Unseen R | Seen F1 | Discontinuous F1 | VID F1 | LVC.full F1 | CV MWE F1 | Dev candidates |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | LR | single | 0.825 | 72.31 | 15.79 | 9.28 | 79.95 | 14.29 | 68.03 | 73.35 | 71.70 ± 0.21 | 5120 |
| train | LR | seen/unseen | 0.825 / 0.850 | 72.48 | 14.68 | 8.25 | 79.95 | 14.29 | 67.90 | 73.82 | 71.76 ± 0.39 | 5120 |
| train | HGB | single | 0.900 | 73.71 | 16.22 | 9.28 | 81.90 | 20.69 | 68.09 | 75.65 | 72.84 ± 0.40 | 5120 |
| train | HGB | seen/unseen | 0.900 / 0.800 | 74.28 | 26.02 | 16.49 | 81.90 | 20.69 | 68.08 | 75.06 | 73.64 ± 0.34 | 5120 |
| train+dict | LR | single | 0.825 | 72.30 | 19.67 | 12.37 | 79.86 | 14.81 | 68.56 | 72.80 | 71.70 ± 0.22 | 5170 |
| train+dict | LR | seen/unseen | 0.825 / 0.850 | 72.33 | 17.24 | 10.31 | 79.86 | 14.81 | 68.57 | 73.26 | 71.36 ± 0.40 | 5170 |
| train+dict | HGB | single | 0.825 | 74.29 | 24.59 | 15.46 | 81.59 | 38.89 | 68.81 | 75.44 | 73.92 ± 0.31 | 5170 |
| train+dict | HGB | seen/unseen | 0.825 / 0.800 | 74.45 | 28.12 | 18.56 | 81.59 | 38.89 | 68.66 | 75.11 | 73.78 ± 0.36 | 5170 |
