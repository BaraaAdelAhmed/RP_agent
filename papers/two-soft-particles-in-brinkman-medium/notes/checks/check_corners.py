"""Corner cases of the figure parameter ranges: convergence in N, Method 1 vs 2, max BC residual (relative)."""
import sys, time; sys.path.insert(0, 'figures'); sys.path.insert(0, 'notes/checks')
import numpy as np
import soft_pair as S
from check_residuals import residuals
sj = dict(a1=1/(1+1e-6), b2=1.0, a2=1/(1+1e-6), al1=1.0, al2=1.0, al3=1e-4, lam1=0, lam2=0, xi=0.0, gamma=0.0)
print("Table 2 co :", " ".join("%.4f" % S.W(d, Ur=1, **sj) for d in [0.1,0.3,0.5,0.7,0.9]), " (0.9304 0.8198 0.7423 0.6913 0.6578)")
print("Table 2 cnt:", " ".join("%.4f" % S.W(d, Ur=-1, **sj) for d in [0.1,0.3,0.5,0.7,0.9]), " (1.0809 1.2877 1.5965 2.1706 4.3326)")
cases = [("a1=0.05", 0.8, dict(a1=0.05, b2=1.0, a2=0.5, al1=2, al2=5, al3=5, lam1=1, lam2=1, xi=0.5, Ur=-1)),
         ("a1=0.98 clear", 0.8, dict(a1=0.98, b2=1.0, a2=0.5, al1=2, al2=5, al3=1e-4, lam1=1, lam2=1, xi=-0.5, Ur=1)),
         ("b2=0.01", 0.5, dict(a1=0.5, b2=0.01, a2=0.005, al1=5, al2=5, al3=0.1, lam1=1, lam2=1, xi=0.5, Ur=1)),
         ("b2=100", 0.5, dict(a1=0.5, b2=100., a2=50., al1=5, al2=5, al3=10, lam1=1, lam2=1, xi=0.5, Ur=-1)),
         ("perfect slip", 0.995, dict(a1=0.5, b2=2.0, a2=1.0, al1=1, al2=5, al3=5, lam1=1e8, lam2=1, xi=-0.3, Ur=-1)),
         ("eta=100", 0.8, dict(a1=0.5, b2=2.0, a2=1.0, al1=2, al2=5, al3=5, lam1=1, lam2=1, xi=0.5, Ur=1, phi1=0.8/100)),
         ("alpha3=100", 0.9, dict(a1=0.5, b2=1.0, a2=0.5, al1=5, al2=5, al3=100, lam1=1, lam2=1, xi=0.3, Ur=-1)),
         ("table4 d=.8", 0.8, dict(a1=0.5, b2=2.0, a2=1.0, al1=10, al2=5, al3=1, lam1=1, lam2=1, xi=-0.1, Ur=1))]
for lab, d, kw in cases:
    P = S.Params(**kw); t = time.time(); out = []
    for N in [32, 48, 64]:
        F2, F1, x = S.solve_pair(P, d, N=N); out.append(F2/S.F_isolated(P))
    print(f"{lab:14s} W(N=32,48,64)=", " ".join("%.6f" % w for w in out), f" M1/M2={F1/F2:.7f} {time.time()-t:.1f}s")
