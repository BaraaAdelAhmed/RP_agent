"""Temperature around a sphere above an isothermal wall at T0 + A sin(kx) (Section 4.1 and Appendix A).

Lengths are scaled by the radius a, temperature disturbances by A; the sphere centre is the origin and the
wall is the plane z = -H.  The gas temperature is theta = Im[exp(i phi) Theta], with the complex field

    Theta = sum_{m,l} [alpha_lm r^l + b_lm r^-(l+1)] P_l^m(cos t) cos(m varphi)   near the sphere,

where alpha_lm collects the imposed field and the re-expanded wall images of the multipoles b_nm.
P_l^m is the associated Legendre function WITHOUT the Condon-Shortley phase.
"""
from __future__ import annotations

import numpy as np
from scipy import special


def plm(lmax: int, m: int, mu):
    """P_l^m(mu), l = 0..lmax (zero for l < m), without the Condon-Shortley phase. Shape (lmax+1,) + mu.shape."""
    mu = np.asarray(mu, dtype=float)
    out = np.zeros((lmax + 1,) + mu.shape)
    s = np.sqrt(np.clip(1.0 - mu**2, 0.0, None))
    if m > lmax:
        return out
    pmm = np.ones_like(mu)
    for j in range(1, m + 1):                       # P_m^m = (2m-1)!! s^m
        pmm = pmm * (2 * j - 1) * s
    out[m] = pmm
    if m + 1 <= lmax:
        out[m + 1] = (2 * m + 1) * mu * pmm
    for l in range(m + 2, lmax + 1):
        out[l] = ((2 * l - 1) * mu * out[l - 1] - (l + m - 1) * out[l - 2]) / (l - m)
    return out


def dplm_dtheta(lmax: int, m: int, theta):
    """d P_l^m(cos theta)/d theta, l = 0..lmax, from dP/dtheta = [l mu P_l^m - (l+m) P_{l-1}^m] / sin(theta)."""
    theta = np.asarray(theta, dtype=float)
    mu, s = np.cos(theta), np.sin(theta)
    P = plm(lmax, m, mu)
    d = np.zeros_like(P)
    for l in range(1, lmax + 1):
        d[l] = (l * mu * P[l] - (l + m) * P[l - 1]) / s
    if m == 0:
        d[0] = 0.0
    return d


def imposed_coefficients(N: int, m: int, ka: float, H: float):
    """E_lm, l = 0..N: exp(ka(ix - z)) exp(-ka H) = sum E_lm r^l P_l^m cos(m varphi), from Laplace's formula
    (mu - i s cos varphi)^n = P_n + 2 sum_m (-i)^m n!/(n+m)! P_n^m cos(m varphi)."""
    l = np.arange(N + 1)
    lg = l * np.log(ka) - special.gammaln(l + 1) - ka * H if ka > 0 else None
    E = np.zeros(N + 1, dtype=complex)
    for n in range(m, N + 1):
        base = (-1.0) ** n * np.exp(n * np.log(ka) - special.gammaln(n + 1) - ka * H)
        if m == 0:
            E[n] = base
        else:
            E[n] = base * 2.0 * (-1j) ** m * np.exp(special.gammaln(n + 1) - special.gammaln(n + m + 1))
    return E


def image_matrix(N: int, m: int, H: float, wall: str = "isothermal"):
    """M[l, n]: the wall image of r^-(n+1) P_n^m cos(m varphi), re-expanded about the centre, equals
    sum_l M[l, n] r^l P_l^m cos(m varphi).  The image sits at the mirror point z = -2H with sign
    -(-1)^(n+m) (isothermal wall; +(-1)^(n+m) for an insulated wall), and the axial translation theorem gives
    r'^-(n+1) P_n^m(mu') = sum_l (-1)^(l+m) (l+n)! / [(n-m)! (l+m)!] r^l / d^(l+n+1) P_l^m(mu),  d = 2H."""
    d = 2.0 * H
    M = np.zeros((N + 1, N + 1))
    sgn_wall = -1.0 if wall == "isothermal" else 1.0
    for n in range(m, N + 1):
        img = sgn_wall * (-1.0) ** (n + m)
        for l in range(m, N + 1):
            lg = special.gammaln(l + n + 1) - special.gammaln(n - m + 1) - special.gammaln(l + m + 1) \
                - (l + n + 1) * np.log(d)
            M[l, n] = img * (-1.0) ** (l + m) * np.exp(lg)
    return M


