from vmwe.lexicon import build_train_lexicon


def test_idiomaticity_counts_literal_cooccurrence(sample):
    lex = build_train_lexicon(sample)
    entry = lex.get(("düş", "göz"))
    assert entry is not None and entry.anchor == "düş" and entry.others == ("göz",)
    assert entry.n_gold == 1
    assert entry.n_matched == 2 and entry.n_matched_gold == 1
    assert entry.idiomaticity == 0.5
    assert entry.majority_category == "VID"
    assert entry.canonical_signature("göz") == "Case=Abl|Number=Sing|Number[psor]=Sing|Person[psor]=3"
