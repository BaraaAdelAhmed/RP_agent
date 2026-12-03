"""Closed-form limits used to check the collocation results (independent of the co-author's solver).

All lengths in units of a1, viscosity eta = 1.
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import j0, j1


def basset_f(beta_a):
    """Basset factor f = (beta a + 2 eta)/(beta a + 3 eta); beta_a = inf gives 1."""
    if np.isinf(beta_a):
        return 1.0
    return (beta_a + 2.0) / (beta_a + 3.0)


def brenner(z0_over_a, nmax=400):
    """Exact drag ratio F/(6 pi eta a U) for a no-slip sphere moving normal to a no-slip wall (Brenner 1961)."""
    al = np.arccosh(z0_over_a)
    s = 0.0
    for n in range(1, nmax + 1):
        if (2 * n + 1) * al > 600:
            break
        num = 2 * np.sinh((2 * n + 1) * al) + (2 * n + 1) * np.sinh(2 * al)
        den = 4 * np.sinh((n + 0.5) * al) ** 2 - (2 * n + 1) ** 2 * np.sinh(al) ** 2
        s += n * (n + 1) / ((2 * n - 1) * (2 * n + 3)) * (num / den - 1)
    return 4.0 / 3.0 * np.sinh(al) * s


def cox_brenner(z0_over_a):
    d = z0_over_a - 1.0
    return 1 / d + 0.2 * np.log(1 / d) + 0.971


def point_force(a1_z0, spacing, a2_a1=1.0, beta1a=np.inf, beta2a=np.inf, U2_U1=1.0, wall="noslip"):
    """Point-force theory, Eq. (pf_F1): returns (F1/F1^0, F2/F2^0). spacing = (a1+a2)/d12."""
    a1, a2 = 1.0, a2_a1
    z0 = a1 / a1_z0
    d12 = (a1 + a2) / spacing
    h1, h2 = z0, z0 + d12
    f1, f2 = basset_f(beta1a), basset_f(beta2a)

    def br(z, h):
        return 2 / (z + h) + (4 * h * z / (z + h) ** 3 if wall == "noslip" else 0.0)

    F1 = 1 - 1.5 * a2 * f2 / d12 * U2_U1 + 0.75 * a1 * f1 * br(h1, h1) + 0.75 * a2 * f2 * U2_U1 * br(h1, h2)
    r = 1.0 / U2_U1
    F2 = 1 - 1.5 * a1 * f1 / d12 * r + 0.75 * a2 * f2 * br(h2, h2) + 0.75 * a1 * f1 * r * br(h2, h1)
    return F1, F2


def g_flux(h, ls, lw):
    """Slip flux factor g(h), Eq. (lub_flux)."""
    if np.isinf(lw) and np.isinf(ls):
        raise ValueError("both surfaces perfectly slipping")
    if np.isinf(lw):
        return 4 + 12 * ls / h
    if np.isinf(ls):
        return 4 + 12 * lw / h
    return (h * h + 4 * h * (ls + lw) + 12 * ls * lw) / (h * (h + ls + lw))


def fstar(delta, ls, lw):
    """f* = 2 delta int_delta^inf (h - delta)/(h^3 g(h)) dh, Eq. (lub_reynolds), integrated in t = ln(h/delta)."""
    def integrand(t):
        h = delta * np.exp(t)
        return (h - delta) / (h * h * g_flux(h, ls, lw))
    tmax = np.log(1e12 / delta)
    brk = [np.log(max(x, delta * 1.0001) / delta) for x in (ls, lw, 1.0) if np.isfinite(x) and x > 0]
    edges = sorted(set([0.0, tmax] + [b for b in brk if 0 < b < tmax]))
    tot = sum(quad(integrand, a, b, limit=500, epsabs=0, epsrel=1e-12)[0] for a, b in zip(edges[:-1], edges[1:]))
    return 2 * delta * tot


def reynolds_drag(delta, ls, lw):
    """F1/(6 pi eta a U) from the Reynolds equation with slip (a = 1)."""
    return fstar(delta, ls, lw) / delta


def slip_len(beta_a):
    return np.inf if beta_a == 0 else (0.0 if np.isinf(beta_a) else 1.0 / beta_a)


def extensional_rate(ls, lw):
    """d[F1/(6 pi eta a U)]/d ln(a/delta), Eq. (lub_extensional)."""
    return (1 / ls + 1 / lw) / 6 + 1 / 3.0


def hankel_B(n, rho, zeta):
    """s_n int k^(n-1) e^(k zeta) rho J1(k rho) dk, zeta < 0 (Eq. hankel_B)."""
    import math
    s = (-1) ** n / math.factorial(n)
    return s * rho * quad(lambda k: k ** (n - 1) * np.exp(k * zeta) * j1(k * rho), 0, np.inf, limit=400)[0]


def hankel_D(n, rho, zeta):
    import math
    s = (-1) ** n / math.factorial(n)
    f = lambda k: k ** (n - 3) * ((3 - n) * (n - 1) - (2 * n - 3) * k * zeta) * np.exp(k * zeta) * j1(k * rho)
    return s * rho * quad(f, 0, np.inf, limit=400)[0]


def gegenbauer(n, mu):
    from numpy.polynomial.legendre import legval
    P = lambda m: legval(mu, [0] * m + [1])
    return (P(n - 2) - P(n)) / (2 * n - 1)
