"""Exact (collocation) versus far-field (one reflection, code/reflections.py) U/U0 for four walls/particles."""
from __future__ import annotations

import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
from common import COATED, UNCOATED, pmap, write_csv
from reflections import reflections, R1_iso
from rp_agent.numbers import record

CASES = {"uncoated k*=10": UNCOATED, "coated k*=10": COATED, "coated k*=0.1": dict(COATED, ks=0.1),
         "deposit k*=10": dict(COATED, kc=1.5, d=10.0)}
AB = np.unique(np.concatenate([np.geomspace(0.03, 0.5, 30), np.linspace(0.5, 0.95, 19)]))

if __name__ == "__main__":
    names = list(CASES)
    ex = np.array(pmap([(ab, CASES[n]) for n in names for ab in AB])).reshape(len(names), len(AB))
    rf = np.array([[reflections(ab, **CASES[n]) for ab in AB] for n in names])
    write_csv("asymptotic", "a", AB, {**{f"exact {n}": ex[i] for i, n in enumerate(names)},
                                      **{f"reflection {n}": rf[i] for i, n in enumerate(names)}}, "a/b")
    write_csv("asymptotic", "b", AB, {n: np.abs(ex[i] - rf[i]) for i, n in enumerate(names)}, "a/b",
              xscale="log", yscale="log")
    k3 = np.searchsorted(AB, 0.3)
    record("ReflDiffThird", float(np.max(np.abs(ex - rf)[:, :k3 + 1])), "{:.0e}",
           "max |exact - reflection| for a/b <= 0.3, four cases")
    i5 = np.argmin(np.abs(AB - 0.5))
    record("ReflDiffHalf", float(np.max(np.abs(ex - rf)[:, i5])), "{:.3f}", "max |exact - reflection| at a/b = 0.5")
    # leading coefficient (a/b)^3: R1/4 + 1/2, the same for coated and uncoated walls
    record("ReflCubicRef", R1_iso(10, 0.2) / 4 + 0.5, "{:.3f}", "coefficient of (a/b)^3, k* = 10, Ct* = 0.2")
    print("asymptotic data written")
