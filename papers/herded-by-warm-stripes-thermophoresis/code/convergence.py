"""Pipeline step 4: convergence of the mobility functions (Table 3 of the paper).

At four heights (PSL, ka = 0.2, Kn = 0.03, beta = 1) the mobility functions of the production discretisation are
compared with (i) more source rings and more azimuthal points per ring (N_r x 1.3, K x 1.5) and (ii) 1.5 times
the Gauss nodes on the sphere and 1.5 times the thermal multipoles. The largest relative change of f_x, f_z and
f_Omega is recorded for each.
"""
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    __import__("os").environ.setdefault(_v, "1")
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import numpy as np
import solver
from rp_agent.numbers import record

KA, KAPPA, KN = 0.2, 5.7, 0.03
HEIGHTS = {"A": 1.05, "B": 1.2, "C": 2.0, "D": 5.0}
_tN, _qN = solver.thermal_N, solver.quadrature_N


def run(args):
    H, variant = args
    kw = {}
    solver.thermal_N, solver.quadrature_N = _tN, _qN             # undo a patch left by an earlier job in this worker
    Nr, K, rho = solver.ring_rule(H)
    if variant == "rings":
        kw = dict(Nr=int(round(1.3 * Nr)), K=int(round(1.5 * K)), cache=False)
    elif variant == "quad":
        solver.thermal_N = lambda H_, ka: int(1.5 * _tN(H_, ka))
        solver.quadrature_N = lambda H_: int(1.5 * _qN(H_))
        kw = dict(Nr=Nr, K=K, cache=False)
    r = solver.mobility(KA, H, KAPPA, KN, aux_kw=kw)
    return np.array([r["fx"], r["fz"], r["fO"]])


if __name__ == "__main__":
    jobs = [(H, v) for H in HEIGHTS.values() for v in ("base", "rings", "quad")]
    with Pool(4, maxtasksperchild=1) as p:          # a fresh worker per job, so no patch carries over
        res = dict(zip(jobs, p.map(run, jobs, chunksize=1)))
    for tag, H in HEIGHTS.items():
        base = res[(H, "base")]
        for v, nm in (("rings", "Ring"), ("quad", "Quad")):
            rel = np.max(np.abs(res[(H, v)] - base) / np.abs(base))
            record(f"Conv{nm}{tag}", rel, fmt="{:.1e}", desc=f"relative change, {v} refinement, H = {H}")
            print(tag, H, v, rel, base)
        Nr, K, rho = solver.ring_rule(H)
        record(f"ConvNr{tag}", Nr, fmt="{:.0f}", desc=f"source rings at H = {H}")
        record(f"ConvK{tag}", K, fmt="{:.0f}", desc=f"points per ring at H = {H}")
        record(f"ConvNt{tag}", solver.thermal_N(H, KA), fmt="{:.0f}", desc=f"thermal multipoles at H = {H}")
        record(f"ConvNq{tag}", solver.quadrature_N(H), fmt="{:.0f}", desc=f"Gauss nodes at H = {H}")
    record("NqLow", solver.quadrature_N(1e6), fmt="{:.0f}", desc="smallest number of Gauss nodes (far from the wall)")
