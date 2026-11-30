import numpy as np, sys
sys.path.insert(0, 'notes/checks')
import soft_pair_solver as S
print("Stimson-Jeffery limit (thin shells b/a=1+1e-6, no slip, xi=0, alpha3=1e-4, phi=1): author 0.9304 0.7423 0.6578 / 1.0809 1.5965 4.3326")
kw = dict(a1=1/(1+1e-6), a2=1/(1+1e-6), b2=1.0, al1=1.0, al2=1.0, al3=1e-4, lam1=0, lam2=0, xi=0.0, phi=[1, 1, 1])
print("  co:", " ".join("%.4f" % S.W(d, 1, N=30, **kw) for d in [0.1, 0.5, 0.9]),
      " counter:", " ".join("%.4f" % S.W(d, -1, N=30, **kw) for d in [0.1, 0.5, 0.9]))
base = dict(a1=0.5, a2=1.0, b2=2.0, al1=10, al2=5, al3=1, lam1=1, lam2=1)
print("Table-4 case, sensitivity to xi (author xi=-0.1: 0.838294 at delta=0.6, 0.699489 at 0.8)")
for xi in [-0.2, -0.1, 0.0, 0.1]:
    print(f"  xi={xi:+.1f}:", " ".join("%.6f" % S.W(d, 1, N=32, xi=xi, **base) for d in [0.6, 0.8]))
