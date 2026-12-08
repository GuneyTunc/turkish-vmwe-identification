# S1 (hgb) on dev

- Threshold chosen on dev (MWE F1): 0.825
- Candidates: 5170, positives: 430

## Permutation importance (dev, average precision drop)

| Feature | Mean | Std |
|---|---|---|
| gap | 0.1723 | 0.0100 |
| idiomaticity | 0.1184 | 0.0106 |
| anchor_log_prior | 0.0308 | 0.0113 |
| rel | 0.0195 | 0.0059 |
| anchor_idiom | 0.0155 | 0.0092 |
| src_lex | 0.0140 | 0.0019 |
| anchor_light | 0.0109 | 0.0064 |
| bg_sig_share | 0.0099 | 0.0059 |
| bg_npmi | 0.0080 | 0.0056 |
| comp_case | 0.0060 | 0.0042 |
| bg_log_llr | 0.0038 | 0.0018 |
| bg_t | 0.0038 | 0.0032 |
| bg_fix_entropy | 0.0036 | 0.0026 |
| comp_log_prior | 0.0035 | 0.0029 |
| comp_idiom | 0.0034 | 0.0055 |
| comp_lvc_share | 0.0032 | 0.0018 |
| comp_upos | 0.0024 | 0.0027 |
| bg_log_count | 0.0020 | 0.0026 |
| has_subject | 0.0018 | 0.0006 |
| bg_fix_top | 0.0011 | 0.0006 |
| n_tokens | 0.0010 | 0.0003 |
| comp_plural | 0.0003 | 0.0007 |
| canon_match | 0.0002 | 0.0034 |
| seen_lvc_share | 0.0001 | 0.0002 |
| in_dict | 0.0001 | 0.0001 |
| bg_sig_is_top | 0.0001 | 0.0001 |
| anchor_aux | 0.0000 | 0.0000 |
| discontinuous | 0.0000 | 0.0000 |
| verbal_noun | -0.0000 | 0.0001 |
| seen | -0.0000 | 0.0000 |
| verb_passive | -0.0001 | 0.0002 |
| src_dep | -0.0002 | 0.0014 |
| verb_neg | -0.0002 | 0.0001 |
| has_modifier | -0.0014 | 0.0017 |
| log_n_gold | -0.0087 | 0.0018 |
