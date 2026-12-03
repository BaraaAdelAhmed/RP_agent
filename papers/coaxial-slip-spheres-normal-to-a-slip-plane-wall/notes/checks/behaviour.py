"""Exact locations of the changes of behaviour quoted in the results (root finding on the solver, not the plots).

Each extremum is located by a bounded scalar minimisation at truncation M and re-located at M + 20 to show it does not
move with the truncation.  Output: notes/checks/behaviour.out
"""
import os, sys, json
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "code"))
from solver import normalized_drag, H_coeffs, single_drag, INF  # noqa: E402
from compute_curves import choose_M  # noqa: E402


def extremum(task):
    name, a1z0, a2, which, sign, lo, hi, dM = task
    def f(s):
        M = choose_M(a1z0, s, a2) + dM
        return sign * normalized_drag(a1z0, s, a2_a1=a2, M=M)[which]
    r = minimize_scalar(f, bounds=(lo, hi), method="bounded", options={"xatol": 1e-4})
    return name, dM, r.x, sign * r.fun


def half_slip(task):
    """Wall stickiness at which the drag is halfway between perfect-slip and no-slip wall values (identical spheres)."""
    a1z0, which = task
    M = choose_M(a1z0, 0.8, 1.0)
    F = lambda b: normalized_drag(a1z0, 0.8, bwa=b, M=M)[which]
    lo, hi = F(0.0), F(INF)
    g = lambda lb: F(10 ** lb) - 0.5 * (lo + hi)
    lb = brentq(g, -3, 4, xtol=1e-4)
    delta = 1 / a1z0 - 1
    return a1z0, which, 10 ** lb, 1 / 10 ** lb, delta


def sign_change(a1z0):
    M = choose_M(a1z0, 0.8, 1.0)
    H11, H12, H21, H22 = H_coeffs(a1z0, 0.8, M=M, wall=a1z0 > 0)
    return a1z0, -H21 / H22


if __name__ == "__main__":
    tasks = []
    for nm, h, a2, w, sg, lo, hi in [
            ("F2 max, a2=1, a1/z0=0.5", 0.5, 1.0, 1, -1, 0.05, 0.6),
            ("F2 max, a2=1, a1/z0=0.8", 0.8, 1.0, 1, -1, 0.05, 0.7),
            ("F2 max, a2=1, a1/z0=0.95", 0.95, 1.0, 1, -1, 0.05, 0.7),
            ("F2 max, a2=0.5, a1/z0=0.5", 0.5, 0.5, 1, -1, 0.05, 0.8),
            ("F2 max, a2=0.25, a1/z0=0.5", 0.5, 0.25, 1, -1, 0.05, 0.9),
            ("F1 min, a2=0.25, a1/z0=0.5", 0.5, 0.25, 0, 1, 0.3, 0.95),
            ("F2 max, a2=1.25, a1/z0=0.5", 0.5, 1.25, 1, -1, 0.05, 0.99),
            ("F2 max, a2=1.5, a1/z0=0.5", 0.5, 1.5, 1, -1, 0.05, 0.99)]:
        for dM in (0, 20):
            tasks.append((nm, h, a2, w, sg, lo, hi, dM))
    out = {}
    with Pool(4) as pool:
        out["extrema"] = pool.map(extremum, tasks, chunksize=1)
        out["half_slip"] = pool.map(half_slip, [(h, w) for h in (0.5, 0.8, 0.9, 0.95) for w in (0, 1)], chunksize=1)
        out["sign_change"] = pool.map(sign_change, [0.0, 0.3, 0.5, 0.7, 0.8, 0.9])
    with open(os.path.join(HERE, "behaviour.out"), "w") as fh:
        json.dump(out, fh, indent=1)
    for k, v in out.items():
        print(k)
        for row in v:
            print("  ", row)
