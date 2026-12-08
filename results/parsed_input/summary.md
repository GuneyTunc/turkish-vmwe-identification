# Frozen systems on dev with Stanza morphology and syntax

Agreement with the corpus columns: lemma 90.3%, UPOS 88.5%, head 62.8%

| System | Input | MWE F1 | Token F1 | Seen F1 | Unseen F1 | Discontinuous F1 | VID F1 | LVC.full F1 |
|---|---|---|---|---|---|---|---|---|
| S0 | corpus | 62.54 | 65.57 | 68.71 | 1.94 | 16.57 | 62.57 | 61.10 |
| S0 | Stanza | 59.54 | 62.93 | 67.47 | 5.48 | 15.87 | 60.04 | 57.34 |
| S1-LR | corpus | 72.30 | 72.47 | 79.86 | 19.67 | 14.81 | 68.56 | 72.80 |
| S1-LR | Stanza | 70.81 | 71.62 | 78.81 | 28.03 | 7.41 | 64.84 | 72.58 |
| S1-HGB | corpus | 74.29 | 74.43 | 81.59 | 24.59 | 38.89 | 68.81 | 75.44 |
| S1-HGB | Stanza | 71.47 | 72.19 | 79.52 | 28.39 | 37.84 | 65.50 | 72.88 |
