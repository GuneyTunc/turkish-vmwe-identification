import math

import pytest

from vmwe.association import fixedness, llr, npmi, t_score

# pair=20, left marginal=50, right marginal=40, total=1000
PAIR, LEFT, RIGHT, TOTAL = 20, 50, 40, 1000


def test_npmi():
    expected = math.log(0.02 / (0.05 * 0.04)) / -math.log(0.02)
    assert npmi(PAIR, LEFT, RIGHT, TOTAL) == pytest.approx(expected)
    assert npmi(0, LEFT, RIGHT, TOTAL) == -1.0


def test_t_score():
    assert t_score(PAIR, LEFT, RIGHT, TOTAL) == pytest.approx((20 - 2.0) / math.sqrt(20))


def test_llr_matches_manual_g2():
    obs = [20, 30, 20, 930]
    exp = [2.0, 48.0, 38.0, 912.0]
    g2 = 2 * sum(o * math.log(o / e) for o, e in zip(obs, exp))
    assert llr(PAIR, LEFT, RIGHT, TOTAL) == pytest.approx(g2)


def test_fixedness():
    assert fixedness([10]) == (1.0, 1.0)
    flat, top = fixedness([5, 5, 5, 5])
    assert flat == pytest.approx(0.0) and top == 0.25
    assert fixedness([]) == (0.0, 0.0)
