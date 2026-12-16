"""Independent reference for the ka -> 0 limit: copy of code/solver.py of the coated-wall project in this repository
(papers/thermophoresis-of-an-aerosol-sphere-normal-to-a-coated-wall), a Hankel-transform and boundary-collocation
solution for thermophoresis normal to a plane wall in a uniform gradient. Used with d = 0 (no coating) and no wall
slip, it describes the Keh and Chang (2006) configuration. The original docstring follows."""
"""Thermophoresis of an aerosol sphere normal to a coated plane wall: Hankel transforms + boundary collocation.

Implements Sec. 3 and Appendix A of the paper. Lengths are scaled by a, temperature disturbances by E a,
velocities by U_s = C_s nu E / T0.  Main entry point: ``velocity(ab, **params)`` returns U/U0.

Parameters (Table 1): ks = k_p/k, Ct = C_t l/a, Cm = C_m l/a, kc = k_c/k, d = d/a, Ctw = C_tw l/a,
Cmw = C_mw l/a, sigma = C_sw/C_s.  d = 0 gives the uncoated wall.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):  # one thread per solve; parallelism is across solves
    os.environ.setdefault(_v, "1")
import numpy as np
from scipy import special

REF = dict(ks=10.0, Ct=0.2, Cm=0.1, kc=0.1, d=1.0, Ctw=0.2, Cmw=0.1, sigma=1.0)
_GL_X, _GL_W = np.polynomial.legendre.leggauss(16)


def default_N(ab: float) -> int:
    """Collocation points used for the results (Sec. 3.3)."""
    return 40 if ab <= 0.9 else (80 if ab <= 0.97 else 100)


def quadrature(bs: float, N: int, d: float, refine: float = 1.0, nodes=_GL_X, weights=_GL_W):
    """Composite Gauss-Legendre rule on [0, tau_inf]: subintervals graded toward 0 (and 1/d), length 1.5 beyond 1."""
    tinf = max(30.0, 4.0 * (N + 10) / (2.0 * bs - 1.0))
    brk = [0.0, 1e-4, 1e-3, 1e-2, 0.03, 0.1, 0.2, 0.35, 0.55, 0.75, 1.0]
    if d > 0 and 1.0 / d < tinf:
        c = 1.0 / d
        brk += [c * f for f in (0.5, 0.8, 0.9, 1.0, 1.1, 1.25, 2.0)]
    h = 1.5 / refine
    brk += list(np.arange(1.0, tinf, h)) + [tinf]
    brk = np.unique(np.clip(np.array(brk), 0, tinf))
    if refine > 1:  # halve every subinterval as well
        brk = np.unique(np.concatenate([brk, 0.5 * (brk[1:] + brk[:-1])]))
    a, b = brk[:-1, None], brk[1:, None]
    t = (0.5 * (b - a) * nodes[None, :] + 0.5 * (b + a)).ravel()
    w = (0.5 * (b - a) * weights[None, :]).ravel()
    return t, w


def reflection_factor(t, kc, d, Ctw):
    """Thermal reflection factor Phi(tau) of the coated wall, Eq. (13); d = 0: uncoated wall."""
    if d <= 0:
        return -(1.0 - Ctw * t) / (1.0 + Ctw * t)
    th = np.tanh(t * d)
    return (th - kc * (1.0 - Ctw * t)) / (th + kc * (1.0 + Ctw * t))


def collocation_angles(N: int, delta_deg: float = 0.01):
    """Eq. (26)."""
    dl = np.deg2rad(delta_deg)
    j = np.arange(1, N // 2 + 1)
    th1 = dl + (j - 1) * (np.pi - 4 * dl) / (N - 2)
    return np.concatenate([th1, th1 + np.pi / 2])


def _pow_coef(n, t, extra_exp, shift):
    """(-1)^n tau^(n+shift) exp(-extra_exp*tau) / n!   computed in log space; returns array (len(n), len(t))."""
    n = np.asarray(n)[:, None]
    lt = np.log(t)[None, :]
    lg = (n + shift) * lt - extra_exp * t[None, :] - special.gammaln(n + 1)
    return np.where(n % 2 == 0, 1.0, -1.0) * np.exp(lg)


def gegenbauer(n_max: int, mu):
    """G_n(mu), n = 0..n_max, Gegenbauer polynomials of degree -1/2: G_0=1, G_1=-mu, G_n=(P_{n-2}-P_n)/(2n-1)."""
    mu = np.asarray(mu)
    P = legendre(n_max, mu)
    G = np.zeros((n_max + 1,) + mu.shape)
    G[0] = 1.0
    if n_max >= 1:
        G[1] = -mu
    for n in range(2, n_max + 1):
        G[n] = (P[n - 2] - P[n]) / (2 * n - 1)
    return G


def legendre(n_max: int, mu):
    mu = np.asarray(mu)
    P = np.zeros((n_max + 1,) + mu.shape)
    P[0] = 1.0
    if n_max >= 1:
        P[1] = mu
    for n in range(1, n_max):
        P[n + 1] = ((2 * n + 1) * mu * P[n] - n * P[n - 1]) / (n + 1)
    return P


def solve(ab: float, ks=10.0, Ct=0.2, Cm=0.1, kc=0.1, d=1.0, Ctw=0.2, Cmw=0.1, sigma=1.0, N: int | None = None,
          refine: float = 1.0, full: bool = False):
    """Solve the collocation systems at separation parameter ab = a/b. Returns U/U0 (or a dict if full)."""
    N = N or default_N(ab)
    assert N % 2 == 0
    bs = 1.0 / ab
    th = collocation_angles(N)
    mu, s = np.cos(th), np.sin(th)
    t, w = quadrature(bs, N, d, refine)
    Phi = reflection_factor(t, kc, d, Ctw)
    tm, ts = t[None, :] * mu[:, None], t[None, :] * s[:, None]      # (J, K)
    J0, J1 = special.j0(ts), special.j1(ts)
    M_, S_ = mu[:, None], s[:, None]
    # e^{-tau mu} is folded into the tau-functions below to avoid overflow: exp(-tau*(2b + mu)) etc.
    n_T = np.arange(N)

    # e^{-tau mu_j} goes into the (K, J) kernels; the n-dependent tau-functions carry e^{-2 b tau} (no overflow:
    # where they underflow, the product with e^{-tau mu_j} <= e^{tau_inf} is below 1e-120).
    E = np.exp(-t[:, None] * mu[None, :])                              # (K, J)
    tt = t[:, None]; J0k, J1k = J0.T, J1.T                             # (K, J)
    n_T = np.arange(N)

    # ---------- thermal system, Eqs. (15)-(19) ----------
    P = legendre(N + 2, mu)                                            # (N+3, J)
    X = _pow_coef(n_T, t, 2 * bs, -1) * (Phi * w)[None, :]             # X_n(tau) * quadrature weight
    H1 = X @ (tt ** 2 * E * (M_.T * J0k + S_.T * J1k))
    H2 = X @ (E * (tt * (1 + Ct * tt * M_.T) * J0k + Ct * tt ** 2 * S_.T * J1k))
    K6 = X @ (tt ** 2 * E * (S_.T * J0k - M_.T * J1k))
    A = np.zeros((2 * N, 2 * N)); rhs = np.zeros(2 * N)
    n_ = n_T[:, None]
    A[:N, :N] = ((1 + (n_ + 1) * Ct) * P[:N] + H2).T
    A[:N, N:] = -P[:N].T
    rhs[:N] = -(1 - Ct) * mu
    A[N:, :N] = ((n_ + 1) * P[:N] + H1).T
    A[N:, N:] = ks * (n_ * P[:N]).T
    rhs[N:] = mu
    sol = np.linalg.solve(A, rhs)
    R, Rb = sol[:N], sol[N:]

    # ---------- wall functions, Appendix A (C = Cmw); tau-functions carry e^{-2 b tau} ----------
    C = Cmw
    wfac = -1.0 / (1.0 + 2 * C * t)                                    # w without its e^{-b tau}
    nB = np.arange(2, N + 2)                                           # B_2..B_{N+1}
    nD = np.arange(3, N + 2)                                           # D_3..D_{N+1}
    m = np.arange(N)
    ex = 2 * bs
    eB = _pow_coef(nB, t, ex, -1)
    alpha = wfac * eB * (1 + 2 * bs * t + 2 * C * t)
    alphah = 2 * wfac * eB
    base = _pow_coef(nD, t, ex, -3); nn = nD[:, None]
    f1 = base * ((2 * nn - 3) * bs * t[None, :] - nn * (nn - 2))
    f2 = -base * ((2 * nn - 3) * bs * t[None, :] - (nn - 1) * (nn - 3))
    beta = wfac * (f1 * bs * t * (1 - 2 * C * t) - f2 * (1 + 2 * C * t) * (1 + bs * t))
    betah = wfac * (f1 - f2 - 2 * C * t * (f1 + f2))
    em = _pow_coef(m, t, ex, -1)
    onePhi = 1.0 + Phi
    gam = wfac * sigma * bs * t ** 2 * em * onePhi
    gamh = wfac * sigma * t * em * onePhi
    mj, sj = M_.T, S_.T                                                # (1, J)
    ww = (w * t)[:, None] * E
    kNF = ww * (-(mj * J0k + sj * J1k))
    kNH = ww * (-(tt * mj * mj * J0k + (tt * mj - 1) * sj * J1k))
    cL = (mj + 2 * Cm * (mj + tt * mj * mj - tt * sj * sj)) * J1k - 4 * Cm * tt * mj * sj * J0k
    cM = -sj * J0k
    kTF = ww * (-(cL + cM))
    kTH = ww * (-(cL * (tt * mj - 1) + cM * tt * mj))
    ops = lambda Fk, Hk: (Fk @ kNF + Hk @ kNH, Fk @ kTF + Hk @ kTH)
    K1, K4 = ops(alpha, alphah)
    L1, L4 = ops(beta, betah)
    K3, K7 = ops(gam, gamh)

    # ---------- flow system, Eqs. (24)-(25); unknowns B_2..B_{N+1}, D_3..D_{N+1}, U ----------
    G = gegenbauer(N + 2, mu)
    nb = nB[:, None]; nd = nD[:, None]
    F = np.zeros((2 * N, 2 * N)); g = np.zeros(2 * N)
    F[:N, :N] = (-P[nB - 1] + K1).T
    F[:N, N:2 * N - 1] = (-P[nD - 1] + L1).T
    F[:N, -1] = -mu
    g[:N] = -(R @ K3)
    F[N:, :N] = ((1 - nb - 2 * Cm * (nb ** 2 - 1)) * G[nB] / s[None, :] + K4).T
    F[N:, N:2 * N - 1] = ((3 - nd - 2 * Cm * nd * (nd - 2)) * G[nD] / s[None, :] + L4).T
    F[N:, -1] = s
    mm = m[:, None]
    g[N:] = -s + R @ (K6 - mm * (mm + 1) * G[m + 1] / s[None, :] - K7)
    x = np.linalg.solve(F, g)
    U = x[-1]
    U0 = -2.0 * (1 + ks * Ct) / ((1 + 2 * Cm) * (2 + ks + 2 * ks * Ct))
    if not full:
        return U / U0
    Fw = x[:N] @ alpha + x[N:2 * N - 1] @ beta + R @ gam                # F(tau), H(tau) of Eq. (FH), incl. e^{-2b tau}
    Hw = x[:N] @ alphah + x[N:2 * N - 1] @ betah + R @ gamh
    return dict(U=U, U0=U0, UU0=U / U0, R=R, Rb=Rb, B=x[:N], D=np.concatenate([[0.0], x[N:2 * N - 1]]), N=N,
                bs=bs, t=t, w=w, Phi=Phi, F=Fw, H=Hw,
                params=dict(ks=ks, Ct=Ct, Cm=Cm, kc=kc, d=d, Ctw=Ctw, Cmw=Cmw, sigma=sigma))


def velocity(ab, **kw):
    """U/U0 at a/b = ab; parameters default to the reference case (REF)."""
    p = dict(REF); p.update(kw)
    return solve(ab, **p)


def isolated_velocity(ks, Ct, Cm):
    """Eq. (9) in units of U_s."""
    return -2.0 * (1 + ks * Ct) / ((1 + 2 * Cm) * (2 + ks + 2 * ks * Ct))
