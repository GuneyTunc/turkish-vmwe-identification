# Paired bootstrap on the 5-fold predictions (overall MWE F1, 10,000 sentence resamples)

Sentences: 16,730. 95% percentile intervals.

| A | B | F1(A) - F1(B) | 95% interval |
|---|---|---|---|
| feat-lr | S1-HGB | +1.59 | [+1.02, +2.18] |
| feat-hgb | S1-HGB | +1.76 | [+1.18, +2.36] |
| full-lr | S1-HGB | +2.03 | [+1.39, +2.68] |
| full-hgb | S1-HGB | +2.05 | [+1.42, +2.70] |
| full30-lr | S1-HGB | +1.97 | [+1.32, +2.62] |
| full30-hgb | S1-HGB | +2.29 | [+1.64, +2.95] |
| full10-lr | S1-HGB | +2.01 | [+1.36, +2.66] |
| full10-hgb | S1-HGB | +2.04 | [+1.39, +2.70] |
| feat-lr | S2 | +2.48 | [+1.78, +3.21] |
| feat-hgb | S2 | +2.65 | [+1.97, +3.35] |
| full-lr | S2 | +2.92 | [+2.29, +3.57] |
| full-hgb | S2 | +2.94 | [+2.31, +3.60] |
| full30-lr | S2 | +2.86 | [+2.23, +3.51] |
| full30-hgb | S2 | +3.18 | [+2.56, +3.81] |
| full10-lr | S2 | +2.90 | [+2.26, +3.55] |
| full10-hgb | S2 | +2.93 | [+2.30, +3.57] |
| full-hgb | full-lr | +0.03 | [-0.50, +0.54] |
| full-hgb | feat-hgb | +0.29 | [-0.14, +0.73] |
| full-lr | feat-lr | +0.43 | [+0.10, +0.79] |
