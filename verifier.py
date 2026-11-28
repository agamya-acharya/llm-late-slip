from scipy.optimize import linprog
import sympy as sp


def solve_lp_exact():
    """Seed case: maximise 4x1 + 3x2 s.t. 2x1 + x2 <= 10, x1 + x2 <= 8."""
    # SciPy minimises, so negate the objective
    res = linprog(
        c=[-4, -3],
        A_ub=[[2, 1], [1, 1]],
        b_ub=[10, 8],
        bounds=[(0, None), (0, None)],
        method="highs",
    )
    return res.x, -res.fun


def check_step(expression: str, claimed_value: str) -> bool:
    """Evaluate an expression exactly and compare it to a model's claimed value."""
    true_val = sp.Rational(sp.sympify(expression))
    claimed = sp.Rational(sp.sympify(claimed_value))
    return true_val == claimed


if __name__ == "__main__":
    x, z = solve_lp_exact()
    print("SciPy solution:", x, "Z =", z)
    print("Model's step '4*2 + 3*6 = 38' correct?", check_step("4*2 + 3*6", "38"))
    print("Correct value '26' correct?", check_step("4*2 + 3*6", "26"))