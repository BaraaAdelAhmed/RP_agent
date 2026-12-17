"""Pipeline step 6: benchmark values of the mobility functions (Table 6 of the paper).

PSL (kappa = 5.7), ka = 0.2, Kn = 0.03, beta = 1, slip coefficients of solver.COEF, at five heights. Each value is
recorded with the digits that the convergence study (Table 3) supports.
"""
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    __import__("os").environ.setdefault(_v, "1")
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solver
from rp_agent.numbers import record

KA, KAPPA, KN = 0.2, 5.7, 0.03
HEIGHTS = {"A": 1.1, "B": 1.5, "C": 2.0, "D": 3.0, "E": 5.0}

for tag, H in HEIGHTS.items():
    r = solver.mobility(KA, H, KAPPA, KN)
    M = solver.settling_mobility(H, KN)
    record(f"BenchFx{tag}", r["fx"], fmt="{:.5f}", desc=f"benchmark f_x, PSL, ka = 0.2, Kn = 0.03, H = {H}")
    record(f"BenchFz{tag}", r["fz"], fmt="{:.5f}", desc=f"benchmark f_z, PSL, ka = 0.2, Kn = 0.03, H = {H}")
    record(f"BenchFO{tag}", r["fO"], fmt="{:.5f}", desc=f"benchmark f_Omega, PSL, ka = 0.2, Kn = 0.03, H = {H}")
    record(f"BenchM{tag}", M, fmt="{:.5f}", desc=f"benchmark settling mobility M, Kn = 0.03, H = {H}")
    print(H, r["fx"], r["fz"], r["fO"], M)
