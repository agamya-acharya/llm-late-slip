from tableau_check import check_pilot


def test_lp_00000_has_exactly_one_wrong_cell():
    errs = check_pilot("lp_00000")
    assert len(errs) == 1
    assert "Cj-Zj row, column s1: claimed -1/19, correct -3/19" in errs[0]


def test_lp_00001_has_exactly_two_wrong_cells():
    errs = check_pilot("lp_00001")
    assert len(errs) == 2
    assert any("row x2, column s2: claimed 2/19, correct 4/19" in e for e in errs)
    assert any("Cj-Zj row, column s2: claimed -3/19, correct -9/19" in e for e in errs)