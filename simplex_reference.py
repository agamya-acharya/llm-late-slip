from fractions import Fraction as F


def simplex_tableaus(obj, cons):
    """Solve a max LP (<= constraints) with the simplex method, exactly.

    Returns (column_names, list_of_tableaus). Each tableau holds the basis,
    the rows (coefficients + RHS), the Cj-Zj row and the current Z.
    Rule used: largest positive Cj-Zj enters; minimum ratio leaves
    (ties go to the lowest index).
    """
    m = len(cons)
    names = ["x1", "x2"] + [f"s{i + 1}" for i in range(m)]
    c = [F(obj[0]), F(obj[1])] + [F(0)] * m
    rows = []
    for i, (a, b, r) in enumerate(cons):
        rows.append([F(a), F(b)] + [F(1) if j == i else F(0) for j in range(m)] + [F(r)])
    basis = [2 + i for i in range(m)]
    tableaus = []

    def snapshot():
        cb = [c[j] for j in basis]
        zj = [sum(cb[i] * rows[i][j] for i in range(m)) for j in range(len(names))]
        cjzj = [c[j] - zj[j] for j in range(len(names))]
        z = sum(cb[i] * rows[i][-1] for i in range(m))
        tableaus.append({
            "basis": [names[j] for j in basis],
            "rows": [r[:] for r in rows],
            "cj_zj": cjzj,
            "z": z,
        })
        return cjzj

    while True:
        cjzj = snapshot()
        best = max(cjzj)
        if best <= 0:
            break
        enter = cjzj.index(best)
        ratios = [(rows[i][-1] / rows[i][enter], i) for i in range(m) if rows[i][enter] > 0]
        if not ratios:
            raise ValueError("Problem is unbounded")
        _, leave = min(ratios)
        piv = rows[leave][enter]
        rows[leave] = [v / piv for v in rows[leave]]
        for i in range(m):
            if i != leave:
                f = rows[i][enter]
                rows[i] = [rows[i][k] - f * rows[leave][k] for k in range(len(rows[i]))]
        basis[leave] = enter
    return names, tableaus


if __name__ == "__main__":
    import sys
    from grader import load_problem

    pr = load_problem(sys.argv[1])
    names, tabs = simplex_tableaus(pr["objective"], pr["constraints"])
    for k, t in enumerate(tabs):
        print(f"\nTableau {k}")
        print("basis".ljust(6), *[n.rjust(8) for n in names], "RHS".rjust(8))
        for b, row in zip(t["basis"], t["rows"]):
            print(b.ljust(6), *[str(v).rjust(8) for v in row])
        print("Cj-Zj".ljust(6), *[str(v).rjust(8) for v in t["cj_zj"]], ("Z=" + str(t["z"])).rjust(8))