"""Independent large-alpha check: leading-order Darcy drag of the porous hemisphere.

For alpha -> infinity the porous medium is a Darcy medium, grad p = -lam*alpha^2 u, and the clear liquid
imposes p = 0 on the interface z = 0 at leading order (clear-side stresses are O(1), porous pressure O(alpha^2)).
The pressure is harmonic in z > 0, with -dp/dn = lam*alpha^2 U.n on the hemisphere. An odd reflection in z
gives a full sphere whose lower half moves with the mirror velocity. The coefficients in units of lam*alpha^2:
  normal:   the full-sphere dipole is already odd in z      -> K_n^t/(lam a^2) = (2pi/3)/2 = pi/3
  parallel: Neumann data sign(mu) sqrt(1-mu^2) cos(phi)     -> computed below by a Legendre series
f = K/(6 pi) is reported, to compare with the extrapolated f/(lam alpha^2) from the solver.
"""
import numpy as np
from math import factorial
from scipy.special import lpmv
from scipy.integrate import quad

def P(l, mu):            # associated Legendre P_l^1 without the Condon-Shortley phase
    return -lpmv(1, l, mu)

def coeffs(g, L):
    out = {}
    for l in range(1, L + 1):
        norm = 2.0 / (2 * l + 1) * factorial(l + 1) / factorial(l - 1)
        out[l] = quad(lambda m: g(m) * P(l, m), -1, 1, limit=400, points=[0])[0] / norm
    return out

def drag(g, L=120):
    # -dp/dr = g(mu) cos(phi) on r=1 (units lam*alpha^2*U); p = sum A_l r^-(l+1) P_l^1 cos(phi); A_l = g_l/(l+1)
    gl = coeffs(g, L)
    A = {l: gl[l] / (l + 1) for l in gl}
    # force on upper hemisphere: F_x = -int p sin(theta) cos(phi) dS, K = -F_x
    pint = lambda m: sum(A[l] * P(l, m) for l in A) * np.sqrt(1 - m * m)
    return np.pi * quad(pint, 0, 1, limit=400)[0]

if __name__ == "__main__":
    full = drag(lambda m: np.sqrt(1 - m * m), L=4)
    par = [drag(lambda m: np.sign(m) * np.sqrt(1 - m * m), L=L) for L in (40, 80, 120)]
    print(f"check full-sphere dipole on the upper half: K/(lam a^2) = {full:.6f}  (pi/3 = {np.pi/3:.6f})")
    print("parallel, truncation L=40,80,120:", [f"{x:.6f}" for x in par])
    print(f"f_n/(lam alpha^2) -> {np.pi/3/(6*np.pi):.5f}   f_p/(lam alpha^2) -> {par[-1]/(6*np.pi):.5f}")
