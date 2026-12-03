"""Record the numbers the text quotes from the computed data (figures/data) as \\val macros.

Run:  python3 scripts/rp.py run <slug> code/record_numbers.py
"""
import os
import numpy as np
from rp_agent.numbers import record

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "figures", "data")


def vortex(key):
    d = np.load(os.path.join(DATA, f"stream_{key}.npz"))
    P, rho, z = d["psi"], d["rho"], d["z"]
    R, Z = np.meshgrid(rho, z)
    m = (R > 0.3) & np.isfinite(P) & (R < rho[-1] - 0.1)
    i, j = np.unravel_index(np.nanargmin(np.where(m, P, np.inf)), P.shape)
    # quadratic refinement of the minimum of psi (vortex centre)
    def refine(f0, fm, fp, x0, h):
        den = fm - 2 * f0 + fp
        return x0 + (0.5 * h * (fm - fp) / den if den != 0 else 0.0)
    r = refine(P[i, j], P[i, j - 1], P[i, j + 1], rho[j], rho[1] - rho[0])
    zz = refine(P[i, j], P[i - 1, j], P[i + 1, j], z[i], z[1] - z[0])
    return r, zz


ra, za = vortex("a")
rc, zc = vortex("c")
record("VortexAr", ra, "{:.1f}", "ring-vortex radius, identical spheres, no-slip wall")
record("VortexAz", za, "{:.1f}", "ring-vortex height")
record("VortexCr", rc, "{:.1f}", "ring-vortex radius, a2/a1 = 0.5")
record("VortexCz", zc, "{:.1f}", "ring-vortex height, a2/a1 = 0.5")

H = np.loadtxt(os.path.join(DATA, "H_equal.csv"), delimiter=",", skiprows=1)
x = H[:, 0]
i0, i9 = np.argmin(abs(x)), np.argmin(abs(x - 0.9))
record("HotwoUnb", -H[i0, 2], "{:.3f}", "-H12 unbounded, identical, spacing 0.8")
record("HotwoWall", -H[i9, 2], "{:.3f}", "-H12 at a1/z0 = 0.9")
record("ScreenEqual", 100 * (1 - H[i9, 2] / H[i0, 2]), "{:.0f}", "screening of -H12, identical spheres, percent")

H2 = np.loadtxt(os.path.join(DATA, "H_a2.csv"), delimiter=",", skiprows=1)
s0, s9 = -H2[i0, 2] * 2.0, -H2[i9, 2] * 2.0      # H12 a2/a1
record("ScreenAtwoUnb", s0, "{:.2f}", "H12 a2/a1 unbounded, a2/a1 = 2")
record("ScreenAtwoWall", s9, "{:.2f}", "H12 a2/a1 at a1/z0 = 0.9")
record("ScreenAtwo", 100 * (1 - s9 / s0), "{:.0f}", "screening, a2/a1 = 2, percent")
# three identical no-slip spheres near a no-slip wall (a1/z0 = 0.5, 2a/d = 0.8): sphere 1 hardly feels sphere 3
import sys
sys.path.insert(0, HERE)
from solver import solve  # noqa: E402
drags = {}
for N, names in [(2, ["PairOne", "PairTwo"]), (3, ["ChainOne", "ChainTwo", "ChainThree"])]:
    F, _ = solve([1.0] * N, [2.5 * i for i in range(N)], [1.0] * N, [0.0] * N, 2.0, 0.0, 60)
    for nm, v in zip(names, F / (-6 * np.pi)):
        drags[nm] = v
        record(nm, v, "{:.3f}", f"normalized drag, {N} identical spheres, a1/z0 = 0.5, 2a/d = 0.8")
record("ChainChange", 100 * (1 - drags["ChainOne"] / drags["PairOne"]), "{:.1f}",
       "change of the drag on sphere 1 when a third sphere is added, percent")
print("recorded")
