from generator import generate_lp, scipy_check


def test_reference_matches_scipy():
    for seed in range(200):
        assert scipy_check(generate_lp(seed))


def test_deterministic():
    assert generate_lp(7) == generate_lp(7)