"""Accuracy checks quoted in Sec. 3.3: quadrature refinement, the kc -> infinity limit, thin coating = added jump."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):  # before numpy: one BLAS thread per process
    os.environ.setdefault(_v, "1")

import numpy as np
from scipy import integrate, special
import solver
from solver import solve, REF
from common import UNCOATED
from rp_agent.numbers import record

# 1. quadrature: halve every subinterval and use 24 Gauss-Legendre nodes
x24, w24 = np.polynomial.legendre.leggauss(24)
orig = solver.quadrature
dq = 0.0
for p in (REF, UNCOATED, dict(REF, ks=0.1, d=10.0, kc=0.01), dict(REF, ks=100.0, Ct=0.02, Cm=0.01)):
    base = solve(0.99, **p)
    solver.quadrature = lambda bs, N, d, refine=1.0: orig(bs, N, d, 2.0, x24, w24)
    fine = solve(0.99, **p)
    solver.quadrature = orig
    dq = max(dq, abs(fine - base))
record("QuadDiff", dq, "{:.0e}", "max change of U/U0 at a/b=0.99, subintervals halved and 24 nodes")

# 2. kc -> infinity reproduces the uncoated wall
dk = max(abs(solve(ab, **dict(REF, kc=1e6)) - solve(ab, **UNCOATED)) for ab in (0.5, 0.9, 0.99))
record("KcInfDiff", dk, "{:.0e}", "|U/U0(kc=1e6) - U/U0(uncoated)|, a/b = 0.5, 0.9, 0.99")

# 3. thin coating d=1e-3, kc=1e-2 (d/kc = 0.1) versus uncoated wall with Ctw 0.2 -> 0.3
dt = max(abs(solve(ab, **dict(REF, d=1e-3, kc=1e-2)) - solve(ab, **dict(UNCOATED, Ctw=0.3))) for ab in (0.8, 0.95))
record("ThinDiff", dt, "{:.1e}", "thin coating vs added jump, a/b = 0.8 and 0.95")
print(dq, dk, dt)
