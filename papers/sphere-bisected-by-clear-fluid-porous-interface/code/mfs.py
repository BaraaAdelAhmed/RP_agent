"""Slip sphere bisected by (or near) a permeable Stokes-Brinkman interface: method of fundamental solutions with the
exact two-medium Green's function.

Coordinates (dimensionless, lengths / a): interface z = 0; porous medium P in z > 0, clear medium C in z < 0.
Medium i: viscosity ratio lam_i (to the clear-fluid viscosity mu) and Brinkman parameter alpha_i (0: Stokes);
grad p = lam (lap - alpha^2) u, div u = 0, sigma = -p I + 2 lam e.
Interface: u, sigma_zz continuous; t_h(P) - t_h(C) = Sj u_h with t = sigma . e_z (equivalently: the fluid traction
minus the porous traction, on the normal pointing into the fluid, equals Sj u_t), Sj = beta_s alpha_P sqrt(lam_P).
Sphere (radius 1, centre (0, 0, zc)): impenetrable, Basset slip beta (u_t - V_t) = sigma_rt on both halves.

Representation: ring forces (azimuthal mode m) on interior spheres; each ring's field is
  the free-space ring of point Brinkmanlets/Stokeslets (trapezoidal rule in azimuth, closed-form kernel)
  + the reflected (source medium) or transmitted (other medium) field, by Hankel transforms, solved per k.
Ring strengths: least squares on the sphere's boundary conditions.

Per-k modal representation (S = J_m(k rho) cos(m phi), S_s = J_m(k rho) sin(m phi), measure k dk):
  poloidal: u_z = W S, u_h = A grad_h S, W = f(z), A = f'/k^2, (D^2 - k^2)(D^2 - s^2) f = 0, s^2 = k^2 + alpha^2,
            p = P S, P = lam (f''' - s^2 f')/k^2; traction on z-planes t_z = T_W S, t_h = T_A grad_h S,
            T_A = lam (f''/k^2 + f), T_W = -P + 2 lam f'
  toroidal: u_h = B e_z x grad_h S_s, (D^2 - s^2) B = 0, t_h = T_B e_z x grad_h S_s, T_B = lam B'.
Problems: 'ax' (m = 0 poloidal: translation normal to the interface), 'sw' (m = 0 toroidal: rotation about the
normal), 'as' (m = 1: translation parallel to the interface along x, and rotation about y).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import jv
from math import comb, factorial

H = 1e-30
TWO_PI = 2 * np.pi
KEYS = ('ur', 'uth', 'uph', 'srr', 'srth', 'srph')


# ================================================================================================ special functions
def bessel_cs(m, k, rho):
    """J_m(k rho) and J_m'(k rho) for complex-step rho (rho0 + i d, d infinitesimal). Shapes (Np, K)."""
    r0 = rho.real[:, None]
    d = rho.imag[:, None]
    x = k[None, :] * r0
    J = jv(m, x)
    Jp = 0.5 * (jv(m - 1, x) - jv(m + 1, x))
    xs = np.where(x > 0, x, 1.0)
    Jpp = -Jp / xs - (1 - m * m / xs ** 2) * J
    Jpp = np.where(x > 0, Jpp, {0: -0.5, 1: 0.0, 2: 0.25}.get(m, 0.0))
    return J + 1j * d * k[None, :] * Jp, Jp + 1j * d * k[None, :] * Jpp


def _gder(j, n, x, a):
    """d^n/dx^n [x^j e^{a x}]."""
    out = 0.0
    for i in range(0, min(n, j) + 1):
        out = out + comb(n, i) * (factorial(j) / factorial(j - i)) * x ** (j - i) * a ** (n - i)
    return out * np.exp(a * x)


