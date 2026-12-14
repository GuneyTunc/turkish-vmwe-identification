# Test results (official PARSEME evaluate.py, one run per system)

S0, S1-LR and S1-HGB: configuration frozen at commit 598dcde (tag s1-frozen), run 2026-12-08.
S2 and S1+S2: frozen at tag hybrid-frozen (S1+S2 = full variant, HGB, threshold 0.825, S2 category
for unseen candidates), run 2026-12-14. These two were developed after the first test run had been
seen; their configuration was chosen on dev and the 5-fold train yardstick only, never on test.
Thresholds were chosen on dev.

| System | MWE F1 | Token F1 | Seen F1 | Unseen F1 | Unseen R | Continuous F1 | Discontinuous F1 | VID F1 | LVC.full F1 |
|---|---|---|---|---|---|---|---|---|---|
| S0 | 60.92 | 63.74 | 66.71 | 3.15 | 1.67 | 68.29 | 16.23 | 60.23 | 59.43 |
| S1-LR | 71.08 | 71.30 | 77.91 | 22.87 | 14.33 | 72.53 | 15.58 | 66.37 | 72.36 |
| S1-HGB | 72.78 | 72.83 | 79.75 | 24.60 | 15.33 | 74.28 | 26.09 | 68.33 | 73.97 |
| S2 | 74.03 | 74.22 | 79.57 | 52.22 | 53.00 | 75.38 | 42.28 | 70.41 | 75.14 |
| S1+S2 | 76.72 | 76.76 | 81.71 | 52.77 | 47.67 | 77.98 | 39.22 | 73.24 | 77.48 |
