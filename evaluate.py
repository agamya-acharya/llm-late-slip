import sys

from grader import grade, load_problem
from tableau_check import PILOTS, check_pilot


def evaluate(pid, path):
    """Final-answer verdict plus tableau cell check, in one result."""
    pr = load_problem(pid)
    with open(path, encoding="utf-8") as f:
        res = grade(pr, f.read())
    # None means this response's tableau hasn't been entered into PILOTS yet
    cell_errors = check_pilot(pid) if pid in PILOTS else None
    label = res["label"]
    if label == "correct" and cell_errors:
        label = "correct_final_wrong_intermediate"
    return {"label": label, "parsed": res["parsed"], "cell_errors": cell_errors}


if __name__ == "__main__":
    pid, path = sys.argv[1], sys.argv[2]
    r = evaluate(pid, path)
    print("Verdict:", r["label"])
    print("Parsed: ", {k: str(v) for k, v in r["parsed"].items()})
    if r["cell_errors"] is None:
        print("Tableau: not checked (add this response's final tableau to PILOTS)")
    else:
        print(f"Tableau: {len(r['cell_errors'])} wrong cell(s)")
        for e in r["cell_errors"]:
            print("   ", e)