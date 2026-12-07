"""Boundary-collocation solver: thermophoresis of an axisymmetric spheroid in a Brinkman medium.

Dimensionless variables (Sec. 2 of the paper):
  lengths by the polar semi-axis b; T - T0 by E_inf b; velocities by U_c = C_s nu E_inf / T0;
  stresses by mu_eff U_c / b.  The spheroid is r = R(theta) with equatorial semi-axis chi = 1 + eps.
Temperature (odd Legendre modes):
  T_m = r P_1 + sum a_n r^{-n-1} P_n,      T_p = sum b_n r^n P_n.
Lab-frame stream function (even Gegenbauer modes), u_r = -(1/(r^2 sin)) psi_theta, u_theta = (1/(r sin)) psi_r:
  psi = sum [A_n r^{1-n} + B_n S_n(r)] G_n(zeta),
  S_n(r) = sqrt(r) K_{n-1/2}(alpha r) / K_{n-1/2}(alpha)   (alpha > 0),   S_n = r^{3-n}   (alpha = 0).
Boundary conditions on r = R(theta) (n outward normal, s = -n_theta e_r + n_r e_theta):
  T_m - T_p = Ct n.grad T_m,    n.grad T_m = k n.grad T_p,
  (q - U e_z).n = 0,
  (q - U e_z).s = s.grad T_m + Ch s.(grad grad T_m).n + Cm n.Pi.s .
Force on the particle: F = alpha^2 (U V_p + 2 pi A_2)  (alpha > 0),  F = 4 pi B_2  (alpha = 0).
The returned velocity is U* = -U (positive = towards the cold side).
"""
from __future__ import annotations

import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):   # small dense systems: one thread
    os.environ.setdefault(_v, "1")

import numpy as np
from numpy.polynomial import legendre as npleg
from scipy.special import kve

# ----------------------------------------------------------------------------- special functions

_LEG = {}


def _leg_table(z, nmax):
    key = (z.tobytes(), nmax)
    if key not in _LEG:
        if len(_LEG) > 64:
            _LEG.clear()
        P = np.zeros((nmax + 2, z.size)); dP = np.zeros_like(P); d2P = np.zeros_like(P)
        P[0] = 1.0; P[1] = z; dP[1] = 1.0
        for n in range(1, nmax + 1):
            P[n + 1] = ((2 * n + 1) * z * P[n] - n * P[n - 1]) / (n + 1)
            dP[n + 1] = dP[n - 1] + (2 * n + 1) * P[n]
            d2P[n + 1] = d2P[n - 1] + (2 * n + 1) * dP[n]
        _LEG[key] = (P, dP, d2P)
    return _LEG[key]


def legP(n, z):
    """Legendre P_n(z) with its first and second derivatives (three-term recurrence, cached per z)."""
    z = np.ascontiguousarray(z, dtype=float)
    P, dP, d2P = _leg_table(z, max(n, 90))
    return P[n], dP[n], d2P[n]


def gegG(n, z):
    """Gegenbauer G_n(z) = (P_{n-2} - P_n)/(2n-1) (n >= 2), with G_n' = -P_{n-1}, G_n'' = -P_{n-1}'."""
    pa = legP(n - 2, z)[0]; pb = legP(n, z)[0]
    Pm, dPm, _ = legP(n - 1, z)
    return (pa - pb) / (2 * n - 1), -Pm, -dPm


def _logK_and_ratio(nu, z):
    """log K_nu(z) and K_{nu-1}(z)/K_nu(z) for half-integer nu >= 3/2, by the stable upward recurrence of
    rho_nu = K_nu/K_{nu-1}: rho_{3/2} = 1 + 1/z, rho_{m+1} = 1/rho_m + 2m/z (no overflow for small z)."""
    logK = 0.5 * np.log(np.pi / (2 * z)) - z          # K_{1/2}
    rho = 1.0 + 1.0 / z                               # K_{3/2}/K_{1/2}
    logK = logK + np.log(rho)
    m = 1.5
    while m < nu - 1e-9:
        rho = 1.0 / rho + 2 * m / z
        logK = logK + np.log(rho)
        m += 1.0
    return logK, 1.0 / rho


