"""Recompute selected points of the alpha3 and xi figures with the independent solver (moving-matrix model)."""
import sys; sys.path.insert(0, 'notes/checks')
import soft_pair_solver as S
print("Fig xi: delta=0.6, b2=2, sigma=2, alpha2=5, lam=1, alpha3=5;  W(U_r=1) at xi=-0.6,0,0.6")
for al1 in [1, 5, 20]:
    vals = [S.W(0.6, 1, a1=0.5, a2=1.0, b2=2.0, al1=al1, al2=5, al3=5, lam1=1, lam2=1, xi=x, N=28) for x in [-0.6, 0, 0.6]]
    print(f"  alpha1={al1:2}:", " ".join("%.4f" % v for v in vals))
print("Fig alpha3: delta=0.9, b2=1, sigma=2, alpha1=alpha2=5, lam=1;  W(U_r=1) for xi=-0.3,0,0.3")
for al3 in [0.01, 1, 2.5, 5, 10, 30, 100]:
    vals = [S.W(0.9, 1, a1=0.5, a2=0.5, b2=1.0, al1=5, al2=5, al3=al3, lam1=1, lam2=1, xi=x, N=36) for x in [-0.3, 0, 0.3]]
    print(f"  alpha3={al3:6}:", " ".join("%.4f" % v for v in vals))
