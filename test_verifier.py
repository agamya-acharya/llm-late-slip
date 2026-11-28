from verifier import check_step


def test_incident():
    assert not check_step("4*2 + 3*6", "38")
    assert check_step("4*2 + 3*6", "26")