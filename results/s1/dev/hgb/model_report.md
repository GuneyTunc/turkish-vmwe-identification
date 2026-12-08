# S1 (hgb) on dev

- Threshold chosen on dev (MWE F1): 0.900
- Candidates: 5120, positives: 428

## Permutation importance (dev, average precision drop)

| Feature | Mean | Std |
|---|---|---|
| idiomaticity | 0.1771 | 0.0161 |
| gap | 0.1651 | 0.0193 |
| anchor_log_prior | 0.0272 | 0.0087 |
| anchor_idiom | 0.0250 | 0.0050 |
| rel | 0.0154 | 0.0073 |
| bg_fix_entropy | 0.0085 | 0.0045 |
| bg_npmi | 0.0082 | 0.0030 |
| comp_upos | 0.0078 | 0.0036 |
| bg_sig_share | 0.0070 | 0.0052 |
| anchor_light | 0.0067 | 0.0046 |
| bg_log_llr | 0.0056 | 0.0018 |
| comp_case | 0.0017 | 0.0029 |
| bg_t | 0.0009 | 0.0018 |
| src_lex | 0.0006 | 0.0001 |
| bg_fix_top | 0.0005 | 0.0029 |
| comp_plural | 0.0005 | 0.0007 |
| verbal_noun | 0.0001 | 0.0002 |
| verb_neg | 0.0001 | 0.0002 |
| log_n_gold | 0.0001 | 0.0031 |
| discontinuous | 0.0000 | 0.0000 |
| seen | 0.0000 | 0.0000 |
| anchor_aux | 0.0000 | 0.0000 |
| n_tokens | 0.0000 | 0.0000 |
| bg_sig_is_top | -0.0000 | 0.0000 |
| seen_lvc_share | -0.0001 | 0.0002 |
| verb_passive | -0.0003 | 0.0002 |
| has_subject | -0.0004 | 0.0016 |
| comp_lvc_share | -0.0004 | 0.0009 |
| src_dep | -0.0008 | 0.0012 |
| has_modifier | -0.0008 | 0.0007 |
| bg_log_count | -0.0010 | 0.0011 |
| comp_idiom | -0.0012 | 0.0063 |
| comp_log_prior | -0.0026 | 0.0018 |
| canon_match | -0.0026 | 0.0042 |
