from vmwe.cupt import MWE
from vmwe.cv import parse_counts, prf
from vmwe.systems.s2_berturk import decode_tags, encode_tags


def test_parse_counts_reads_official_lines():
    report = ("## Global evaluation\n* MWE-based: P=3/4=0.7500 R=3/6=0.5000 F=0.6000\n"
              "* Unseen-in-train: MWE-based: P=1/2=0.5000 R=1/5=0.2000 F=0.2857\n")
    counts = parse_counts(report)
    assert counts["all"] == (3, 4, 3, 6)
    assert counts["unseen"] == (1, 2, 1, 5)
    assert counts["VID"] == (0, 0, 0, 0)
    assert round(prf(counts["all"])[2], 4) == 0.6


def test_tags_round_trip_discontinuous_mwe():
    mwes = [MWE("VID", (1, 4)), MWE("LVC.full", (5, 6))]
    tags = encode_tags(6, mwes)
    assert tags == ["B-VID", "O", "O", "I-VID", "B-LVC.full", "I-LVC.full"]
    assert decode_tags(tags) == mwes


def test_decode_drops_single_tokens_and_starts_on_orphan_inside():
    assert decode_tags(["B-VID", "O"]) == []
    assert decode_tags(["I-VID", "I-VID"]) == [MWE("VID", (1, 2))]
