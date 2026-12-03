"""Compute the data of every parametric figure with the collocation solver (code/solver.py).

Writes figures/data/<figure>.csv (one row per abscissa value, one column per curve and sphere).
Existing files are kept unless --force is given.  Run from code/:  python3 compute_curves.py [--force] [names]
"""
import os
import sys
import numpy as np
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solver import normalized_drag, H_coeffs, basset_f, INF  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "data")
os.makedirs(DATA, exist_ok=True)


def choose_M(a1_z0, spacing, a2_a1):
    """Truncation from the smallest gap (relative to the smaller radius), checked in tests/test_solver.py."""
    a1, a2 = 1.0, a2_a1
    gaps = []
    if a1_z0 > 0:
        gaps.append(1.0 / a1_z0 - 1.0)
    if spacing > 0:
        gaps.append(((a1 + a2) / spacing - a1 - a2) / min(a1, a2))
    g = max(min(gaps), 1e-4) if gaps else 1.0
    M = int(np.clip(12 + 8.5 / np.sqrt(g), 24, 290))
    return M + (M % 2)


def drag(p):
    a1_z0, sp, a2, b1, b2, bw, r = p
    M = choose_M(a1_z0, sp, a2)
    return normalized_drag(a1_z0, sp, a2_a1=a2, ba1=b1, ba2=b2, bwa=bw, U2_U1=r, M=M, wall=a1_z0 > 0)


def hco(p):
    a1_z0, sp, a2, b1, b2, bw = p
    M = choose_M(a1_z0, sp, a2)
    return H_coeffs(a1_z0, sp, a2_a1=a2, ba1=b1, ba2=b2, bwa=bw, M=M, wall=a1_z0 > 0)


A1Z0 = [0.2, 0.5, 0.8, 0.9, 0.95]
A1Z0_0 = [0.0, 0.5, 0.8, 0.9, 0.95]
STICK = [0.0, 0.1, 1.0, 10.0, INF]
RATIOS = [0.25, 0.5, 1.0, 2.0, 4.0]
SPACINGS = [0.5, 0.8, 0.9, 0.99, 0.999]
X_WALL = np.concatenate([np.linspace(0.0, 0.9, 19), 1 - np.geomspace(0.1, 0.005, 13)[1:]])
X_SPACING = np.concatenate([np.linspace(0.02, 0.9, 23), 1 - np.geomspace(0.1, 0.001, 11)[1:]])
X_STICK = np.geomspace(0.01, 1000, 26)
X_GAP = np.geomspace(1e-3, 10, 31)
X_SIZE = np.geomspace(0.1, 10, 25)


def lab(v):
    return "inf" if np.isinf(v) else f"{v:g}"


def specs():
    """name -> (x values, x label, list of (curve label, function x -> parameter tuple))."""
    S = {}
    S["wall_equal"] = (X_WALL, "a1_z0", [(f"bw={lab(b)}", lambda x, b=b: (x, 0.8, 1.0, INF, INF, b, 1.0)) for b in STICK])
    S["wallslip_equal"] = (X_STICK, "bwa1", [(f"a1z0={h:g}", lambda x, h=h: (h, 0.8, 1.0, INF, INF, x, 1.0)) for h in A1Z0])
    S["contact_noslip"] = (X_GAP, "gap", [(f"ba={lab(b)}", lambda x, b=b: (1 / (1 + x), 0.8, 1.0, b, b, INF, 1.0)) for b in STICK])
    S["contact_slip"] = (X_GAP, "gap", [(f"ba={lab(b)}", lambda x, b=b: (1 / (1 + x), 0.8, 1.0, b, b, 1.0, 1.0)) for b in STICK])
    S["spacing_equal"] = (X_SPACING, "spacing", [(f"a1z0={h:g}", lambda x, h=h: (h, x, 1.0, INF, INF, INF, 1.0)) for h in A1Z0_0])
    S["spacing_unequal"] = (X_SPACING, "spacing", [(f"a2={q:g}", lambda x, q=q: (0.5, x, q, INF, INF, INF, 1.0)) for q in RATIOS])
    S["sizeratio"] = (X_SIZE, "a2_a1", [(f"a1z0={h:g}", lambda x, h=h: (h, 0.8, x, INF, INF, INF, 1.0)) for h in A1Z0_0])
    S["particleslip"] = (X_STICK, "ba", [(f"a1z0={h:g}", lambda x, h=h: (h, 0.8, 1.0, x, x, INF, 1.0)) for h in A1Z0])
    S["slip1"] = (X_STICK, "b1a1", [(f"a1z0={h:g}", lambda x, h=h: (h, 0.8, 1.0, x, INF, INF, 1.0)) for h in A1Z0])
    S["slip2"] = (X_STICK, "b2a2", [(f"sp={s:g}", lambda x, s=s: (0.5, s, 1.0, INF, x, INF, 1.0)) for s in SPACINGS])
    return S


def hspecs():
    xs = np.concatenate([np.linspace(0.0, 0.9, 19), [0.925, 0.95]])
    return {"H_equal": (xs, [lambda x: (x, 0.8, 1.0, INF, INF, INF)]),
            "H_a2": (xs, [lambda x: (x, 0.8, 2.0, INF, INF, INF)])}


def run(names, force, procs=4):
    S = specs()
    H = hspecs()
    with Pool(procs) as pool:
        for name in names:
            out = os.path.join(DATA, name + ".csv")
            if os.path.exists(out) and not force:
                print("keep", out)
                continue
            if name in S:
                xs, xl, curves = S[name]
                params = [f(x) for _, f in curves for x in xs]
                res = pool.map(drag, params, chunksize=1)
                cols = [xs]
                head = [xl]
                for q, (lbl, _) in enumerate(curves):
                    r = np.array(res[q * len(xs):(q + 1) * len(xs)])
                    cols += [r[:, 0], r[:, 1]]
                    head += [lbl + ":F1", lbl + ":F2"]
            else:
                xs, fs = H[name]
                params = [fs[0](x) for x in xs]
                res = np.array(pool.map(hco, params, chunksize=1))
                cols = [xs] + [res[:, i] for i in range(4)]
                head = ["a1_z0", "H11", "H12", "H21", "H22"]
            np.savetxt(out, np.column_stack(cols), delimiter=",", header=",".join(head), comments="")
            print("wrote", out, flush=True)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    names = args or list(specs()) + list(hspecs())
    run(names, "--force" in sys.argv)