def reflection_ratio(l, kappa: float, Ct: float):
    """R_l = b_l / alpha_l for an isolated sphere (temperature jump Ct = C_t l/a, conductivity ratio kappa)."""
    l = np.asarray(l, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        R = l * (1.0 + kappa * Ct * l - kappa) / (kappa * l + (l + 1.0) + kappa * Ct * l * (l + 1.0))
    return np.where(l == 0, 0.0, R)


def solve_mode(m: int, ka: float, H: float, kappa: float, Ct: float, N: int = 60, wall: str = "isothermal"):
    """Galerkin (exact per harmonic) solution of the thermal problem for azimuthal mode m.
    Returns alpha (regular coefficients incl. images) and b (multipoles), complex arrays of length N+1."""
    E = imposed_coefficients(N, m, ka, H)
    M = image_matrix(N, m, H, wall)
    R = reflection_ratio(np.arange(N + 1), kappa, Ct)
    R[:m] = 0.0
    A = np.eye(N + 1) - R[:, None] * M
    b = np.linalg.solve(A, R * E)
    alpha = E + M @ b
    return alpha, b


def particle_coefficients(alpha, b, kappa):
    """Interior coefficients a_l from flux continuity kappa l a_l = l alpha_l - (l+1) b_l (l >= 1)."""
    l = np.arange(len(alpha))
    a = np.zeros_like(alpha)
    a[1:] = (l[1:] * alpha[1:] - (l[1:] + 1) * b[1:]) / (kappa * l[1:])
    return a


def surface_fields(m: int, alpha, b, theta):
    """Mode-m surface quantities at r = 1 (complex amplitudes):
    G_t, G_p: tangential gradient, coefficient of cos(m varphi) e_theta and sin(m varphi) e_varphi;
    H_t, H_p: radial derivative of the tangential gradient, same convention (the thermal-stress-slip field)."""
    N = len(alpha) - 1
    l = np.arange(N + 1)[:, None]
    P = plm(N, m, np.cos(theta))
    dP = dplm_dtheta(N, m, theta)
    s = np.sin(theta)
    g = (alpha + b)[:, None]
    h = ((l[:, 0] - 1) * alpha - (l[:, 0] + 2) * b)[:, None]
    G_t = np.sum(g * dP, axis=0)
    G_p = np.sum(g * (-m) * P, axis=0) / s
    H_t = np.sum(h * dP, axis=0)
    H_p = np.sum(h * (-m) * P, axis=0) / s
    return G_t, G_p, H_t, H_p


def gas_temperature(points, ka, H, kappa, Ct, N=60, mmax=None, wall="isothermal", phi=0.0):
    """Physical gas temperature theta at Cartesian points (relative to the centre), by direct summation of the
    imposed field, the multipoles and their exact images (used for tests and field plots)."""
    x, y, z = np.asarray(points, dtype=float).T
    r = np.sqrt(x**2 + y**2 + z**2)
    vp = np.arctan2(y, x)
    mu = z / r
    zi = z + 2.0 * H
    ri = np.sqrt(x**2 + y**2 + zi**2)
    mui = zi / ri
    Theta = np.exp(ka * (1j * x - z - H))
    mmax = N if mmax is None else mmax
    for m in range(0, mmax + 1):
        alpha, b = solve_mode(m, ka, H, kappa, Ct, N, wall)
        P = plm(N, m, mu)
        Pi = plm(N, m, mui)
        n = np.arange(N + 1)
        sgn_wall = -1.0 if wall == "isothermal" else 1.0
        img = sgn_wall * (-1.0) ** (n + m)
        Theta = Theta + np.cos(m * vp) * (np.sum(b[:, None] * P * r[None, :] ** (-(n[:, None] + 1)), axis=0)
                                          + np.sum((img * b)[:, None] * Pi * ri[None, :] ** (-(n[:, None] + 1)), axis=0))
    return np.imag(np.exp(1j * phi) * Theta)
