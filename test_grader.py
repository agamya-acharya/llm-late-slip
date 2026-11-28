from grader import grade

SEED = {"objective": [4, 3], "answer": {"x1": "2", "x2": "6", "z": "26"}}
FRAC = {"objective": [2, 3], "answer": {"x1": "41/19", "x2": "45/19", "z": "217/19"}}


def test_correct():
    assert grade(SEED, "x₁ = 2, x₂ = 6\nZ = 4(2)+3(6) = 26")["label"] == "correct"


def test_your_incident_is_a_late_slip():
    text = "x₁ = 2, x₂ = 6\nZ = 4(2) + 3(6) = 8 + 18 = 38"
    assert grade(SEED, text)["label"] == "late_slip"


def test_wrong_vertex():
    assert grade(SEED, "x1 = 5, x2 = 0, Z = 20")["label"] == "wrong_solution_consistent"


def test_latex_fractions():
    text = r"$x_1 = \frac{41}{19}$, $x_2 = \frac{45}{19}$, $Z = \frac{217}{19}$"
    assert grade(FRAC, text)["label"] == "correct"


def test_unparsed():
    assert grade(SEED, "I am not sure.")["label"] == "unparsed"