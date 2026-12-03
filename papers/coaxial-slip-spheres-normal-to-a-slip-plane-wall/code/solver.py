"""Collocation solver for N coaxial slip spheres translating normal to a slip plane wall.

Independent implementation of Sec. 3 of the paper (singular spherical solutions + closed-form Fourier-Bessel wall
field, collocation on the particle surfaces).  Units: eta = 1, lengths in units of a1 unless given otherwise.

Geometry: sphere 1 centred at the origin, wall at z = -z0, centres c_j on the z axis (c_1 = 0).
Stream function: v_rho = (1/rho) dpsi/dz, v_z = -(1/rho) dpsi/drho.
Slip: beta (stickiness) per sphere and beta_w for the wall; given here as slip lengths ell = eta/beta
(ell = 0: no slip, ell = inf: perfect slip).
"""
import numpy as np
from math import lgamma
from scipy.special import j0, j1, jv

INF = np.inf


# ---------------------------------------------------------------------------------------------------------------
# Legendre / Gegenbauer
# ---------------------------------------------------------------------------------------------------------------
def legendre_table(mu, nmax):
    """P_n(mu) and P'_n(mu) for n = 0..nmax (arrays of shape (nmax+1, len(mu)))."""
    mu = np.asarray(mu, float)
    P = np.zeros((nmax + 1,) + mu.shape)
    dP = np.zeros_like(P)
    P[0] = 1.0
    if nmax >= 1:
        P[1] = mu
        dP[1] = 1.0
    for n in range(1, nmax):
        P[n + 1] = ((2 * n + 1) * mu * P[n] - n * P[n - 1]) / (n + 1)
        dP[n + 1] = dP[n - 1] + (2 * n + 1) * P[n]
    return P, dP


# ---------------------------------------------------------------------------------------------------------------
# Fields of r^m G_n about a centre (Appendix A), in the spherical frame of that centre
# ---------------------------------------------------------------------------------------------------------------
def sphere_fields(r, th, ns, kind):
    """Velocity (v_r, v_theta) and strain (e_rr, e_thth, e_rth) of psi = r^m G_n(cos th), m = 1-n (kind 'B') or
    3-n (kind 'D'), for every n in ns.  Returns arrays of shape (len(ns), npts)."""
    mu = np.cos(th)
    s = np.sin(th)
    nmax = int(max(ns))
    P, dP = legendre_table(mu, nmax)
    out = []
    for n in ns:
        m = 1 - n if kind == "B" else 3 - n
        Pn1 = P[n - 1]
        Gs = s * dP[n - 1] / (n * (n - 1))        # G_n / sin(th)
        Gs2 = dP[n - 1] / (n * (n - 1))           # G_n / sin^2(th)
        rm2 = r ** (m - 2)
        rm3 = r ** (m - 3)
        vr = -rm2 * Pn1
        vt = m * rm2 * Gs
        err = -(m - 2) * rm3 * Pn1
        ett = rm3 * ((m - 1) * Pn1 - m * mu * Gs2)
        ert = 0.5 * (m * (m - 3) + n * (n - 1)) * rm3 * Gs
        out.append((vr, vt, err, ett, ert))
    return np.array(out).transpose(1, 0, 2)  # (5, len(ns), npts)


def rotate(f, phi):
    """Rotate (v_r, v_th, e_rr, e_thth, e_rth) of frame j into frame i, phi = th_i - th_j: returns v_r, v_th, e_rth."""
    vr, vt, err, ett, ert = f
    c, s = np.cos(phi), np.sin(phi)
    return (vr * c + vt * s,
            -vr * s + vt * c,
            0.5 * (ett - err) * np.sin(2 * phi) + ert * np.cos(2 * phi))


