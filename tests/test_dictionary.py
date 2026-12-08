from types import SimpleNamespace as W

from vmwe.dictionary import to_item


def test_to_item_strips_infinitive_and_prefers_train_lemmas():
    words = [W(text="Göze", lemma="göze", feats="Case=Dat|Number=Sing"), W(text="almak", lemma="al", feats=None)]
    anchor, others, sigs = to_item(words, ["Göze", "almak"], {"göze": "göz"})
    assert (anchor, others) == ("al", ("göz",))
    assert sigs == {"göz": "Case=Dat|Number=Sing"}
