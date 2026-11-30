from vmwe.candidates import coverage, generate
from vmwe.lexicon import build_train_lexicon
from vmwe.systems import s0_seen2seen


def test_dependency_candidates_bridge_the_gap(sample, cfg):
    lex = build_train_lexicon(sample)
    cands = [c for c in generate(sample, cfg, lex) if c.sent_idx == 0]
    sets = {c.token_ids for c in cands}
    # gözünden (5) ... düştü (8) is found despite the two intervening words.
    assert (5, 8) in sets
    # Pairs a 1-4 token sliding window would add but the tree does not, e.g. müdürün+düştü.
    assert (4, 8) not in sets and (6, 8) not in sets
    positives = [c for c in cands if c.label]
    assert [(c.token_ids, c.gold_category) for c in positives] == [((5, 8), "VID")]


def test_full_coverage_on_sample(sample, cfg):
    lex = build_train_lexicon(sample)
    report = coverage(sample, generate(sample, cfg, lex))
    assert report["recall"] == 1.0


def test_s0_accepts_literal_use_too(sample):
    # S0 has no context model: the literal "lensi gözünden düştü" is (wrongly) accepted.
    lex = build_train_lexicon(sample)
    preds = s0_seen2seen.predict(sample, lex)
    assert [m.token_ids for m in preds[0]] == [(5, 8)]
    assert [m.token_ids for m in preds[1]] == [(3, 4)]