def radial_K(n, r, alpha):
    """S_n(r) = sqrt(r) K_{n-1/2}(alpha r)/K_{n-1/2}(alpha) and its first two r-derivatives."""
    nu = n - 0.5
    z = alpha * r
    lk, inv_rho = _logK_and_ratio(nu, z)
    lk1, _ = _logK_and_ratio(nu, np.float64(alpha))
    kr = np.exp(lk - lk1)
    dlog = -inv_rho - nu / z                           # K'_nu(z)/K_nu(z)
    d2 = ((z ** 2 + nu ** 2) - z * dlog) / z ** 2      # K''_nu(z)/K_nu(z), Bessel equation
    sr = np.sqrt(r)
    S = sr * kr
    dS = kr * (0.5 / sr + sr * alpha * dlog)
    d2S = kr * (-0.25 * r ** -1.5 + alpha / sr * dlog + sr * alpha ** 2 * d2)
    return S, dS, d2S


def radial_pow(m, r):
    return r ** m, m * r ** (m - 1), m * (m - 1) * r ** (m - 2)


# ----------------------------------------------------------------------------- geometry

def surface(theta, chi):
    """Exact spheroid x^2/chi^2 + z^2 = 1 (polar semi-axis 1, equatorial chi): R, n_r, n_theta."""
    s, c = np.sin(theta), np.cos(theta)
    q = s ** 2 / chi ** 2 + c ** 2
    R = 1.0 / np.sqrt(q)
    dR = -0.5 * q ** -1.5 * (2 * s * c / chi ** 2 - 2 * s * c)
    nr_u, nt_u = 1.0, -dR / R
    nn = np.sqrt(nr_u ** 2 + nt_u ** 2)
    return R, nr_u / nn, nt_u / nn


def volume(chi):
    return 4.0 * np.pi / 3.0 * chi ** 2


# ----------------------------------------------------------------------------- solver

def _thermal(theta, chi, k, Ct, N):
    """Least-squares collocation of the thermal problem. Returns (a, b, mode list)."""
    R, nr, nt = surface(theta, chi)
    z, s = np.cos(theta), np.sin(theta)
    modes = [2 * j + 1 for j in range(N)]
    M = len(theta)
    A = np.zeros((2 * M, 2 * N)); rhs = np.zeros(2 * M)
    # far-field part r P1 = r z
    Tinf, Tinf_r, Tinf_t = R * z, z, -R * s
    ndT_inf = nr * Tinf_r + nt * Tinf_t / R
    rhs[:M] = -(Tinf - Ct * ndT_inf)
    rhs[M:] = -ndT_inf
    for j, n in enumerate(modes):
        P, dP, _ = legP(n, z)
        # outer mode r^{-n-1} P_n
        f, fr = R ** (-n - 1), (-n - 1) * R ** (-n - 2)
        T, Tr, Tt = f * P, fr * P, -s * f * dP
        ndT = nr * Tr + nt * Tt / R
        A[:M, j] = T - Ct * ndT
        A[M:, j] = ndT
        # inner mode r^n P_n
        g, gr = R ** n, n * R ** (n - 1)
        Ti, Tir, Tit = g * P, gr * P, -s * g * dP
        ndTi = nr * Tir + nt * Tit / R
        A[:M, N + j] = -Ti
        A[M:, N + j] = -k * ndTi
    scale = np.linalg.norm(A, axis=0); scale[scale == 0] = 1.0
    x = np.linalg.lstsq(A / scale, rhs, rcond=None)[0] / scale
    return x[:N], x[N:], modes


