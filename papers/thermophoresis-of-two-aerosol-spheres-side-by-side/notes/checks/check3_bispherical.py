"""Independent check of the temperature solver: exact bispherical-coordinate solution for two equal perfectly
conducting spheres (k* -> infinity, no jump, T = 0 on both by the x -> -x antisymmetry) in the transverse field
T_inf = -x, compared with the two-frame collocation solution at exterior points.
Bispherical (eta, mu, phi): z' = c sinh(eta)/(cosh eta - cos mu), rho = c sin(mu)/(cosh eta - cos mu), with
z' measured from the mid-plane, spheres at eta = +-eta0, cosh(eta0) = d/(2a), c = a sinh(eta0).
x = c cos(phi) sqrt(h) * 2 sqrt(2) sum_n e^{-(n+1/2)|eta|} P_n^1(cos mu),  h = cosh eta - cos mu  (generating function),
T = -x + sqrt(h) cos(phi) sum_n C_n cosh((n+1/2) eta) P_n^1(cos mu),  C_n = 2 sqrt(2) c e^{-(n+1/2)eta0}/cosh((n+1/2)eta0)."""
import sys; sys.path.insert(0, '../../figures')
import numpy as np
from scipy.special import lpmv
import tp_pair as tp

def T_exact(X, d, a=1.0, nmax=200):
    eta0 = np.arccosh(d / (2 * a)); c = a * np.sinh(eta0)
    x, y, z = X[:, 0], X[:, 1], X[:, 2] - d / 2
    rho = np.hypot(x, y); phi = np.arctan2(y, x)
    # inverse bispherical map
    eta = 0.5 * np.log(((z + c)**2 + rho**2) / ((z - c)**2 + rho**2))
    mu = np.arctan2(2 * c * rho, rho**2 + z**2 - c**2)
    h = np.cosh(eta) - np.cos(mu)
    s = np.zeros_like(x)
    for n in range(nmax):
        Pn1 = -lpmv(1, n, np.cos(mu))       # remove the Condon-Shortley phase: P_n^1 = sin(mu) P_n'
        Cn = 2 * np.sqrt(2) * c * np.exp(-(n + 0.5) * eta0) / np.cosh((n + 0.5) * eta0)
        s += Cn * np.cosh((n + 0.5) * eta) * Pn1
    return -x + np.sqrt(h) * np.cos(phi) * s

# sanity: the exact field vanishes on the spheres
for d in (2.2, 2.05, 3.0):
    th = np.linspace(0.1, 3.0, 5)
    S = np.stack([np.sin(th) * np.cos(0.3), np.sin(th) * np.sin(0.3), np.cos(th)], 1)
    print(f'd={d}: max |T_exact| on sphere 1 = {np.abs(T_exact(S, d)).max():.1e}')
    p = tp.Pair(d=d, k=(1e9, 1e9), Kn=0.0, N=80 if d > 2.1 else 140, cluster=1.0 if d < 2.1 else 0.0)
    pts = np.array([[0.5, 0.0, d / 2], [1.3, 0.4, 0.2], [0.0, 1.2, -0.5], [2.0, 0.0, d + 0.3], [0.2, 0.1, d / 2]])
    T_col, _, _ = p.temp_fields(pts); Te = T_exact(pts, d)
    print('   points  exact          collocation     rel.diff')
    for P, a, b in zip(pts, Te, T_col):
        print(f'   {P}  {a:+.10f}  {b:+.10f}  {abs(a-b)/abs(a):.1e}')
