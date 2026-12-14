# Idiomatic vs literal use (coltekin/turkish-idioms, Stanza parses)

- Pairs with both sentences: 198
- Pairs where the idiom's lemmas are found in both parses (used): 145
- Of those, two-word type seen in PARSEME train: 22

Only idiomatic / only literal: pairs flagged in just one of the two sentences. p: exact
two-sided sign test on those pairs (no separation: both directions equally likely).

| System | Subset | Pairs | Idiomatic detected | Literal flagged | Only idiomatic | Only literal | Sign test p | Precision | F1 |
|---|---|---|---|---|---|---|---|---|---|
| S0 | all | 145 | 20 (13.8%) | 20 (13.8%) | 1 | 1 | 1 | 50.0 | 21.6 |
| S0 | seen in train | 22 | 19 (86.4%) | 19 (86.4%) | 1 | 1 | 1 | 50.0 | 63.3 |
| S0 | not seen | 123 | 1 (0.8%) | 1 (0.8%) | 0 | 0 | 1 | 50.0 | 1.6 |
| S1-LR | all | 145 | 27 (18.6%) | 27 (18.6%) | 2 | 2 | 1 | 50.0 | 27.1 |
| S1-LR | seen in train | 22 | 13 (59.1%) | 13 (59.1%) | 2 | 2 | 1 | 50.0 | 54.2 |
| S1-LR | not seen | 123 | 14 (11.4%) | 14 (11.4%) | 0 | 0 | 1 | 50.0 | 18.5 |
| S1-HGB | all | 145 | 20 (13.8%) | 20 (13.8%) | 3 | 3 | 1 | 50.0 | 21.6 |
| S1-HGB | seen in train | 22 | 14 (63.6%) | 14 (63.6%) | 2 | 2 | 1 | 50.0 | 56.0 |
| S1-HGB | not seen | 123 | 6 (4.9%) | 6 (4.9%) | 1 | 1 | 1 | 50.0 | 8.9 |
| S2 | all | 145 | 33 (22.8%) | 12 (8.3%) | 22 | 1 | 5.7e-06 | 73.3 | 34.7 |
| S2 | seen in train | 22 | 12 (54.5%) | 6 (27.3%) | 6 | 0 | 0.031 | 66.7 | 60.0 |
| S2 | not seen | 123 | 21 (17.1%) | 6 (4.9%) | 16 | 1 | 0.00027 | 77.8 | 28.0 |
| S1+S2 | all | 145 | 35 (24.1%) | 13 (9.0%) | 22 | 0 | 4.8e-07 | 72.9 | 36.3 |
| S1+S2 | seen in train | 22 | 16 (72.7%) | 8 (36.4%) | 8 | 0 | 0.0078 | 66.7 | 69.6 |
| S1+S2 | not seen | 123 | 19 (15.4%) | 5 (4.1%) | 14 | 0 | 0.00012 | 79.2 | 25.9 |
