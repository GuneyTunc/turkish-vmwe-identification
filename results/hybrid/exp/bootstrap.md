# Paired bootstrap of the decision-stage experiments (yardstick predictions)

Sentences: 16,730; 10,000 resamples; 95% percentile interval.
unlabelled = official global MWE F1 (category ignored); labelled = tokens and category must match.

| F1 | A | B | F1(A) - F1(B) | 95% interval |
|---|---|---|---|---|
| unlabelled | full30_hgb-base | full_hgb-base | +0.23 | [-0.15, +0.61] |
| unlabelled | full10_hgb-base | full_hgb-base | -0.01 | [-0.39, +0.38] |
| unlabelled | full_hgb-a1 | full_hgb-base | -0.13 | [-0.46, +0.19] |
| labelled | full_hgb-a2 | full_hgb-base | +1.13 | [+0.85, +1.42] |
| labelled | full_lr-a2 | full_lr-base | +1.32 | [+1.02, +1.63] |
