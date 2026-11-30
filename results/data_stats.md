# PARSEME 1.3 TR — data statistics

| Split | Sentences | Tokens | VMWE | VID | LVC.full | Matches report |
|---|---|---|---|---|---|---|
| train | 16730 | 248697 | 5824 | 3140 | 2679 | yes |
| dev | 1396 | 20679 | 466 | 250 | 216 | yes |
| test | 4180 | 62793 | 1439 | 751 | 688 | yes |

Test counts come from the release's test-stats.md (test.cupt is not read here).

## train

- Tokens: 248697 = 244522 syntactic words + 4175 multiword-token range lines (release counting)
- Discontinuous VMWEs: 224 / 5824 (3.8%)
- All components within tree distance 2 of the verbal anchor: 5747 / 5824 (98.7%)
- Components per VMWE: 1: 5, 2: 5442, 3: 343, 4: 31, 5: 3
- Most frequent non-anchor component UPOS/relation to the anchor:
  - `NOUN/not-direct`: 2282
  - `NOUN/obj`: 1357
  - `NOUN/obl`: 733
  - `ADJ/amod`: 404
  - `ADJ/not-direct`: 384
  - `VERB/not-direct`: 180
  - `NOUN/child-of-other`: 159
  - `NOUN/nmod:poss`: 130
  - `ADV/advmod`: 94
  - `ADJ/child-of-other`: 79
  - `NOUN/nsubj`: 66
  - `NOUN/nmod`: 48
  - `ADJ/obj`: 43
  - `ADV/not-direct`: 39
  - `ADP/not-direct`: 34

## dev

- Tokens: 20679 = 20300 syntactic words + 379 multiword-token range lines (release counting)
- Discontinuous VMWEs: 25 / 466 (5.4%)
- All components within tree distance 2 of the verbal anchor: 460 / 466 (98.7%)
- Components per VMWE: 2: 430, 3: 34, 4: 2
- Most frequent non-anchor component UPOS/relation to the anchor:
  - `NOUN/not-direct`: 196
  - `NOUN/obj`: 107
  - `NOUN/obl`: 70
  - `ADJ/amod`: 36
  - `ADJ/not-direct`: 29
  - `NOUN/child-of-other`: 9
  - `VERB/not-direct`: 9
  - `NOUN/nmod:poss`: 8
  - `ADV/advmod`: 8
  - `ADJ/child-of-other`: 6
  - `ADP/not-direct`: 4
  - `AUX/cop`: 4
  - `NOUN/nsubj`: 3
  - `NUM/det`: 2
  - `NUM/child-of-other`: 2