def dd(j, z, k, s, sig):
    """(g(s) - g(k))/(s - k) with g(x) = (-sig x)^j exp(-sig x z); tends to g'(k) as s -> k (Stokes)."""
    z, k, s = np.broadcast_arrays(z, k, s)
    a = -sig * z
    c = (-sig) ** j
    delta = s - k
    small = np.abs(delta) * (np.abs(z) + j / np.maximum(k, 1e-300)) < 1e-3
    with np.errstate(over='ignore', invalid='ignore', divide='ignore'):
        out = c * (s ** j * np.exp(a * s) - k ** j * np.exp(a * k)) / np.where(delta == 0, 1.0, delta)
    if np.any(small):
        ks, as_, ds = k[small], a[small], delta[small]
        out = np.array(out, dtype=np.result_type(out, as_))
        out[small] = c * (_gder(j, 1, ks, as_) + _gder(j, 2, ks, as_) * ds / 2 + _gder(j, 3, ks, as_) * ds ** 2 / 6
                          + _gder(j, 4, ks, as_) * ds ** 3 / 24)
    return out


def pol_modes(z, k, s, sig):
    """(f, f', f'', f''') of the two poloidal modes decaying in direction sig: e^{-sig k z} and the divided
    difference (e^{-sig s z} - e^{-sig k z})/(s - k). Returns list of two lists of four arrays."""
    e = np.exp(-sig * k * z)
    m1 = [e, -sig * k * e, k * k * e, -sig * k ** 3 * e]
    m2 = [dd(j, z, k, s, sig) for j in range(4)]
    return [m1, m2]


def pol_state(f, k, s, lam):
    """(A, W, T_A, T_W) and P from (f, f', f'', f''')."""
    f0, f1, f2, f3 = f
    P = lam * (f3 - s ** 2 * f1) / k ** 2
    return [f1 / k ** 2, f0, lam * (f2 / k ** 2 + f0), -P + 2 * lam * f1], P


# ================================================================================================ free space
class Medium:
    def __init__(self, lam=1.0, alpha=0.0):
        self.lam, self.alpha = float(lam), float(alpha)

    def s(self, k):
        return np.sqrt(k * k + self.alpha ** 2)


def _phi_derivs(q):
    """phi'(q), phi''(q) for phi(q) = (1 - e^{-q})/q (complex q allowed); series only where |q| < 0.5."""
    q = np.asarray(q)
    small = np.abs(q) < 0.5
    qb = np.where(small, 1.0, q)
    e = np.exp(-qb)
    p1 = (e * (1 + qb) - 1) / qb ** 2
    p2 = (2 - e * (qb * qb + 2 * qb + 2)) / qb ** 3
    if np.any(small):
        qs = q[small]
        p1[small] = sum((-1) ** n * n * qs ** (n - 1) / factorial(n + 1) for n in range(1, 22))
        p2[small] = sum((-1) ** n * n * (n - 1) * qs ** (n - 2) / factorial(n + 1) for n in range(2, 22))
    return p1, p2


def point_green(med, X, F):
    """Free-space point force F at the origin of medium med. X (3, ...) complex, F (3, ...) broadcastable.
    Returns velocity (3, ...) and pressure (...)."""
    x, y, z = X
    R = np.sqrt(x * x + y * y + z * z)
    FX = F[0] * x + F[1] * y + F[2] * z
    p = FX / (4 * np.pi * R ** 3)
    lam, al = med.lam, med.alpha
    if al == 0:
        c1 = 1 / (8 * np.pi * lam * R)
        c2 = 1 / (8 * np.pi * lam * R ** 3)
    else:
        q = al * R
        p1, p2 = _phi_derivs(q)
        c1 = -(al / (4 * np.pi * lam)) * (p2 + p1 / q)
        c2 = (al / (4 * np.pi * lam)) * (p2 - p1 / q) / R ** 2
    return np.array([c1 * F[0] + c2 * FX * x, c1 * F[1] + c2 * FX * y, c1 * F[2] + c2 * FX * z]), p


def ring_force_pattern(case, comp, phis):
    """Force vectors (3, Nphi) of a unit ring component at azimuths phis."""
    c, s = np.cos(phis), np.sin(phis)
    er = np.array([c, s, 0 * c])
    ep = np.array([-s, c, 0 * c])
    ez = np.array([0 * c, 0 * c, 1 + 0 * c])
    if case == 'ax':
        return er if comp == 'r' else ez
    if case == 'sw':
        return ep
    return {'r': c * er, 'p': -s * ep, 'z': c * ez}[comp]