# ---------------------------------------------------------------------------------------------------------------
# Wall field of each singular solution (Eqs. XY, sigma and Appendix C)
# ---------------------------------------------------------------------------------------------------------------
def _gl_nodes(T, width=5.0, order=24):
    x, w = np.polynomial.legendre.leggauss(order)
    edges = np.arange(0.0, T + width, width)
    t = ((edges[:-1, None] + edges[1:, None]) / 2 + (edges[1:, None] - edges[:-1, None]) / 2 * x).ravel()
    wt = ((edges[1:, None] - edges[:-1, None]) / 2 * w).ravel()
    return t, wt


def wall_fields(rho, w, h, ns, kind, ell_w):
    """Wall reflection of psi = r_j^m G_n(cos th_j) for a centre at height h above the wall, evaluated at the points
    (rho, w = height above the wall).  Returns (v_rho, v_z, e_rhorho, e_zz, e_rhoz), shape (5, len(ns), npts)."""
    ns = np.asarray(ns)
    nmax = int(ns.max())
    rho = np.atleast_1d(rho).astype(float)
    w = np.atleast_1d(w).astype(float)
    out = np.zeros((5, len(ns), len(rho)))
    T = nmax + 12 * np.sqrt(nmax) + 60
    t, wt = _gl_nodes(T)
    t = t[t > 0]
    wt = wt[-len(t):]
    lns = np.array([-lgamma(n + 1) for n in ns])           # ln|s_n|
    sgn = np.array([(-1.0) ** n for n in ns])
    for p in range(len(rho)):
        L = h + w[p]
        k = t / L
        # sigma(k)
        sig = 2.0 / (1.0 + 2.0 * ell_w * k) if np.isfinite(ell_w) else np.zeros_like(k)
        # common factor s_n k^(n-2) e^{-k L}  (log form)
        base = sgn[:, None] * np.exp(lns[:, None] + (ns[:, None] - 2) * np.log(k)[None, :] - t[None, :])
        kh = k * h
        if kind == "B":
            kX = -(k * k)[None, :] * base
            kY = sig[None, :] * kX
        else:
            kD = base * ((3 - ns[:, None]) * (ns[:, None] - 1) + (2 * ns[:, None] - 3) * kh[None, :])
            Dp = base * ((2 * ns[:, None] - 3) * kh[None, :] - ns[:, None] * (ns[:, None] - 2))
            kX = -kD
            kY = -(kD - (1 - sig)[None, :] * Dp)
        kw = k * w[p]
        kpsi = kX + kY * kw[None, :]               # k psi_w  (e^{-kw} already in base)
        Lam = (kY - kX) - kY * kw[None, :]         # d psi_w / dw
        kr = k * rho[p]
        J0, J1, J2 = j0(kr), j1(kr), jv(2, kr)
        dk = wt / L
        out[0, :, p] = (Lam * J1) @ dk
        out[1, :, p] = -(kpsi * J0) @ dk
        out[2, :, p] = 0.5 * (k * Lam * (J0 - J2)) @ dk
        out[3, :, p] = -(k * Lam * J0) @ dk
        out[4, :, p] = -(k * Lam * J1) @ dk
    return out


def wall_to_sphere(f, th):
    vrho, vz, err, ezz, erz = f
    s, c = np.sin(th), np.cos(th)
    return (vrho * s + vz * c, vrho * c - vz * s, s * c * (err - ezz) + np.cos(2 * th) * erz)


# ---------------------------------------------------------------------------------------------------------------
# Collocation
# ---------------------------------------------------------------------------------------------------------------
def collocation_angles(M, th0_deg=0.01):
    t0 = np.radians(th0_deg)
    q = M // 2
    a = np.linspace(t0, np.pi / 2 - t0, q)
    b = np.linspace(np.pi / 2 + t0, np.pi - t0, M - q)
    return np.concatenate([a, b])


