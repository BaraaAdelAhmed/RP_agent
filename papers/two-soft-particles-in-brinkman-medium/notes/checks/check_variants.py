"""Which implementation reproduces the author's Table 4?  Variants of the neighbour-field treatment and xi scaling."""
import numpy as np, sys
sys.path.insert(0, 'notes/checks')
import soft_pair_solver as S
base = dict(a1=0.5, a2=1.0, b2=2.0, al1=10, al2=5, al3=1, lam1=1, lam2=1, xi=-0.1)
tgt = "author: 0.945791 0.838294 0.699489 ; 1.056373 1.192489 1.497079"
orig_rotate = S.rotate
def run(label):
    co = [S.W(d, 1, N=32, **base) for d in [0.4, 0.6, 0.8]]
    cn = [S.W(d, -1, N=32, **base) for d in [0.4, 0.6, 0.8]]
    print(f"{label:38s}", " ".join("%.6f" % v for v in co), ";", " ".join("%.6f" % v for v in cn))
print(" "*38, tgt)
run("full rotation (N=32)")
S.rotate = lambda F, c, s: np.array([c*F[0]+s*F[1], -s*F[0]+c*F[1], F[2], F[3]])
run("velocities rotated, stresses not")
S.rotate = lambda F, c, s: np.array([F[0], F[1], F[2], F[3]])
run("no rotation at all")
S.rotate = orig_rotate
for N in [16, 40]:
    co = [S.W(d, 1, N=N, **base) for d in [0.4, 0.6, 0.8]]
    print(f"full rotation N={N:<30}", " ".join("%.6f" % v for v in co))
