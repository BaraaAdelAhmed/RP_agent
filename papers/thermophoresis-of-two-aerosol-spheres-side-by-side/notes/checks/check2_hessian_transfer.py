"""Check that the tensor-rotation transfer of the Hessian of a frame-2 harmonic equals the direct chain-rule
derivatives on sphere 1: d/dr1[(1/r1) dT/dtheta1] and d/dr1[(1/(r1 sin th1)) dT/dphi] (finite differences)."""
import sys; sys.path.insert(0, '../../figures')
import numpy as np, tp_pair as tp
d, m = 2.3, 3
O2 = np.array([0, 0, d])
def Tfun(r1, th1, ph):
    X = np.array([[r1*np.sin(th1)*np.cos(ph), r1*np.sin(th1)*np.sin(ph), r1*np.cos(th1)]])
    r, th, p = tp.to_local(X, O2); F, _ = tp.legendre1(m, th)
    return (r[0]**(-m-1) * F[m-1, 0] * np.cos(p[0]))
p = tp.Pair(single=False, d=d, N=m)
worst = 0
for th1 in np.linspace(0.2, 2.9, 7):
    r1, ph, h = 1.0, 0.7, 1e-4
    g_t = lambda r: (Tfun(r, th1 + h, ph) - Tfun(r, th1 - h, ph)) / (2*h) / r
    g_p = lambda r: (Tfun(r, th1, ph + h) - Tfun(r, th1, ph - h)) / (2*h) / (r*np.sin(th1))
    fd_t = (g_t(r1 + h) - g_t(r1 - h)) / (2*h); fd_p = (g_p(r1 + h) - g_p(r1 - h)) / (2*h)
    X = np.array([[r1*np.sin(th1)*np.cos(ph), r1*np.sin(th1)*np.sin(ph), r1*np.cos(th1)]])
    _, _, H = p._eval_temp(1, X, 'ext')        # Cartesian Hessian of frame-2 basis (all n)
    er, et, ep = tp.sph_basis(np.array([th1]), np.array([ph]))
    Ht = er[0] @ H[m-1, 0] @ et[0]; Hp = er[0] @ H[m-1, 0] @ ep[0]
    worst = max(worst, abs(Ht - fd_t) / abs(fd_t), abs(Hp - fd_p) / abs(fd_p))
    print(f'th1={th1:.2f}: rtheta {Ht:+.8f} fd {fd_t:+.8f} | rphi {Hp:+.8f} fd {fd_p:+.8f}')
print('max relative difference', worst)