def solve(a, c, U, ell, z0, ell_w, M, wall=True):
    """a, c, U, ell: lists (radius, centre height relative to sphere 1, velocity, slip length) per sphere.
    ell_w: wall slip length (0 no slip, inf free surface).  Returns forces F_i (eta = 1) and coefficients."""
    a = np.asarray(a, float); c = np.asarray(c, float); U = np.asarray(U, float); ell = np.asarray(ell, float)
    N = len(a)
    ns = np.arange(2, M + 2)
    th = collocation_angles(M)
    A = np.zeros((2 * M * N, 2 * M * N))
    rhs = np.zeros(2 * M * N)
    for i in range(N):
        rho = a[i] * np.sin(th)
        z = c[i] + a[i] * np.cos(th)
        rows_n = slice(2 * M * i, 2 * M * i + M)
        rows_t = slice(2 * M * i + M, 2 * M * (i + 1))
        rhs[rows_n] = U[i] * np.cos(th)
        rhs[rows_t] = -U[i] * np.sin(th)
        # slip factor: v_th - (1/beta) tau_rth = v_th - 2 ell e_rth  (eta = 1); perfect slip -> tau_rth = 0
        for j in range(N):
            rj = np.hypot(rho, z - c[j])
            thj = np.arctan2(rho, z - c[j])
            for kk, kind in enumerate("BD"):
                f = sphere_fields(rj, thj, ns, kind)
                vr, vt, ert = rotate(f, th - thj)
                if wall:
                    g = wall_fields(rho, z + z0, z0 + c[j], ns, kind, ell_w)
                    wr, wt_, wrt = wall_to_sphere(g, th)
                    vr, vt, ert = vr + wr, vt + wt_, ert + wrt
                cols = slice(2 * M * j + kk * M, 2 * M * j + (kk + 1) * M)
                A[rows_n, cols] = vr.T
                if np.isinf(ell[i]):
                    A[rows_t, cols] = ert.T
                else:
                    A[rows_t, cols] = (vt - 2 * ell[i] * ert).T
        if np.isinf(ell[i]):
            rhs[rows_t] = 0.0
    scale = np.abs(A).max(axis=0)
    scale[scale == 0] = 1
    x = np.linalg.solve(A / scale, rhs) / scale
    D2 = np.array([x[2 * M * j + M] for j in range(N)])
    return 4 * np.pi * D2, x


def basset_f(ell, a):
    """f = (beta a + 2)/(beta a + 3) with beta = 1/ell."""
    if ell == 0:
        return 1.0
    if np.isinf(ell):
        return 2.0 / 3.0
    ba = a / ell
    return (ba + 2) / (ba + 3)


def normalized_drag(a1_z0, spacing, a2_a1=1.0, ba1=INF, ba2=INF, bwa=INF, U2_U1=1.0, M=40, wall=True):
    """F_i / F_i^(0) for two spheres in the paper's parameters (stickiness beta a/eta; INF = no slip; 0 = perfect)."""
    a1, a2 = 1.0, a2_a1
    z0 = a1 / a1_z0 if wall else 1e9
    d12 = (a1 + a2) / spacing
    l1 = 0.0 if np.isinf(ba1) else (INF if ba1 == 0 else a1 / ba1)
    l2 = 0.0 if np.isinf(ba2) else (INF if ba2 == 0 else a2 / ba2)
    lw = 0.0 if np.isinf(bwa) else (INF if bwa == 0 else a1 / bwa)
    U = [1.0, U2_U1]
    F, _ = solve([a1, a2], [0.0, d12], U, [l1, l2], z0, lw, M, wall=wall)
    F0 = np.array([-6 * np.pi * a1 * U[0] * basset_f(l1, a1), -6 * np.pi * a2 * U[1] * basset_f(l2, a2)])
    return F / F0


def single_drag(z0_a, ba=INF, bwa=INF, M=40):
    a = 1.0
    l = 0.0 if np.isinf(ba) else (INF if ba == 0 else a / ba)
    lw = 0.0 if np.isinf(bwa) else (INF if bwa == 0 else a / bwa)
    F, _ = solve([a], [0.0], [1.0], [l], z0_a, lw, M)
    return F[0] / (-6 * np.pi * basset_f(l, a))


