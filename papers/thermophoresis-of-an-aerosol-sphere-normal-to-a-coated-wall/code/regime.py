"""Regime map: where the particle is arrested (U = 0 at a stable gap) in the (k*, Ct*) plane, for three walls.

The Knudsen number enters every surface coefficient, so all four scale together: Cm* = Ct*/2 (particle) and
Ctw* = Ct*, Cmw* = Ct*/2 (wall surface, same gas and accommodation; C_m/C_t = 1.14/2.18 ~ 1/2). sigma = 1.
Walls: bare (d = 0), reference coating (k_c* = 0.1, d/a = 1), soot-like deposit (k_c* = 1.5, d/a = 10;
Lance et al. 2009: k_c = 0.041 W/m K against about 0.026 W/m K for air).
For each point: the first a/b in [0.3, 0.99] where U changes from positive to negative, and the gap
(b - a)/l = [(b - a)/a] C_t/Ct*, C_t = 2.18. Results are cached per point (key: solver source + parameters).
"""
from __future__ import annotations

import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import hashlib, json
from multiprocessing import Pool
import numpy as np
from scipy.optimize import brentq
from solver import solve, REF
from common import DATA
from rp_agent.numbers import record

CT_KIN = 2.18
KS = np.logspace(-1, 3, 25)
CT = np.logspace(np.log10(0.01), np.log10(0.3), 13)
SCAN = [0.3, 0.5, 0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.93, 0.95, 0.97, 0.99]
WALLS = {"bare": dict(d=0.0), "coating": dict(kc=0.1, d=1.0), "deposit": dict(kc=1.5, d=10.0)}
CACHE = os.path.join(DATA, "cache", "regime"); os.makedirs(CACHE, exist_ok=True)
SRC = hashlib.sha1(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "solver.py"), "rb").read()).hexdigest()[:12]


def params(wall, ks, ct):
    return dict(REF, ks=float(ks), Ct=float(ct), Cm=ct / 2, Ctw=float(ct), Cmw=ct / 2, sigma=1.0, **WALLS[wall])


def arrest(p):
    """First downward zero of U(a/b) on [0.3, 0.99], or nan."""
    key = hashlib.sha1((SRC + "v1" + json.dumps(p, sort_keys=True)).encode()).hexdigest()[:20]
    f = os.path.join(CACHE, key + ".json")
    if os.path.exists(f):
        return json.load(open(f))["root"]
    u = [solve(x, **p) for x in SCAN]
    r = float("nan")
    for i in range(len(SCAN) - 1):
        if u[i] > 0 >= u[i + 1]:
            r = brentq(lambda x: solve(x, **p), SCAN[i], SCAN[i + 1], xtol=1e-5)
            break
    json.dump({"root": r}, open(f, "w"))
    return r


def gap_mfp(root, ct):
    return (1 / root - 1) * CT_KIN / ct


if __name__ == "__main__":
    jobs = [(w, i, j) for w in WALLS for i, ks in enumerate(KS) for j, ct in enumerate(CT)]
    with Pool(4) as pool:
        res = pool.map(arrest, [params(w, KS[i], CT[j]) for w, i, j in jobs], chunksize=2)
    out = {}
    for w in WALLS:
        R = np.full((len(CT), len(KS)), np.nan)
        for (ww, i, j), r in zip(jobs, res):
            if ww == w:
                R[j, i] = r
        G = gap_mfp(R, CT[:, None])
        out[w] = (R, G)
        np.savez(os.path.join(DATA, f"regime_{w}.npz"), ks=KS, ct=CT, root=R, gap_mfp=G)
        n = np.isfinite(R).sum(); m = (G >= 5).sum()
        print(f"{w}: arrest at {n} of {R.size} points, {m} with gap >= 5 mean free paths")
    # numbers quoted in the text
    Rb, Gb = out["bare"]
    record("RegimeBareArrests", float(np.isfinite(Rb).sum()), "{:.0f}", "grid points with an arrest, bare wall")
    for w, nm in (("coating", "Coat"), ("deposit", "Dep")):
        R, G = out[w]
        # smallest k* arrested inside the slip-flow range (gap >= 5 l) at the smallest Ct*
        ok = np.where(G[0] >= 5)[0]
        record(f"Regime{nm}KsMin", float(KS[ok[0]]) if len(ok) else float("nan"), "{:.1f}",
               f"smallest k* on the grid with gap >= 5 l at Ct* = {CT[0]:.2f}, {w}")
        okc = [CT[j] for j in range(len(CT)) if np.any(G[j] >= 5)]
        record(f"Regime{nm}CtMax", float(max(okc)) if okc else float("nan"), "{:.2f}",
               f"largest Ct* on the grid with an arrest at gap >= 5 l, {w}")
        record(f"Regime{nm}RadMin", CT_KIN * 0.067 / max(okc), "{:.1f}",
               f"radius (um, air at 25 C, l = 67 nm) for that Ct*, {w}")
