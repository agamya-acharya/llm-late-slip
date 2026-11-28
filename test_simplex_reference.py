from fractions import Fraction as F

from simplex_reference import simplex_tableaus


def test_seed_case_matches_your_hand_solution():
    names, tabs = simplex_tableaus([4, 3], [(2, 1, 10), (1, 1, 8)])
    assert len(tabs) == 3
    final = tabs[-1]
    assert final["basis"] == ["x1", "x2"]
    assert final["rows"][0] == [1, 0, 1, -1, 2]
    assert final["rows"][1] == [0, 1, -1, 2, 6]
    assert final["cj_zj"] == [0, 0, -1, -2]
    assert final["z"] == 26


def test_lp_00000_cjzj_s1_is_minus_3_over_19():
    # ChatGPT wrote -1/19 here; the true value is -3/19
    _, tabs = simplex_tableaus([2, 3], [(1, 5, 14), (5, 6, 25)])
    assert tabs[-1]["cj_zj"] == [0, 0, F(-3, 19), F(-7, 19)]


def test_lp_00001_x2_row_s2_is_4_over_19():
    # ChatGPT wrote 2/19 here, and 3/19 and -3/19 in the Zj and Cj-Zj rows
    _, tabs = simplex_tableaus([3, 6], [(4, 5, 30), (1, 6, 20)])
    final = tabs[-1]
    assert final["rows"][1] == [0, 1, F(-1, 19), F(4, 19), F(50, 19)]
    assert final["cj_zj"] == [0, 0, F(-12, 19), F(-9, 19)]