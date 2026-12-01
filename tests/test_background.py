from types import SimpleNamespace as W

import pytest

from vmwe.association import npmi
from vmwe.background import BackgroundStats, CountStore, extract_pairs


def word(id, lemma, upos, head, deprel, feats="_"):
    return W(id=id, lemma=lemma, upos=upos, head=head, deprel=deprel, feats=feats)


# "Müdürün gözünden düştü" (noun is a dependent of the verb) and
# "Teklifi kabul etti" (light verb hangs off the noun via compound:lvc).
SENT_DOWN = [
    word(1, "müdür", "NOUN", 2, "nmod:poss", "Case=Gen"),
    word(2, "göz", "NOUN", 3, "obl", "Case=Abl|Person[psor]=3"),
    word(3, "düş", "VERB", 0, "root"),
]
SENT_UP = [
    word(1, "teklif", "NOUN", 2, "obj", "Case=Acc"),
    word(2, "kabul", "NOUN", 0, "root", "Case=Nom"),
    word(3, "et", "VERB", 2, "compound:lvc"),
]


def test_extract_pairs_both_directions(cfg):
    down = extract_pairs(SENT_DOWN, cfg)
    assert [(e.verb, e.dep, e.sig, e.rel) for e in down] == [
        ("düş", "göz", "Case=Abl|Person[psor]=3", "down:obl")]
    up = extract_pairs(SENT_UP, cfg)
    assert [(e.verb, e.dep, e.rel) for e in up] == [("et", "kabul", "up:compound:lvc")]


def test_store_flush_accumulates_and_stats_read_back(tmp_path, cfg):
    db = tmp_path / "bg.sqlite"
    store = CountStore(db)
    store.add(extract_pairs(SENT_DOWN, cfg))
    store.flush({"words_done": 3})
    store.add(extract_pairs(SENT_DOWN, cfg) + extract_pairs(SENT_UP, cfg))
    store.flush({"words_done": 6})
    assert store.meta("words_done") == 6
    store.close()

    stats = BackgroundStats(db)
    assert stats.total == 3
    assert stats.pair("düş", "göz") == 2
    f = stats.features("düş", "göz")
    assert f["bg_count"] == 2
    assert f["npmi"] == pytest.approx(npmi(2, 2, 2, 3))
    assert f["fix_entropy"] == 1.0 and f["fix_top"] == 1.0  # always ablative + possessive
    assert stats.features("al", "kitap")["npmi"] == -1.0  # unseen pair gets neutral values
