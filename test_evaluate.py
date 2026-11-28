from evaluate import evaluate


def test_lp_00000_correct_final_but_wrong_cell():
    r = evaluate("lp_00000", "responses/lp_00000_chatgpt.txt")
    assert r["label"] == "correct_final_wrong_intermediate"
    assert len(r["cell_errors"]) == 1


def test_lp_00001_correct_final_but_two_wrong_cells():
    r = evaluate("lp_00001", "responses/lp_00001_chatgpt.txt")
    assert r["label"] == "correct_final_wrong_intermediate"
    assert len(r["cell_errors"]) == 2