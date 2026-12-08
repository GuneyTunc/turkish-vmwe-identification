# S1 (lr) on dev

- Threshold chosen on dev (MWE F1): 0.825
- Candidates: 5120, positives: 428

## Permutation importance (dev, average precision drop)

| Feature | Mean | Std |
|---|---|---|
| anchor_log_prior | 0.0546 | 0.0099 |
| bg_log_count | 0.0516 | 0.0071 |
| bg_log_llr | 0.0492 | 0.0075 |
| discontinuous | 0.0386 | 0.0129 |
| rel | 0.0332 | 0.0093 |
| gap | 0.0314 | 0.0088 |
| comp_log_prior | 0.0287 | 0.0058 |
| comp_upos | 0.0282 | 0.0025 |
| bg_t | 0.0252 | 0.0100 |
| idiomaticity | 0.0246 | 0.0153 |
| src_lex | 0.0229 | 0.0114 |
| bg_npmi | 0.0205 | 0.0047 |
| bg_fix_entropy | 0.0119 | 0.0031 |
| bg_fix_top | 0.0096 | 0.0036 |
| anchor_idiom | 0.0082 | 0.0036 |
| comp_idiom | 0.0078 | 0.0051 |
| comp_case | 0.0078 | 0.0012 |
| bg_sig_share | 0.0060 | 0.0024 |
| seen | 0.0039 | 0.0057 |
| anchor_light | 0.0036 | 0.0044 |
| comp_plural | 0.0021 | 0.0025 |
| verb_neg | 0.0018 | 0.0010 |
| has_modifier | 0.0017 | 0.0018 |
| src_dep | 0.0016 | 0.0017 |
| has_subject | 0.0006 | 0.0030 |
| bg_sig_is_top | 0.0004 | 0.0004 |
| anchor_aux | 0.0002 | 0.0000 |
| n_tokens | -0.0000 | 0.0004 |
| log_n_gold | -0.0002 | 0.0040 |
| verb_passive | -0.0003 | 0.0014 |
| comp_lvc_share | -0.0005 | 0.0003 |
| canon_match | -0.0005 | 0.0017 |
| seen_lvc_share | -0.0007 | 0.0028 |
| verbal_noun | -0.0011 | 0.0009 |

## Logistic regression coefficients (standardised inputs)

| Feature | Coefficient |
|---|---|
| cat__comp_upos_PROPN | -2.539 |
| num__gap | -1.397 |
| cat__rel_infrequent_sklearn | -1.271 |
| cat__comp_upos_ADP | +1.218 |
| cat__comp_upos_PRON | -1.178 |
| num__bg_log_count | -1.167 |
| cat__rel_down:acl | +1.143 |
| cat__comp_upos_VERB | +1.128 |
| cat__comp_case_Ins | -1.021 |
| cat__rel_up:acl | -0.990 |
| num__discontinuous | -0.927 |
| cat__rel_up:compound:lvc | +0.902 |
| num__anchor_log_prior | +0.766 |
| cat__rel_up:conj | -0.757 |
| cat__rel_up:nmod | -0.749 |
| cat__rel_up:compound | +0.655 |
| cat__comp_case_Loc | -0.611 |
| cat__rel_up:nmod:poss | -0.568 |
| cat__rel_indirect | -0.566 |
| num__bg_log_llr | +0.551 |
| cat__comp_upos_CCONJ | -0.530 |
| cat__rel_down:advmod | -0.518 |
| num__bg_npmi | +0.466 |
| num__bg_fix_top | -0.453 |
| cat__comp_upos_NUM | -0.434 |
| cat__comp_case_Gen | -0.429 |
| num__comp_log_prior | +0.427 |
| num__src_lex | +0.417 |
| num__idiomaticity | +0.393 |
| num__bg_t | +0.377 |
| cat__comp_upos_NOUN | +0.367 |
| num__anchor_idiom | +0.350 |
| cat__rel_down:obj | +0.344 |
| cat__comp_case_Abl | -0.258 |
| cat__comp_upos_ADV | -0.251 |
| cat__comp_case_Acc | -0.251 |
| num__comp_idiom | +0.242 |
| num__bg_fix_entropy | +0.220 |
| cat__comp_case_None | +0.178 |
| cat__comp_upos_ADJ | -0.170 |
| num__seen | +0.167 |
| num__anchor_light | +0.156 |
| num__comp_plural | -0.134 |
| num__log_n_gold | -0.133 |
| num__bg_sig_share | +0.131 |
| cat__rel_down:nsubj | -0.129 |
| num__has_subject | +0.123 |
| cat__rel_down:amod | +0.118 |
| cat__rel_down:nmod | -0.110 |
| cat__rel_down:conj | +0.103 |
| num__has_modifier | -0.101 |
| num__seen_lvc_share | -0.095 |
| num__src_dep | +0.075 |
| num__n_tokens | +0.058 |
| num__canon_match | -0.051 |
| cat__rel_down:obl | +0.051 |
| cat__rel_multi | -0.046 |
| cat__rel_down:nmod:poss | +0.046 |
| num__verb_neg | +0.046 |
| num__verbal_noun | +0.044 |
| cat__rel_up:obj | -0.035 |
| num__verb_passive | -0.034 |
| num__bg_sig_is_top | +0.032 |
| cat__comp_case_Equ | +0.029 |
| cat__comp_case_Dat | -0.027 |
| cat__rel_down:compound | -0.012 |
| num__anchor_aux | +0.006 |
| cat__comp_case_Nom | +0.001 |
| num__comp_lvc_share | -0.001 |
