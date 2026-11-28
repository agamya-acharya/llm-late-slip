from fractions import Fraction as F

from grader import load_problem
from simplex_reference import simplex_tableaus

# Final tableaus exactly as ChatGPT wrote them in the two pilots.
# Rows are matched by basis variable name, so row order doesn't matter.
PILOTS = {
    "lp_00000": {
        "rows": {
            "x2": ["0", "1", "5/19", "-1/19", "45/19"],
            "x1": ["1", "0", "-6/19", "5/19", "41/19"],
        },
        "cj_zj": ["0", "0", "-1/19", "-7/19"],
    },
    "lp_00001": {
        "rows": {
            "x1": ["1", "0", "6/19", "-5/19", "80/19"],
            "x2": ["0", "1", "-1/19", "2/19", "50/19"],
        },
        "cj_zj": ["0", "0", "-12/19", "-3/19"],
    },
}


def compare_tableau(ref, names, claimed_rows, claimed_cjzj):
    """Return a list of human-readable mismatches between a claimed tableau and the reference."""
    errors = []
    cols = names + ["RHS"]
    for basis_var, true_row in zip(ref["basis"], ref["rows"]):
        if basis_var not in claimed_rows:
            errors.append(f"basis variable {basis_var} missing from claimed tableau")
            continue
        for col, true, claim in zip(cols, true_row, claimed_rows[basis_var]):
            if F(claim) != true:
                errors.append(f"row {basis_var}, column {col}: claimed {claim}, correct {true}")
    for col, true, claim in zip(names, ref["cj_zj"], claimed_cjzj):
        if F(claim) != true:
            errors.append(f"Cj-Zj row, column {col}: claimed {claim}, correct {true}")
    return errors


def check_pilot(pid):
    pr = load_problem(pid)
    names, tabs = simplex_tableaus(pr["objective"], pr["constraints"])
    claim = PILOTS[pid]
    return compare_tableau(tabs[-1], names, claim["rows"], claim["cj_zj"])


if __name__ == "__main__":
    for pid in PILOTS:
        errs = check_pilot(pid)
        print(f"{pid}: {len(errs)} wrong cell(s) in the final tableau")
        for e in errs:
            print("   ", e)