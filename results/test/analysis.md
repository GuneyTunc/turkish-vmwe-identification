# Post-hoc analysis of the saved test predictions

## Sentence bootstrap of MWE F1 (10,000 resamples, 95% percentile interval)

| System | F1 | 95% interval |
|---|---|---|
| S0 | 60.92 | 58.88 – 62.91 |
| S1-LR | 71.08 | 69.15 – 72.96 |
| S1-HGB | 72.78 | 70.87 – 74.62 |

| Difference (paired) | Mean | 95% interval | Share of resamples <= 0 |
|---|---|---|---|
| S1-LR − S0 | 10.15 | 8.56 – 11.77 | 0.0000 |
| S1-HGB − S0 | 11.85 | 10.17 – 13.54 | 0.0000 |
| S1-HGB − S1-LR | 1.70 | 0.68 – 2.70 | 0.0008 |

## Unseen defined against train+dev

| System | Unseen gold | Unseen P | Unseen R | Unseen F1 | Seen F1 |
|---|---|---|---|---|---|
| S0 | 289 | 29.41 | 1.73 | 3.27 | 66.48 |
| S1-LR | 289 | 56.76 | 14.53 | 23.14 | 77.60 |
| S1-HGB | 289 | 61.64 | 15.57 | 24.86 | 79.46 |
