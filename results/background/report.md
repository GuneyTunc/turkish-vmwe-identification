# Background statistics (Turkish Wikipedia, Stanza)

- Words parsed: 20,012,201 (1,306,904 sentences, 35,575 articles)
- Sentences skipped because they occur in PARSEME train/dev: 168
- Pair events: 3,823,870; distinct (verb, dependent) pairs: 958,057
- Database size: 211.4 MB

## Most frequent relations

- `down:obl`: 1,262,517
- `down:nsubj`: 761,283
- `down:obj`: 549,667
- `up:acl`: 480,579
- `up:compound`: 228,580
- `up:compound:lvc`: 188,012
- `down:advmod`: 145,545
- `down:amod`: 142,862
- `down:nmod:poss`: 47,648
- `down:iobj`: 13,888
- `down:compound`: 1,745
- `down:advmod:emph`: 1,079
- `down:compound:redup`: 189
- `down:nsubj:outer`: 175
- `up:compound:redup`: 95

## Probe pairs

| Verb | Dependent | Note | Count | NPMI | LLR | t | Fixedness (1-H) | Top-signature share |
|---|---|---|---|---|---|---|---|---|
| düş | göz | VID 'gözden düşmek' | 73 | 0.159 | 134.0 | 7.03 | 0.545 | 0.740 |
| al | tavır | VID 'tavır almak' | 67 | 0.152 | 121.8 | 6.64 | 0.724 | 0.925 |
| at | adım | VID 'adım atmak' | 667 | 0.539 | 5371.9 | 25.58 | 0.453 | 0.487 |
| et | kabul | LVC 'kabul etmek' | 13485 | 0.561 | 78728.3 | 111.24 | 0.999 | 1.000 |
| ver | karar | LVC 'karar vermek' | 3642 | 0.426 | 16534.9 | 57.23 | 0.793 | 0.864 |
| düş | el | literal-ish 'elden düşmek' | 51 | -0.021 | 3.1 | -1.91 | 0.509 | 0.745 |
| al | kitap | literal 'kitap almak' | 111 | -0.075 | 93.5 | -12.63 | 0.144 | 0.162 |
| oku | kitap | literal 'kitap okumak' | 251 | 0.268 | 843.1 | 14.64 | 0.213 | 0.287 |