def ring_jumps(case, comp, k, rho0):
    """Jumps [T_A], [T_W], [T_B] across the source plane (traction above minus below = -force density)."""
    z = 0 * k
    if case == 'ax':
        if comp == 'r':
            return jv(1, k * rho0) / (TWO_PI * k), z, z
        return z, -jv(0, k * rho0) / TWO_PI, z
    if case == 'sw':
        return z, z, jv(1, k * rho0) / (TWO_PI * k)
    Fr, Fp, Fz = float(comp == 'r'), float(comp == 'p'), float(comp == 'z')
    Q = (Fr + Fp) * jv(0, k * rho0) / k
    R = -(Fr - Fp) * jv(2, k * rho0) / k
    g, h = 0.5 * (Q + R), 0.5 * (Q - R)
    return -g / TWO_PI, -Fz * jv(1, k * rho0) / TWO_PI, h / TWO_PI


def sphere_velocity(case, th, which):
    """Rigid-body velocity amplitudes (V_r, V_th, V_ph) on the sphere (about its centre)."""
    s, c = np.sin(th), np.cos(th)
    z = 0 * th
    if case == 'ax':
        return c, -s, z
    if case == 'sw':
        return z, z, s
    if which == 't':
        return s, c, -np.ones_like(th)
    return z, np.ones_like(th), -c


