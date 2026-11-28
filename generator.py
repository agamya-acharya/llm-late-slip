import json
import os
import random
from fractions import Fraction

from scipy.optimize import linprog


def _feasible(x, y, cons):
    return x >= 0 and y >= 0 and all(a * x + b * y <= c for a, b, c in cons)


def _vertices(cons):
    """All feasible corner points, computed exactly with Fractions."""
    pts = {(Fraction(0), Fraction(0))}
    for a, b, c in cons:
        pts.add((Fraction(c, a), Fraction(0)))
        pts.add((Fraction(0), Fraction(c, b)))
    (a1, b1, c1), (a2, b2, c2) = cons
    det = a1 * b2 - a2 * b1
    if det != 0:
        x = Fraction(c1 * b2 - c2 * b1, det)
        y = Fraction(a1 * c2 - a2 * c1, det)
        pts.add((x, y))
    return [p for p in pts if _feasible(p[0], p[1], cons)]


def generate_lp(seed):
    """Random 2-variable LP: maximise p*x1 + q*x2 subject to 2 constraints.

    Guarantees: unique optimum, located where BOTH constraints bind with
    x1, x2 > 0 (so the simplex needs two pivots, like the seed case).
    """
    rng = random.Random(seed)
    while True:
        cons = [(rng.randint(1, 6), rng.randint(1, 6), rng.randint(6, 30))
                for _ in range(2)]
        p, q = rng.randint(1, 6), rng.randint(1, 6)
        det = cons[0][0] * cons[1][1] - cons[1][0] * cons[0][1]
        if det == 0:
            continue
        scored = sorted(((p * x + q * y, (x, y)) for x, y in _vertices(cons)),
                        reverse=True)
        if len(scored) < 2 or scored[0][0] == scored[1][0]:
            continue  # tie for best: optimum not unique
        z, (x1, x2) = scored[0]
        if x1 <= 0 or x2 <= 0:
            continue
        # both constraints must be binding at the optimum
        if any(a * x1 + b * x2 != c for a, b, c in cons):
            continue
        prompt = (
            "Solve this Linear Programming Problem using the Simplex Method.\n"
            f"Maximize Z = {p}x1 + {q}x2\n"
            "Subject to:\n"
            f"{cons[0][0]}x1 + {cons[0][1]}x2 <= {cons[0][2]}\n"
            f"{cons[1][0]}x1 + {cons[1][1]}x2 <= {cons[1][2]}\n"
            "x1, x2 >= 0"
        )
        return {
            "id": f"lp_{seed:05d}",
            "seed": seed,
            "objective": [p, q],
            "constraints": [list(c) for c in cons],
            "answer": {"x1": str(x1), "x2": str(x2), "z": str(z)},
            "prompt": prompt,
        }


def scipy_check(problem):
    """Independent cross-check of the exact answer using SciPy."""
    p, q = problem["objective"]
    cons = problem["constraints"]
    res = linprog(
        c=[-p, -q],
        A_ub=[[a, b] for a, b, _ in cons],
        b_ub=[c for _, _, c in cons],
        bounds=[(0, None), (0, None)],
        method="highs",
    )
    return abs(-res.fun - float(Fraction(problem["answer"]["z"]))) < 1e-6


if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    problems = [generate_lp(seed) for seed in range(50)]
    assert all(scipy_check(pr) for pr in problems), "Reference mismatch!"
    with open("data/lp_problems.jsonl", "w") as f:
        for pr in problems:
            f.write(json.dumps(pr) + "\n")
    print(f"Wrote {len(problems)} verified problems to data/lp_problems.jsonl")
    print()
    print(problems[0]["prompt"])
    print("Answer:", problems[0]["answer"])