"""Convergence of U/U0 with the number of collocation points N (error-analysis figure and error budget).

Error = |U/U0(N) - U/U0(N_ref = 160)| for three cases at a/b = 0.5, 0.9, 0.95, 0.99. The error falls
geometrically, |e| ~ exp(-c N); c is fitted on the points above the round-off floor (1e-13).
"""
from __future__ import annotations

import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
from common import COATED, UNCOATED, pmap, write_csv
from rp_agent.numbers import record

NREF = 160
NS = list(range(8, 132, 4))
SEPS = [0.5, 0.9, 0.95, 0.99]
CASES = {"coated": COATED, "uncoated": UNCOATED, "coatedKsHundred": dict(COATED, ks=100.0, Ct=0.02, Cm=0.01)}

if __name__ == "__main__":
    tasks, keys = [], []
    for cn, p in CASES.items():
        for ab in SEPS:
            for N in NS + [NREF]:
                tasks.append((ab, dict(p, N=N))); keys.append((cn, ab, N))
    vals = dict(zip(keys, pmap(tasks)))
    rates, need = {}, {}
    for cn in CASES:
        curves = {}
        for ab in SEPS:
            e = np.array([abs(vals[(cn, ab, N)] - vals[(cn, ab, NREF)]) for N in NS])
            curves[f"a/b={ab}"] = np.maximum(e, 1e-16)
            m = e > 1e-13
            if m.sum() >= 3:
                rates[(cn, ab)] = -np.polyfit(np.array(NS)[m], np.log(e[m]), 1)[0]
            ok = [N for N, ee in zip(NS, e) if np.all(e[NS.index(N):] < 1e-6)]
            need[(cn, ab)] = ok[0] if ok else None
        write_csv("convergence", cn, NS, curves, "N", yscale="log")
    for k, v in sorted(rates.items()):
        print(f"{k}: rate c = {v:.3f}, N for 1e-6: {need[k]}")
    cmin = min(rates[(cn, 0.99)] for cn in CASES)
    record("ConvRateNinetyNine", cmin, "{:.2f}", "smallest fitted rate c in |e| ~ exp(-cN) at a/b = 0.99 (three cases)")
    record("ConvRateHalf", min(rates[(cn, 0.5)] for cn in CASES if (cn, 0.5) in rates), "{:.2f}",
           "smallest fitted rate c at a/b = 0.5")
    record("ConvNeedNinetyNine", max(need[(cn, 0.99)] for cn in CASES), "{:.0f}",
           "N at which |e| < 1e-6 at a/b = 0.99 for all three cases")
    record("ConvNeedNine", max(need[(cn, 0.9)] for cn in CASES), "{:.0f}",
           "N at which |e| < 1e-6 at a/b = 0.9 for all three cases")
    # empirical law c = A (1 - a/b)^(1/2): mean and spread of A over cases and separations
    A = np.array([v / np.sqrt(1 - ab) for (cn, ab), v in rates.items() if ab >= 0.9])
    record("ConvLawConst", float(A.mean()), "{:.1f}", "mean of c/(1-a/b)^(1/2) over three cases, a/b = 0.9-0.99")
    record("ConvLawSpread", float(np.max(np.abs(A / A.mean() - 1)) * 100), "{:.0f}", "max deviation of c/(1-a/b)^(1/2) from its mean (%)")
    # error budget of the plotted values: the N used (default_N) against N_ref
    from solver import default_N
    eb = max(abs(vals[(cn, ab, N)] - vals[(cn, ab, NREF)]) for cn in CASES for ab in SEPS
             for N in [default_N(ab)] if (cn, ab, N) in vals)
    record("ErrBudgetN", eb, "{:.0e}", "max |U/U0(default N) - U/U0(N=160)| over the three cases and four a/b")