# ================================================================================================ solver
class Bisected:
    def __init__(self, beta=np.inf, lamP=1.0, alphaP=1.0, beta_s=0.0, lamC=1.0, alphaC=0.0, zc=0.0,
                 Nr=16, Ms=None, RC=0.6, RP=None, zmin=0.03, Nphi=128, kpanel=1.0, kgauss=10, Mf=40, kdecay=36.0,
                 Ncorner=0, dcorner=0.3, qcorner=0.5, gcorner=np.pi / 4, grade=1.0):
        self.beta, self.beta_s, self.zc = beta, beta_s, zc
        self.P, self.C = Medium(lamP, alphaP), Medium(lamC, alphaC)
        self.Sj = beta_s * alphaP * np.sqrt(lamP)
        self.Ms = Ms or 3 * Nr
        self.grade = grade
        self.RC = RC
        self.RP = RP if RP is not None else (max(RC, 1 - 3.0 / alphaP) if alphaP > 0 else RC)
        self.Nphi, self.Mf = Nphi, Mf
        x, _ = leggauss(Nr)
        if -1 < zc < 1:      # bisected: Nr rings per hemisphere, Gauss in mu on (0, 1)
            mus = [(-1, 0.5 * (x + 1), self.RC), (1, 0.5 * (x + 1), self.RP)]
        else:                # sphere wholly on one side: Nr rings over the whole interior sphere
            mus = [(1, x, self.RC)]
        src = []
        for sgn, mu, R in mus:
            for m_ in mu:
                zz = zc + sgn * R * m_
                if abs(zz) < zmin:
                    continue
                src.append(('C' if zz < 0 else 'P', R * np.sqrt(1 - m_ * m_), zz))
        if -1 < zc < 1:      # graded rings approaching the contact circle (rho, z) = (sqrt(1 - zc^2), zc)
            rc0 = np.sqrt(1 - zc * zc)
            for j in range(Ncorner):
                d = dcorner * qcorner ** j
                for sgn, side in ((-1, 'C'), (1, 'P')):
                    src.append((side, rc0 - d * np.cos(gcorner), zc + sgn * d * np.sin(gcorner)))
        self.src = src
        zabs = min(abs(s_[2]) for s_ in src)
        dmin = min(abs(zc + 1), abs(zc - 1)) if not (-1 < zc < 1) else 0.0
        kmax = kdecay / max(zabs + dmin, 1e-3)
        npan = int(np.ceil(kmax / kpanel))
        xg, wg = leggauss(kgauss)
        amin = min([a_ for a_ in (alphaP, alphaC) if a_ > 0] + [1.0])
        geo = list(np.geomspace(min(amin, 1.0) * 1e-3, 1.0, 28))
        edges = np.array([0.0] + geo + list(np.linspace(1.0, kmax, npan + 1)[1:]))
        self.k = np.concatenate([0.5 * (b - a) * xg + 0.5 * (a + b) for a, b in zip(edges[:-1], edges[1:])])
        self.wk = np.concatenate([0.5 * (b - a) * wg for a, b in zip(edges[:-1], edges[1:])])
        self._cache = {}

    def nodes(self, M, split_halves):
        """Quadrature nodes theta and weights in mu = cos(theta) over the sphere. Bisected sphere: M Gauss nodes per
        half, graded towards the contact circle by mu - mu_c ~ t^grade (t Gauss on (0, 1))."""
        x, w = leggauss(M)
        mu_c = -self.zc
        if not (split_halves and -1 < mu_c < 1):
            return np.arccos(x), w, [(np.arange(M), 'all')]
        t, wt = 0.5 * (x + 1), 0.5 * w
        g = self.grade
        tg, wg = t ** g, wt * g * t ** (g - 1)
        mu = np.concatenate([mu_c - (1 + mu_c) * tg, mu_c + (1 - mu_c) * tg])
        ww = np.concatenate([(1 + mu_c) * wg, (1 - mu_c) * wg])
        return np.arccos(mu), ww, [(np.arange(M), 'C'), (np.arange(M, 2 * M), 'P')]

    def medium(self, side):
        return self.C if side == 'C' else self.P

    # ------------------------------------------------------------------ per-k reflection/transmission
    def _side_mats(self, side):
        """Source-independent per-k matrices for sources in medium `side` (cached)."""
        key = ('mats', side)
        if key in self._cache:
            return self._cache[key]
        k = self.k
        X = self.medium(side)
        Y = self.P if side == 'C' else self.C
        sX, sY = X.s(k), Y.s(k)
        sig = 1 if side == 'C' else -1
        zero = np.zeros_like(k)
        Su = [pol_state(f, k, sX, X.lam)[0] for f in pol_modes(zero, k, sX, 1)]
        Sd = [pol_state(f, k, sX, X.lam)[0] for f in pol_modes(zero, k, sX, -1)]
        M = np.array([[Su[0][r], Su[1][r], -Sd[0][r], -Sd[1][r]] for r in range(4)])
        Minv = np.linalg.inv(np.moveaxis(M, -1, 0))                               # (K,4,4)
        Sr = [pol_state(f, k, sX, X.lam)[0] for f in pol_modes(zero, k, sX, -sig)]
        St = [pol_state(f, k, sY, Y.lam)[0] for f in pol_modes(zero, k, sY, sig)]
        z4 = [zero] * 4

        def rows(SXv, SYv):
            SC, SP = (SXv, SYv) if side == 'C' else (SYv, SXv)
            return [SC[0] - SP[0], SC[1] - SP[1], SC[3] - SP[3], SP[2] - SC[2] - self.Sj * SC[0]]
        colv = [rows(Sr[0], z4), rows(Sr[1], z4), rows(z4, St[0]), rows(z4, St[1])]
        Mm = np.array([[colv[c][r] for c in range(4)] for r in range(4)])
        Rinv = np.linalg.inv(np.moveaxis(Mm, -1, 0))
        out = dict(Minv=Minv, Rinv=Rinv, rows=rows, sX=sX, sY=sY, sig=sig, X=X, Y=Y)
        self._cache[key] = out
        return out

    def modal_coeffs(self, case, comp, side, rho0, z0):
        """Coefficient arrays (K,) of the scattered field: 'pol' -> [c1, c2] multiplying the poloidal modes and
        'tor' -> c multiplying the toroidal mode, for points in the source medium ('r') and the other one ('t').
        Modes at points always decay away from the interface into the point's medium."""
        k = self.k
        sm = self._side_mats(side)
        X, Y, sX, sY, sig = sm['X'], sm['Y'], sm['sX'], sm['sY'], sm['sig']
        jA, jW, jB = ring_jumps(case, comp, k, rho0)
        zero = np.zeros_like(k)
        out = {}
        if case in ('ax', 'as'):
            rhs = np.array([zero, zero, jA, jW]).T                                  # (K,4)
            coef = np.einsum('kij,kj->ki', sm['Minv'], rhs)
            ci = coef[:, :2] if sig == 1 else coef[:, 2:]
            Sinc = [sum(ci[:, i] * pol_state(f, k, sX, X.lam)[0][r]
                        for i, f in enumerate(pol_modes(np.full_like(k, -z0), k, sX, sig))) for r in range(4)]
            b = -np.array(sm['rows'](Sinc, [zero] * 4)).T
            sol = np.einsum('kij,kj->ki', sm['Rinv'], b)
            out['pol'] = {'r': [sol[:, 0], sol[:, 1]], 't': [sol[:, 2], sol[:, 3]]}
        if case in ('sw', 'as'):
            a = -jB / (2 * X.lam * sX)
            iB = a * np.exp(-sX * abs(z0))
            iT = X.lam * (-sig * sX) * iB
            rT, tT = X.lam * sig * sX, Y.lam * (-sig * sY)
            if side == 'C':
                a11, a12, b1 = 1.0, -1.0, -iB
                a21, a22, b2 = -rT - self.Sj, tT, iT + self.Sj * iB
            else:
                a11, a12, b1 = -1.0, 1.0, iB
                a21, a22, b2 = rT, -tT - self.Sj, -iT
            det = a11 * a22 - a12 * a21
            out['tor'] = {'r': (b1 * a22 - a12 * b2) / det, 't': (a11 * b2 - a21 * b1) / det}
        return out

    # ------------------------------------------------------------------ point bases
    def point_basis(self, case, side, rho, z):
        """Hankel-mode matrices (Np, K) at complex points on one side for the quantities Ur, Up, Uz, P;
        returns {'pol': [dict, dict], 'tor': dict}."""
        k, w = self.k, self.wk
        med = self.medium(side)
        sk = med.s(k)
        sg = -1 if side == 'C' else 1                  # decaying away from the interface into the medium
        m = 1 if case == 'as' else 0
        J, Jp = bessel_cs(m, k, rho)
        kw = (w * k)[None, :]
        rr = rho[:, None]
        out = {}
        if case in ('ax', 'as'):
            out['pol'] = []
            for f in pol_modes(z[:, None], k[None, :], sk[None, :], sg):
                st, P = pol_state(f, k[None, :], sk[None, :], med.lam)
                A, W = st[0], st[1]
                d = dict(Ur=kw * A * k[None, :] * Jp, Uz=kw * W * J, P=kw * P * J,
                         Up=(-kw * A * J / rr) if m == 1 else 0 * J)
                out['pol'].append(d)
        if case in ('sw', 'as'):
            B = np.exp(-sg * sk[None, :] * z[:, None])
            out['tor'] = dict(Ur=(-kw * B * J / rr) if m == 1 else 0 * J, Uz=0 * J, P=0 * J,
                              Up=kw * B * k[None, :] * Jp)
        return out

    def free_field(self, case, comp, side, rho0, z0, rho, z, phif):
        """Free-space ring field: Cartesian u (3, Np) and p (Np) at complex cylindrical points (rho, z, phif)."""
        med = self.medium(side)
        d = max(1.0 - np.hypot(rho0, z0 - self.zc), 1e-3)          # distance of the ring from the sphere surface
        nphi = max(self.Nphi, int(8 * np.ceil(30.0 * rho0 / d / 8)))  # trapezoidal error ~ exp(-nphi d / rho0)
        phis = (np.arange(nphi) + 0.5) * TWO_PI / nphi
        Fv = ring_force_pattern(case, comp, phis)[:, :, None]                  # (3, Nphi, 1)
        X = np.array([rho * np.cos(phif), rho * np.sin(phif), z])[:, None, :]   # (3, 1, Np)
        Xs = np.array([rho0 * np.cos(phis), rho0 * np.sin(phis), z0 + 0 * phis])[:, :, None]
        u, p = point_green(med, X - Xs, Fv)
        return u.mean(axis=1), p.mean(axis=0)

    # ------------------------------------------------------------------ states at sphere points
    def columns(self, case):
        """Unknowns: (source ring, force component) pairs of the mode, and their modal coefficients (cached)."""
        cols = [(src, comp) for src in self.src for comp in {'ax': ['r', 'z'], 'sw': ['p'],
                                                              'as': ['r', 'p', 'z']}[case]]
        ckey = ('coeffs', case)
        if ckey not in self._cache:
            self._cache[ckey] = [self.modal_coeffs(case, comp, *src) for (src, comp) in cols]
        return cols, self._cache[ckey]

    def cyl_fields(self, case, sd, rp, zp, stress=True):
        """Cylindrical velocity amplitudes (Ur, Up, Uz) and, with stress, the stress amplitudes
        (s_rr, s_zz, s_rz, s_rp, s_pz) and pressure of every unit source at points (rp, zp) in medium sd.
        Amplitudes multiply cos(m phi) (Ur, Uz, P, s_rr, s_zz, s_rz) or sin(m phi) (Up, s_rp, s_pz) for 'as';
        for 'sw' only Up, s_rp, s_pz are non-zero. Arrays (Np, Ncols)."""
        cols, coeffs = self.columns(case)
        lam = self.medium(sd).lam
        m = 1 if case == 'as' else 0
        parts = ['r' if src[0] == sd else 't' for (src, comp) in cols]
        vals = []
        for (dr, dz) in (((0, 0), (H, 0), (0, H)) if stress else ((0, 0),)):
            rc, zcx = rp + 1j * dr, zp + 1j * dz
            basis = self.point_basis(case, sd, rc, zcx)
            U = {}
            for q in ('Ur', 'Up', 'Uz', 'P'):
                acc = np.zeros((len(rp), len(cols)), complex)
                if 'pol' in coeffs[0]:
                    for i in range(2):
                        Cm = np.array([co['pol'][pt][i] for co, pt in zip(coeffs, parts)]).T
                        acc = acc + basis['pol'][i][q] @ Cm
                if 'tor' in coeffs[0]:
                    Cm = np.array([co['tor'][pt] for co, pt in zip(coeffs, parts)]).T
                    acc = acc + basis['tor'][q] @ Cm
                U[q] = acc
            for j, ((src, comp), part) in enumerate(zip(cols, parts)):
                if part == 'r':
                    u0, p0 = self.free_field(case, comp, src[0], src[1], src[2], rc, zcx, 0.0)
                    if case == 'sw':
                        U['Up'][:, j] += u0[1]
                    else:
                        U['Ur'][:, j] += u0[0]
                        U['Uz'][:, j] += u0[2]
                        U['P'][:, j] += p0
                        if case == 'as':
                            u1, _ = self.free_field(case, comp, src[0], src[1], src[2], rc, zcx, np.pi / 2)
                            U['Up'][:, j] += -u1[0]
            vals.append(U)
        out = {q: np.real(vals[0][q]) for q in ('Ur', 'Up', 'Uz', 'P')}
        if not stress:
            return cols, out
        Ur, Up, Uz, Pp = out['Ur'], out['Up'], out['Uz'], out['P']
        dR = {q: np.imag(vals[1][q]) / H for q in ('Ur', 'Up', 'Uz')}
        dZ = {q: np.imag(vals[2][q]) / H for q in ('Ur', 'Up', 'Uz')}
        rr = rp[:, None]
        if case == 'sw':
            z0 = 0 * Up
            out.update(s_rr=z0, s_zz=z0, s_rz=z0, s_rp=lam * (dR['Up'] - Up / rr), s_pz=lam * dZ['Up'])
        else:
            out.update(s_rr=-Pp + 2 * lam * dR['Ur'], s_zz=-Pp + 2 * lam * dZ['Uz'],
                       s_rz=lam * (dZ['Ur'] + dR['Uz']))
            if case == 'as':
                out.update(s_rp=lam * (dR['Up'] - Up / rr - m * Ur / rr), s_pz=lam * (dZ['Up'] - m * Uz / rr))
            else:
                out.update(s_rp=0 * Up, s_pz=0 * Up)
        return cols, out

    def states(self, case, th):
        """Velocity and stress (spherical components about the sphere centre) of every unit source at the sphere
        points th. Returns columns (labels) and dict key -> array (Np, Ncols)."""
        ck = (case, tuple(np.round(th, 14)))
        if ck in self._cache:
            return self._cache[ck]
        rho_r = np.sin(th)
        z_r = self.zc + np.cos(th)
        sides = np.where(z_r < 0, 'C', 'P')
        cols, _ = self.columns(case)
        out = {key: np.zeros((len(th), len(cols))) for key in KEYS}
        for sd in ('C', 'P'):
            idx = np.where(sides == sd)[0]
            if len(idx) == 0:
                continue
            _, f = self.cyl_fields(case, sd, rho_r[idx], z_r[idx])
            s, c = np.sin(th[idx])[:, None], np.cos(th[idx])[:, None]
            out['ur'][idx] = s * f['Ur'] + c * f['Uz']
            out['uth'][idx] = c * f['Ur'] - s * f['Uz']
            out['uph'][idx] = f['Up']
            out['srr'][idx] = s * s * f['s_rr'] + 2 * s * c * f['s_rz'] + c * c * f['s_zz']
            out['srth'][idx] = s * c * (f['s_rr'] - f['s_zz']) + (c * c - s * s) * f['s_rz']
            out['srph'][idx] = s * f['s_rp'] + c * f['s_pz']
        self._cache[ck] = (cols, out)
        return cols, out

    def field(self, case, coef, rho, z, stress=False):
        """Flow of a solved problem at points (rho, z) outside the sphere (any medium): dict of amplitudes."""
        rho, z = np.asarray(rho, float), np.asarray(z, float)
        res = {}
        for sd in ('C', 'P'):
            idx = np.where((z < 0) if sd == 'C' else (z >= 0))[0]
            if len(idx) == 0:
                continue
            _, f = self.cyl_fields(case, sd, rho[idx], z[idx], stress=stress)
            for q, v in f.items():
                res.setdefault(q, np.zeros(len(rho)))[idx] = v @ coef
        return res

    # ------------------------------------------------------------------ solve and loads
    def solve(self, case, which='t', beta=None):
        th, w, _ = self.nodes(self.Ms, self.grade != 1.0)
        cols, st = self.states(case, th)
        Vr, Vth, Vph = sphere_velocity(case, th, which)
        b_ = self.beta if beta is None else beta
        sw = np.sqrt(w)[:, None]
        fac = 1.0 if np.isinf(b_) else b_ / (1 + b_)

        def slip(ku, ks):
            return st[ku] if np.isinf(b_) else (b_ * st[ku] - st[ks]) / (1 + b_)
        spec = {'ax': [('ur', None, Vr), ('uth', 'srth', Vth)], 'sw': [('uph', 'srph', Vph)],
                'as': [('ur', None, Vr), ('uth', 'srth', Vth), ('uph', 'srph', Vph)]}[case]
        A = np.vstack([(st[ku] if ks is None else slip(ku, ks)) * sw for ku, ks, V in spec])
        b = np.concatenate([(V if ks is None else fac * V) * sw[:, 0] for ku, ks, V in spec])
        scale = np.linalg.norm(A, axis=0)
        coef, *_ = np.linalg.lstsq(A / scale, b, rcond=1e-14)
        coef = coef / scale
        return coef, np.linalg.norm(A @ coef - b) / np.linalg.norm(b)

    def loads(self, case, coef):
        """Force and torque from the surface traction, per half (graded Gauss in mu on each side of the interface)."""
        th_all, w_all, groups = self.nodes(self.Mf, True)
        cols, st = self.states(case, th_all)
        tot, parts = {}, {}
        for idx, side in groups:
            th, ww = th_all[idx], w_all[idx]
            f = {key: st[key][idx] @ coef for key in ('srr', 'srth', 'srph')}
            s, c = np.sin(th), np.cos(th)
            if case == 'ax':
                val = dict(Fz=TWO_PI * np.sum(ww * (f['srr'] * c - f['srth'] * s)))
            elif case == 'sw':
                val = dict(Tz=TWO_PI * np.sum(ww * f['srph'] * s))
            else:
                val = dict(Fx=np.pi * np.sum(ww * (f['srr'] * s + f['srth'] * c - f['srph'])),
                           Ty=np.pi * np.sum(ww * (f['srth'] - f['srph'] * c)))
            if side == 'all':
                side = 'C' if self.zc + 1 < 0 else 'P'
            parts[side] = val
            for kk, v in val.items():
                tot[kk] = tot.get(kk, 0) + v
        return tot, parts

    def bc_error(self, case, coef, which='t', beta=None, M=200):
        """Maximum boundary-condition error on a fine independent grid (relative to the sphere speed)."""
        th = np.arccos(np.linspace(-1, 1, 2 * M + 1)[1:-1])
        th = th[np.abs(np.cos(th) + self.zc) > 1e-9]
        cols, st = self.states(case, th)
        Vr, Vth, Vph = sphere_velocity(case, th, which)
        b_ = self.beta if beta is None else beta
        err = 0.0
        for ku, ks, V in (('ur', None, Vr), ('uth', 'srth', Vth), ('uph', 'srph', Vph)):
            if case == 'ax' and ku == 'uph' or case == 'sw' and ku != 'uph':
                continue
            u = st[ku] @ coef
            if ks is None or np.isinf(b_):
                e = u - V
            else:
                e = (b_ * (u - V) - st[ks] @ coef) / (1 + b_)
            err = max(err, np.max(np.abs(e)))
        return err


