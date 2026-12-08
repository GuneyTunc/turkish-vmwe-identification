# Idiomatic vs literal use (coltekin/turkish-idioms, Stanza parses)

- Pairs with both sentences: 198
- Pairs where the idiom's lemmas are found in both parses (used): 145
- Of those, two-word type seen in PARSEME train: 22

| System | Subset | Pairs | Idiomatic detected | Literal flagged | Only idiomatic flagged | Precision | F1 |
|---|---|---|---|---|---|---|---|
| S0 | all | 145 | 20 (13.8%) | 20 (13.8%) | 1 | 50.0 | 21.6 |
| S0 | seen in train | 22 | 19 (86.4%) | 19 (86.4%) | 1 | 50.0 | 63.3 |
| S0 | not seen | 123 | 1 (0.8%) | 1 (0.8%) | 0 | 50.0 | 1.6 |
| S1-LR | all | 145 | 27 (18.6%) | 27 (18.6%) | 2 | 50.0 | 27.1 |
| S1-LR | seen in train | 22 | 13 (59.1%) | 13 (59.1%) | 2 | 50.0 | 54.2 |
| S1-LR | not seen | 123 | 14 (11.4%) | 14 (11.4%) | 0 | 50.0 | 18.5 |
| S1-HGB | all | 145 | 20 (13.8%) | 20 (13.8%) | 3 | 50.0 | 21.6 |
| S1-HGB | seen in train | 22 | 14 (63.6%) | 14 (63.6%) | 2 | 50.0 | 56.0 |
| S1-HGB | not seen | 123 | 6 (4.9%) | 6 (4.9%) | 1 | 50.0 | 8.9 |
