import json
import re
import sys
from fractions import Fraction

TOL = Fraction(1, 100)  # tolerance for rounded decimals (fix this rule BEFORE the main run)
# A number or fraction that is NOT followed by a variable, letter, digit or "/"
NUM = r"(-?\d+(?:\.\d+)?(?:\s*/\s*\d+)?)(?![\d/x(a-z]|\.\d)"


def normalise(text):
    t = text.lower()
    t = t.replace("₁", "1").replace("₂", "2").replace("≈", "=")
    t = re.sub(r"\\d?frac\s*\{\s*(-?\d+)\s*\}\s*\{\s*(\d+)\s*\}", r"\1/\2", t)
    t = re.sub(r"\\approx", "=", t)
    t = re.sub(r"\\(?:boxed|text|left|right|quad|qquad|max|cdot|times)", " ", t)
    for ch in "*$\\_{}":
        t = t.replace(ch, "")
    return t


def _last(pattern, t):
    matches = re.findall(pattern, t)
    return Fraction(matches[-1].replace(" ", "")) if matches else None


def parse_response(text):
    """Extract the LAST stated value of x1, x2 and Z from a response."""
    t = normalise(text)
    return {
        "x1": _last(r"(?<![\w.])x1\s*[=:]\s*" + NUM, t),
        "x2": _last(r"(?<![\w.])x2\s*[=:]\s*" + NUM, t),
        "z": _last(r"\bz(?:\s*max)?\s*(?:=|:|\bis\b)\s*(?:[^=\n]*=\s*)*" + NUM, t),
    }


def close(a, b):
    return abs(a - b) <= TOL


def grade(problem, text):
    ans = {k: Fraction(v) for k, v in problem["answer"].items()}
    got = parse_response(text)
    if any(v is None for v in got.values()):
        return {"label": "unparsed", "parsed": got}
    p, q = problem["objective"]
    x_ok = close(got["x1"], ans["x1"]) and close(got["x2"], ans["x2"])
    z_ok = close(got["z"], ans["z"])
    consistent = close(got["z"], p * got["x1"] + q * got["x2"])
    if x_ok and z_ok:
        label = "correct"
    elif x_ok:
        label = "late_slip"  # variables right, objective value wrong
    elif consistent:
        label = "wrong_solution_consistent"  # wrong vertex, but Z matches own x's
    else:
        label = "other_error"
    return {"label": label, "parsed": got, "z_consistent_with_own_x": consistent}


def load_problem(pid, path="data/lp_problems.jsonl"):
    with open(path) as f:
        for line in f:
            pr = json.loads(line)
            if pr["id"] == pid:
                return pr
    raise KeyError(pid)


if __name__ == "__main__":
    pid, path = sys.argv[1], sys.argv[2]
    pr = load_problem(pid)
    with open(path, encoding="utf-8") as f:
        res = grade(pr, f.read())
    print("Expected:", pr["answer"])
    print("Parsed:  ", {k: str(v) for k, v in res["parsed"].items()})
    print("Verdict: ", res["label"])