def resistance(split=False, betas=None, **kw):
    """Five resistance coefficients (plus the reciprocal coupling Kc2) for one parameter set.
    With betas (a sequence of slip coefficients), the geometry-dependent source fields are computed once and the
    least-squares problem is solved for each beta; each output entry is then an array over betas."""
    pb = Bisected(**kw)
    blist = [pb.beta] if betas is None else list(betas)
    names = ('Knt', 'Knr', 'Kpt', 'Kc', 'Kpr', 'Kc2')
    out = {n: [] for n in names}
    parts = {n: {'C': [], 'P': []} for n in names[:5]}
    res = {n: [] for n in ('ax', 'sw', 'as_t', 'as_r')}
    for b in blist:
        for case, which, rkey, fmap in (('ax', 't', 'ax', (('Knt', 'Fz'),)), ('sw', 't', 'sw', (('Knr', 'Tz'),)),
                                       ('as', 't', 'as_t', (('Kpt', 'Fx'), ('Kc', 'Ty'))),
                                       ('as', 'r', 'as_r', (('Kpr', 'Ty'), ('Kc2', 'Fx')))):
            c, r = pb.solve(case, which, beta=b)
            t, p = pb.loads(case, c)
            res[rkey].append(r)
            for name, comp in fmap:
                out[name].append(-t[comp])
                if name in parts:
                    for sd in ('C', 'P'):
                        parts[name][sd].append(-p[sd][comp] if sd in p else 0.0)
    if betas is None:
        out = {n: v[0] for n, v in out.items()}
        parts = {n: {sd: v[0] for sd, v in d.items()} for n, d in parts.items()}
        res = {n: v[0] for n, v in res.items()}
    else:
        out = {n: np.array(v) for n, v in out.items()}
        parts = {n: {sd: np.array(v) for sd, v in d.items()} for n, d in parts.items()}
        res = {n: np.array(v) for n, v in res.items()}
    if split:
        return out, parts, res
    return out
