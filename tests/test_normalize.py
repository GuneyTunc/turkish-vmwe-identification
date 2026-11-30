from vmwe.normalize import case_of, norm_lemma, signature, tr_lower


def test_turkish_lowercase():
    assert tr_lower("IŞIK") == "ışık"
    assert tr_lower("İSTANBUL") == "istanbul"


def test_circumflex_removed():
    assert norm_lemma("kâğıt") == "kağıt"
    assert norm_lemma(" Hâl ") == "hal"


def test_signature_order_and_filter():
    feats = "Person[psor]=3|Case=Abl|Number=Sing|Number[psor]=Sing|Polarity=Pos"
    assert signature(feats) == "Case=Abl|Number=Sing|Number[psor]=Sing|Person[psor]=3"
    assert case_of(feats) == "Abl"
    assert signature("_") == ""
