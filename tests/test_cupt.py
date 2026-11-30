import pytest

from vmwe.cupt import MWE, SplitLockedError, encode_mwe_column, load_split, read_cupt, write_cupt


def test_roundtrip_is_byte_identical(sample_path, sample, tmp_path):
    out = tmp_path / "out.cupt"
    write_cupt(out, sample)
    assert out.read_bytes() == sample_path.read_bytes()


def test_gold_mwes(sample):
    assert sample[0].gold_mwes() == [MWE("VID", (5, 8))]
    assert sample[1].gold_mwes() == []


def test_prediction_keeps_first_ten_columns(sample, tmp_path):
    out = tmp_path / "pred.cupt"
    write_cupt(out, sample, [[], [MWE("VID", (3, 4))]])
    pred = read_cupt(out)
    for gold_s, pred_s in zip(sample, pred):
        for g, p in zip(gold_s.tokens, pred_s.tokens):
            assert (g.form, g.lemma, g.feats, g.head, g.deprel) == (p.form, p.lemma, p.feats, p.head, p.deprel)
    assert pred[0].gold_mwes() == []
    assert pred[1].gold_mwes() == [MWE("VID", (3, 4))]


def test_overlapping_codes():
    cols = encode_mwe_column(4, [MWE("VID", (1, 3)), MWE("LVC.full", (3, 4))])
    assert cols == ["1:VID", "*", "1;2:LVC.full", "2"]


def test_test_split_is_locked(cfg):
    with pytest.raises(SplitLockedError):
        load_split(cfg, "test")
