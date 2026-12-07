"""Method II: bipolar-coordinate representation of the exterior field, coupled exactly to the Brinkman bed.

In bipolar coordinates (xi, eta) with foci at z = +-c, c = sqrt(h^2 - 1), the harmonics singular only at the
inner (upper) focus satisfy the Hankel identity (checked by bipolar_harmonic / test_laguerre_identity)

    (cosh xi - mu)^{1/2} e^{(n+1/2) xi} P_n^m(mu) e^{i m phi}
        = sqrt(2) (-2)^m c^{m+1} int_0^inf e^{-kc} L_{n-m}^{(2m)}(2kc) k^m J_m(k rho) e^{k z} dk e^{i m phi},

so for every n they are finite combinations of axial multipoles of orders 0..n at the inner focus, and the
bipolar exterior space of degree <= N equals the span of Stokes singular families (Stokeslet z-derivatives,
potential dipoles, rotlets) of order < N placed at the focus. Method II therefore expands the exterior flow
about the inner focus (which tends to the contact point as the gap closes, giving the geometric convergence of
the bipolar series), reflects every member exactly from the stress-jump plane in Fourier space, uses Lamb's
interior solution inside the drop, collocates at points uniform in the bipolar angle eta (clustered towards the
gap) and integrates the loads with an eta-quadrature. With a rigid wall it spans the same space as the classical
bipolar solutions (Brenner 1961; Goldman, Cox & Brenner 1967); bipolar_wall.py is an independent stream-function
version for normal motion used as a check.
"""
import numpy as np
from scipy.special import lpmv, eval_genlaguerre, jv
from method1 import coefficients as _coefficients, Drop


def focus(h):
    return np.sqrt(h * h - 1.0)


def coefficients(h, kappa, beta, alpha=10.0, eta_t=1.0, sigma=0.0, wall=None, N=24, **kw):
    """Same output as method1.coefficients, from the focus-centred (bipolar) representation. Collocation points
    are the union of a uniform-theta set (resolving the interior harmonics on the far side) and a uniform-eta set
    (resolving the gap); loads use an 80-point eta quadrature."""
    kw.setdefault('M', 2 * N)
    kw.setdefault('nth', 80)
    return _coefficients(h, kappa, beta, alpha, eta_t, sigma, wall, N=N, zs=focus(h), pts='mixed', **kw)


def bipolar_harmonic(n, m, rho, z, c):
    """Left side of the identity at (rho, z): (cosh xi - mu)^{1/2} e^{(n+1/2)xi} P_n^m(mu)."""
    Rp, Rm = np.hypot(rho, z - c), np.hypot(rho, z + c)
    xi = np.log(Rm / Rp)
    hh = c * np.sinh(xi) / z
    mu = np.cosh(xi) - hh
    return np.sqrt(hh) * np.exp((n + 0.5) * xi) * lpmv(m, n, mu)


def bipolar_harmonic_hankel(n, m, rho, z, c, kmax=None, nk=4000):
    """Right side of the identity by Gauss-Legendre quadrature (z < c)."""
    kmax = kmax or (60.0 + 4 * n) / (c - z)
    x, w = np.polynomial.legendre.leggauss(nk)
    k = 0.5 * kmax * (x + 1); w = 0.5 * kmax * w
    f = np.exp(-k * c) * eval_genlaguerre(n - m, 2 * m, 2 * k * c) * k**m * jv(m, k * rho) * np.exp(k * z)
    return np.sqrt(2) * (-2.0) ** m * c ** (m + 1) * np.sum(w * f)
