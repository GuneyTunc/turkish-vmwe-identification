# S1 (lr) on dev

- Threshold chosen on dev (MWE F1): 0.825
- Candidates: 5170, positives: 430

## Permutation importance (dev, average precision drop)

| Feature | Mean | Std |
|---|---|---|
| bg_log_count | 0.0523 | 0.0030 |
| anchor_log_prior | 0.0511 | 0.0062 |
| bg_log_llr | 0.0447 | 0.0066 |
| discontinuous | 0.0419 | 0.0068 |
| src_lex | 0.0360 | 0.0068 |
| gap | 0.0355 | 0.0052 |
| rel | 0.0342 | 0.0040 |
| comp_upos | 0.0262 | 0.0077 |
| bg_t | 0.0238 | 0.0043 |
| idiomaticity | 0.0196 | 0.0076 |
| comp_log_prior | 0.0182 | 0.0073 |
| bg_npmi | 0.0173 | 0.0042 |
| bg_fix_top | 0.0167 | 0.0058 |
| comp_case | 0.0078 | 0.0039 |
| anchor_idiom | 0.0058 | 0.0065 |
| comp_idiom | 0.0044 | 0.0043 |
| src_dep | 0.0034 | 0.0014 |
| anchor_light | 0.0033 | 0.0047 |
| bg_sig_share | 0.0030 | 0.0028 |
| comp_plural | 0.0029 | 0.0014 |
| has_modifier | 0.0028 | 0.0004 |
| seen_lvc_share | 0.0026 | 0.0012 |
| has_subject | 0.0019 | 0.0023 |
| bg_fix_entropy | 0.0017 | 0.0034 |
| n_tokens | 0.0015 | 0.0019 |
| verb_neg | 0.0011 | 0.0015 |
| canon_match | 0.0007 | 0.0014 |
| verb_passive | 0.0006 | 0.0009 |
| seen | 0.0001 | 0.0024 |
| anchor_aux | 0.0001 | 0.0000 |
| bg_sig_is_top | -0.0001 | 0.0005 |
| in_dict | -0.0002 | 0.0002 |
| log_n_gold | -0.0004 | 0.0014 |
| comp_lvc_share | -0.0005 | 0.0007 |
| verbal_noun | -0.0011 | 0.0008 |

## Logistic regression coefficients (standardised inputs)

| Feature | Coefficient |
|---|---|
| cat__comp_upos_PROPN | -2.296 |
| num__gap | -1.383 |
| cat__comp_upos_NUM | -1.380 |
| cat__comp_upos_ADP | +1.352 |
| cat__rel_down:acl | +1.249 |
| num__bg_log_count | -1.171 |
| cat__comp_upos_VERB | +1.155 |
| cat__comp_case_Ins | -1.087 |
| cat__rel_infrequent_sklearn | -1.038 |
| cat__comp_upos_PRON | -0.968 |
| cat__rel_up:acl | -0.954 |
| cat__rel_up:compound:lvc | +0.931 |
| num__discontinuous | -0.922 |
| cat__rel_up:conj | -0.798 |
| num__anchor_log_prior | +0.751 |
| cat__comp_upos_CCONJ | -0.701 |
| cat__rel_up:compound | +0.665 |
| cat__rel_up:nmod | -0.654 |
| cat__rel_up:nmod:poss | -0.645 |
| cat__rel_indirect | -0.619 |
| cat__comp_case_Loc | -0.593 |
| cat__comp_upos_NOUN | +0.582 |
| num__src_lex | +0.568 |
| num__bg_log_llr | +0.535 |
| cat__rel_multi | -0.505 |
| cat__rel_down:nmod | -0.493 |
| num__bg_fix_top | -0.486 |
| num__bg_npmi | +0.465 |
| cat__comp_case_Gen | -0.464 |
| num__comp_log_prior | +0.395 |
| num__idiomaticity | +0.378 |
| num__bg_t | +0.369 |
| cat__rel_down:obj | +0.352 |
| num__anchor_idiom | +0.342 |
| cat__comp_case_Abl | -0.315 |
| cat__rel_down:advmod | -0.295 |
| cat__comp_upos_ADV | -0.284 |
| cat__comp_case_Acc | -0.273 |
| num__bg_fix_entropy | +0.231 |
| num__comp_idiom | +0.230 |
| cat__comp_case_None | +0.188 |
| num__anchor_light | +0.158 |
| cat__rel_down:amod | +0.158 |
| num__bg_sig_share | +0.156 |
| num__comp_plural | -0.136 |
| num__n_tokens | +0.133 |
| cat__rel_down:nsubj | -0.131 |
| num__has_subject | +0.116 |
| num__seen_lvc_share | -0.112 |
| num__seen | +0.097 |
| num__src_dep | +0.097 |
| num__has_modifier | -0.096 |
| num__log_n_gold | -0.093 |
| cat__rel_down:conj | +0.083 |
| cat__rel_down:nmod:poss | +0.074 |
| num__canon_match | -0.059 |
| num__verbal_noun | +0.049 |
| num__verb_neg | +0.043 |
| cat__rel_down:obl | +0.036 |
| cat__rel_down:compound | +0.034 |
| num__verb_passive | -0.030 |
| cat__comp_case_Equ | +0.029 |
| num__comp_lvc_share | +0.026 |
| cat__comp_case_Dat | -0.023 |
| num__bg_sig_is_top | +0.023 |
| num__in_dict | -0.013 |
| cat__comp_case_Nom | -0.007 |
| cat__comp_upos_ADJ | -0.006 |
| cat__rel_up:obj | +0.005 |
| num__anchor_aux | +0.001 |
