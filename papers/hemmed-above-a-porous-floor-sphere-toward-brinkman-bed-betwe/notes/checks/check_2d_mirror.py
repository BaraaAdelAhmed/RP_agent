"""App. A, 2D reflection: as kappa -> 0 the Brinkman-bed reflection of a 2D Stokeslet tends to the rigid-plane one,
whose leading kappa^-1 term is the mirror Stokeslet (force -f at the image point). So reflection minus mirror is
regular at kappa = 0. Test: ratio of the reflected amplitudes (Psi, F) for the bed and for a rigid plane, for a
2D Stokeslet at height s (vertical and horizontal force), as kappa -> 0."""
import numpy as np
def solve(k, a, g, b, l0, w0, w0p, p0, l0p):
    lam = np.sqrt(k*k + a*a/g); S = b*a; i = 1j
    M = np.array([[0, i*k, -i*k, -i*k*lam], [-1, -k, -k, -k*k], [2*k, 2*k*k, -(a*a + 2*g*k*k), -2*g*lam*k*k],
                  [0, -2*i*k*k, -2*i*g*k*k - i*S*k, -i*g*k*(lam*lam + k*k) - i*S*k*lam]])
    return np.linalg.solve(M, -np.array([l0, w0, 2*w0p - p0, l0p + i*k*w0]))[:2]
def rigid(k, l0, w0):
    F = -l0/(1j*k); return np.array([w0 - k*F, F])
s = 1.0
for name, (lc, wc) in {'vertical force': ((-1j*s), (1/1 + s)), 'horizontal force': ((-1j/1 - 1j*s), (-s))}.items():
    for a in (1.0, 10.0):
        out = []
        for k in (1e-2, 1e-3, 1e-4, 1e-5):
            E = np.exp(-k*s)/k                         # 2D Stokeslet spectrum ~ kappa^-1 below the source
            l0, w0 = lc*E*k**0, wc*E                   # generic order-1/kappa incident values (G^z / G^d-like)
            l0p, w0p, p0 = k*l0, k*w0, -2*k*E
            B = solve(k, a, 1.0, 0.5, l0, w0, w0p, p0, l0p); Rg = rigid(k, l0, w0)
            out.append(np.max(np.abs(B - Rg))/np.max(np.abs(Rg)))
        print(f"{name}, alpha={a}: |bed - rigid|/|rigid| at kappa=1e-2..1e-5:", ' '.join(f"{v:.1e}" for v in out))
