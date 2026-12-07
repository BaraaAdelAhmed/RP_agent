"""Table 2 (convergence of the collocation with N) -> tables/convergence.tex; records the convergence numbers."""
import os; [os.environ.setdefault(v, "1") for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]  # noqa: E702
import numpy as np

from common import DEFAULT, ROOT
from solver import solve
from rp_agent.numbers import record

NS = (8, 16, 24, 32, 40, 48)
CASES = [(2.0, 0.6), (2.0, 1.25), (2.0, 1.6), (20.0, 0.6), (20.0, 1.25), (20.0, 1.6)]

rows = []
vals = {}
for N in NS:
    v = [solve(chi, al, DEFAULT["k"], DEFAULT["Ct"], DEFAULT["Cm"], DEFAULT["Ch"], N=N) for al, chi in CASES]
    vals[N] = v
    rows.append(f"{N} & " + " & ".join(f"{x:.7f}" for x in v) + r" \\")
out = ROOT / "tables"
out.mkdir(exist_ok=True)
(out / "convergence.tex").write_text("\n".join(rows) + "\n")
dev = max(abs(a - b) / abs(b) for a, b in zip(vals[40], vals[48]))
record("ConvRelDev", dev, fmt="{:.1e}", desc="max relative change of U* between N=40 and N=48 (Table 2)")
print("\n".join(rows)); print("max rel change N=40 vs 48:", dev)