def H_coeffs(a1_z0, spacing, a2_a1=1.0, ba1=INF, ba2=INF, bwa=INF, M=40, wall=True):
    """Correction coefficients (H11, H12, H21, H22) of Eq. (Hij): F_i = sum_j H_ij F_j^(0)."""
    a1, a2 = 1.0, a2_a1
    z0 = a1 / a1_z0 if wall else 1e9
    d12 = (a1 + a2) / spacing
    l1 = 0.0 if np.isinf(ba1) else (INF if ba1 == 0 else a1 / ba1)
    l2 = 0.0 if np.isinf(ba2) else (INF if ba2 == 0 else a2 / ba2)
    lw = 0.0 if np.isinf(bwa) else (INF if bwa == 0 else a1 / bwa)
    F0 = [-6 * np.pi * a1 * basset_f(l1, a1), -6 * np.pi * a2 * basset_f(l2, a2)]
    Fa, _ = solve([a1, a2], [0.0, d12], [1.0, 0.0], [l1, l2], z0, lw, M, wall=wall)
    Fb, _ = solve([a1, a2], [0.0, d12], [0.0, 1.0], [l1, l2], z0, lw, M, wall=wall)
    return Fa[0] / F0[0], Fb[0] / F0[1], Fa[1] / F0[0], Fb[1] / F0[1]


def stream_function(a, c, x, z0, ell_w, M, rho, z, wall=True):
    """Stokes stream function psi(rho, z) of a solution x returned by solve() (laboratory frame)."""
    rho = np.asarray(rho, float).ravel()
    z = np.asarray(z, float).ravel()
    N = len(a)
    ns = np.arange(2, M + 2)
    psi = np.zeros_like(rho)
    for j in range(N):
        B = x[2 * M * j:2 * M * j + M]
        D = x[2 * M * j + M:2 * M * (j + 1)]
        r = np.hypot(rho, z - c[j])
        mu = (z - c[j]) / np.where(r > 0, r, 1)
        s2 = 1 - mu * mu
        P, dP = legendre_table(mu, M + 1)
        for q, n in enumerate(ns):
            G = s2 * dP[n - 1] / (n * (n - 1))
            psi += (B[q] * r ** (1.0 - n) + D[q] * r ** (3.0 - n)) * G
        if not wall:
            continue
        h = z0 + c[j]
        nmax = M + 1
        T = nmax + 12 * np.sqrt(nmax) + 60
        t, wt = _gl_nodes(T)
        lns = np.array([-lgamma(n + 1) for n in ns])
        sgn = np.array([(-1.0) ** n for n in ns])
        for p in range(len(rho)):
            w = z[p] + z0
            L = h + w
            k = t / L
            sig = 2.0 / (1.0 + 2.0 * ell_w * k) if np.isfinite(ell_w) else np.zeros_like(k)
            base = sgn[:, None] * np.exp(lns[:, None] + (ns[:, None] - 2) * np.log(k)[None, :] - t[None, :])
            kh = k * h
            kXB = -(k * k)[None, :] * base
            kYB = sig[None, :] * kXB
            kD = base * ((3 - ns[:, None]) * (ns[:, None] - 1) + (2 * ns[:, None] - 3) * kh[None, :])
            Dp = base * ((2 * ns[:, None] - 3) * kh[None, :] - ns[:, None] * (ns[:, None] - 2))
            kXD = -kD
            kYD = -(kD - (1 - sig)[None, :] * Dp)
            kX = B @ kXB + D @ kXD
            kY = B @ kYB + D @ kYD
            prof = (kX + kY * k * w) / k          # psi_w(k, w) (e^{-kw} included in base)
            psi[p] += np.sum(prof * rho[p] * j1(k * rho[p]) * wt / L)
    return psi
