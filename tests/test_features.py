from vmwe.background import CountStore, BackgroundStats, extract_pairs
from vmwe.candidates import generate
from vmwe.categorize import categorize
from vmwe.features import CATEGORICAL, NUMERIC, build_rows
from vmwe.lexicon import build_train_lexicon

from test_background import SENT_DOWN


def _bg(tmp_path, cfg):
    store = CountStore(tmp_path / "bg.sqlite")
    store.add(extract_pairs(SENT_DOWN, cfg))
    store.flush({"words_done": 3})
    store.close()
    return BackgroundStats(tmp_path / "bg.sqlite")


def test_rows_have_all_model_inputs(sample, cfg, tmp_path):
    lex = build_train_lexicon(sample)
    rows = build_rows(sample, generate(sample, cfg, lex), lex, _bg(tmp_path, cfg), cfg)
    assert rows and all(set(NUMERIC + CATEGORICAL) <= set(r) for r in rows)
    idiom = next(r for r in rows if r["sent_idx"] == 0 and r["token_ids"] == "5 8")
    assert idiom["label"] == 1 and idiom["seen"] == 1.0
    assert idiom["rel"] == "down:obl" and idiom["comp_case"] == "Abl"
    assert idiom["has_modifier"] == 1.0  # "müdürün" modifies "gözünden"
    assert idiom["bg_log_count"] > 0
    # Background saw "göz" only as Case=Abl|Person[psor]=3; here it also carries Number features.
    assert idiom["bg_sig_share"] == 0.0 and idiom["bg_sig_is_top"] == 0.0
    assert idiom["discontinuous"] == 1.0 and idiom["gap"] == 2


def test_categorize_rules():
    light = {"et", "al", "ver"}
    base = {"seen_category": None, "comp_log_prior": 0.0, "comp_lvc_share": 0.0}
    assert categorize(dict(base, seen_category="VID", verb_lemma="et"), light) == "VID"
    assert categorize(dict(base, verb_lemma="düş"), light) == "VID"
    assert categorize(dict(base, verb_lemma="et"), light) == "LVC.full"  # unknown noun
    known_vid = dict(base, verb_lemma="al", comp_log_prior=2.0, comp_lvc_share=0.1)
    assert categorize(known_vid, light) == "VID"
    assert categorize(dict(base, seen_category=float("nan"), verb_lemma="düş"), light) == "VID"