def _Tm_derivs(theta, R, a, modes):
    """T_m and its r/theta derivatives on the surface: T, T_r, T_t, T_rr, T_rt, T_tt."""
    z, s = np.cos(theta), np.sin(theta)
    out = np.zeros((6, len(theta)))
    # r P1: T = r z
    out += np.array([R * z, z, -R * s, 0 * R, -s, -R * z])
    for an, n in zip(a, modes):
        P, dP, d2P = legP(n, z)
        f = R ** (-n - 1); fr = (-n - 1) * R ** (-n - 2); frr = (-n - 1) * (-n - 2) * R ** (-n - 3)
        Pt = -s * dP                      # dP/dtheta
        Ptt = s ** 2 * d2P - z * dP       # d2P/dtheta2
        out += an * np.array([f * P, fr * P, f * Pt, frr * P, fr * Pt, f * Ptt])
    return out


def _flow_columns(theta, R, nr, nt, n, alpha, kind, Cm):
    """Normal and tangential surface values of one stream-function mode (unit coefficient)."""
    z, s = np.cos(theta), np.sin(theta)
    G, dG, d2G = gegG(n, z)
    if kind == "A":
        f, f1, f2 = radial_pow(1 - n, R)
    elif alpha > 0:
        f, f1, f2 = radial_K(n, R, alpha)
    else:
        f, f1, f2 = radial_pow(3 - n, R)
    # psi = f(r) G(zeta);  u_r = f G'/r^2 ,  u_t = f' G /(r s)
    ur = f * dG / R ** 2
    ut = f1 * G / (R * s)
    ur_r = (f1 / R ** 2 - 2 * f / R ** 3) * dG
    ur_t = -s * f * d2G / R ** 2
    ut_t = f1 / R * (-dG - G * z / s ** 2)
    r_d_ut_over_r = (f2 / R - 2 * f1 / R ** 2) * G / s
    err = ur_r
    ett = ut_t / R + ur / R
    ert = 0.5 * (r_d_ut_over_r + ur_t / R)
    sr, st = -nt, nr
    tau_ns = nr * sr * 2 * err + (nr * st + nt * sr) * 2 * ert + nt * st * 2 * ett
    normal = ur * nr + ut * nt
    tang = ur * sr + ut * st - Cm * tau_ns
    return normal, tang


def solve(chi, alpha, k=0.0, Ct=0.0, Cm=0.0, Ch=0.0, N=12, M=None, full=False):
    """Thermophoretic velocity U* of the spheroid with aspect ratio chi = (equatorial)/(polar semi-axis)."""
    Ch = -Ch  # Ch* in the convention of Chang & Keh / Faltas & Ragab (2019): the internal equations use -Ch*
    M = M or 3 * N
    theta = (np.arange(M) + 0.5) * (np.pi / 2) / M
    R, nr, nt = surface(theta, chi)
    z, s = np.cos(theta), np.sin(theta)
    a, b, tmodes = _thermal(theta, chi, k, Ct, N)
    T, Tr, Tt, Trr, Trt, Ttt = _Tm_derivs(theta, R, a, tmodes)
    sr, st = -nt, nr
    sgradT = sr * Tr + st * Tt / R
    H_rr, H_rt, H_tt = Trr, Trt / R - Tt / R ** 2, Ttt / R ** 2 + Tr / R
    sHn = sr * nr * H_rr + (sr * nt + st * nr) * H_rt + st * nt * H_tt
    slip = sgradT + Ch * sHn
    fmodes = [2 * j + 2 for j in range(N)]
    cols = []
    for n in fmodes:
        for kind in ("A", "B"):
            cols.append(_flow_columns(theta, R, nr, nt, n, alpha, kind, Cm))
    Amat = np.zeros((2 * M, 2 * N))
    for j, (nc, tc) in enumerate(cols):
        Amat[:M, j] = nc; Amat[M:, j] = tc
    scale = np.linalg.norm(Amat, axis=0); scale[scale == 0] = 1.0
    ezr, ezt = z, -s
    # problem U (U = 1, no thermal forcing): q.n = n.e_z ; q.s - Cm tau = s.e_z
    rhsU = np.concatenate([nr * ezr + nt * ezt, sr * ezr + st * ezt])
    rhsT = np.concatenate([np.zeros(M), slip])
    X = np.linalg.lstsq(Amat / scale, np.column_stack([rhsU, rhsT]), rcond=None)[0] / scale[:, None]
    A2U, B2U, A2T, B2T = X[0, 0], X[1, 0], X[0, 1], X[1, 1]
    if alpha > 0:
        FU = alpha ** 2 * (volume(chi) + 2 * np.pi * A2U)
        FT = alpha ** 2 * (2 * np.pi * A2T)
    else:
        FU, FT = 4 * np.pi * B2U, 4 * np.pi * B2T
    U = -FT / FU
    if not full:
        return -U
    coef = X[:, 0] * U + X[:, 1]
    return dict(U=-U, FU=FU, a=a, b=b, tmodes=tmodes, coef=coef, fmodes=fmodes,
                resid_T=None, theta=theta)


def _mode_stress(theta, R, n, alpha, kind):
    """Velocity, strain-rate components and pressure (alpha > 0) of one stream-function mode."""
    z, s = np.cos(theta), np.sin(theta)
    G, dG, d2G = gegG(n, z)
    if kind == "A":
        f, f1, f2 = radial_pow(1 - n, R)
    else:
        f, f1, f2 = radial_K(n, R, alpha)
    ur = f * dG / R ** 2
    ut = f1 * G / (R * s)
    ur_r = (f1 / R ** 2 - 2 * f / R ** 3) * dG
    ur_t = -s * f * d2G / R ** 2
    ut_t = f1 / R * (-dG - G * z / s ** 2)
    err = ur_r
    ett = ut_t / R + ur / R
    ert = 0.5 * ((f2 / R - 2 * f1 / R ** 2) * G / s + ur_t / R)
    epp = ur / R + ut * z / (R * s)
    # pressure p = -alpha^2 phi, phi = A_n r^{-n} P_{n-1} / n for the potential (A) modes, 0 for Brinkman modes
    p = -alpha ** 2 * R ** (-n) * legP(n - 1, z)[0] / n if kind == "A" else 0 * R
    return err, ett, ert, epp, p


def direct_force(chi, alpha, coef, N, nq=400):
    """F_z by integrating the traction over the exact spheroid (independent check of the force formula)."""
    x, w = np.polynomial.legendre.leggauss(nq)
    theta = 0.5 * np.pi * (x + 1); w = w * 0.5 * np.pi
    s, c = np.sin(theta), np.cos(theta)
    R, nr, nt = surface(theta, chi)
    q = s ** 2 / chi ** 2 + c ** 2
    dR = -0.5 * q ** -1.5 * (2 * s * c / chi ** 2 - 2 * s * c)
    dS = 2 * np.pi * R * s * np.sqrt(R ** 2 + dR ** 2)
    Srr = Stt = Srt = 0
    j = 0
    for n in [2 * i + 2 for i in range(N)]:
        for kind in ("A", "B"):
            err, ett, ert, epp, p = _mode_stress(theta, R, n, alpha, kind)
            Srr = Srr + coef[j] * (-p + 2 * err)
            Stt = Stt + coef[j] * (-p + 2 * ett)
            Srt = Srt + coef[j] * 2 * ert
            j += 1
    tr = Srr * nr + Srt * nt
    tt = Srt * nr + Stt * nt
    return np.sum(w * dS * (tr * c - tt * s))


def stream_function(r, theta, chi, alpha, coef, N):
    """Lab-frame stream function psi(r, theta) of a solution (coef from solve(..., full=True))."""
    z = np.cos(theta)
    psi = np.zeros(np.broadcast(r, theta).shape)
    j = 0
    for n in [2 * i + 2 for i in range(N)]:
        G = gegG(n, z.ravel())[0].reshape(z.shape)
        psi = psi + coef[j] * r ** (1 - n) * G
        if alpha > 0:
            S = radial_K(n, r.ravel(), alpha)[0].reshape(r.shape)
        else:
            S = r ** (3 - n)
        psi = psi + coef[j + 1] * S * G
        j += 2
    return psi
