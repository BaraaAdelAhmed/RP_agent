"""Exact Fourier-space images of Stokes singularities at a stress-jump Brinkman floor, and harmonic images at a
conducting floor.

Coordinates in this module: the floor is z = 0, the clear fluid (viscosity 1) is z > 0 and the Brinkman bed is z < 0:
    bed:  gam lap v - ad v = grad p,  div v = 0      (gam = mu_e/mu, ad = a^2/K)
Floor conditions (velocity continuous; shear stresses with the porous-side factor gs, normal stress with gn):
    v1 = v2,
    -p1 + 2 d_z v1_z = -p2 + 2 gn d_z v2_z,
    tau1_zt - gs tau2_zt = S (v_t - surf c_t),   tau_zt = d_z v_t + d_t v_z   (t = x, y),
where c = grad_t T is the tangential temperature gradient on the floor times the creep amplitude passed to respond,
surf the surface-creep coefficient and S the stress-jump coefficient. Creep along the fibres inside the bed, with
coefficient fc (bed momentum gam lap v - ad (v - fc grad T_b) = grad p), is carried by the modified pressure
p~ = p - ad fc T_b, because T_b is harmonic; the bed modes below are written with p~, and the normal-stress condition
gains the known term ad fc T on the floor (-p1 + 2 d_z v1_z = -p~2 - ad fc T + 2 gn d_z v2_z).
With the authors' 2021 convention (EJMB/F, eta = sqrt(mu/mu~), alpha^2 = a^2 mu/(mu~ K)): gam = gs = gn = 1/eta^2,
ad = alpha^2/eta^2, S = sigma alpha/eta.

Every singular solution is written below its source in the 2-D Fourier form
    f(x) = int f^(k, z) e^{i k.x} d^2k,   f^ = e^{i m phi_k} (A + B z) e^{c z},
and a scalar with azimuthal order n evaluates to 2 pi i^n e^{i n phi} int (A + B z) e^{c z} J_n(kappa rho) kappa dkappa.
Horizontal vectors are split into the poloidal part (along k) and the toroidal part (along e_z x k).

Generators (complex, azimuthal order m >= 0, H(m, j) = D^m d_z^j (1/r), D = d_x + i d_y):
    'pot' (m, j): grad H(m, j)
    'gz'  (m, j): D^m d_z^j of the z-Stokeslet  e_z/r + z x/r^3
    'gd'  (m, j): D^(m-1) d_z^j of the Stokeslet with force (1, i, 0)   (m >= 1)
The real part of each generator is symmetric about y = 0 (v_x, v_z even, v_y odd in y).
"""
import numpy as np
from scipy.special import jv, lpmv, gammaln

TWO_PI = 2.0 * np.pi


# ============================================================================== physical-space harmonics
def _Hpos(m, j, r, mu, eph):
    """D^m d_z^j (1/r) for m, j >= 0: (-1)^n j! Pt_n^m(mu) e^{i m phi} / r^(n+1), n = m + j, Pt without CS phase."""
    n = m + j
    P = (-1.0) ** m * lpmv(m, n, mu)
    return (-1.0) ** n * np.exp(gammaln(j + 1)) * P * eph ** m / r ** (n + 1)


class Harm:
    """Cache of Hc(m, j) = D^m d_z^j (1/r) (m >= 0) or Dbar^|m| d_z^j (1/r) (m < 0) at points X (3, P) relative to
    the source, and their first and second Cartesian derivatives via the ladder D Dbar = -d_z^2 on harmonics."""

    def __init__(self, X):
        x, y, z = X
        self.r = np.sqrt(x * x + y * y + z * z)
        self.mu = np.clip(z / self.r, -1.0, 1.0)
        rho = np.hypot(x, y)
        self.eph = np.where(rho > 0, (x + 1j * y) / np.where(rho > 0, rho, 1.0), 1.0)
        self.c = {}

    def H(self, m, j):
        if j < 0:
            raise ValueError("negative z-derivative order")
        key = (m, j)
        if key not in self.c:
            v = _Hpos(abs(m), j, self.r, self.mu, self.eph)
            self.c[key] = v if m >= 0 else np.conj(v)
        return self.c[key]

    # operator terms: list of (coef, m, j)
    @staticmethod
    def _D(terms):
        out = []
        for c, m, j in terms:
            out.append((c, m + 1, j) if m >= 0 else (-c, m + 1, j + 2))
        return out

    @staticmethod
    def _B(terms):
        out = []
        for c, m, j in terms:
            out.append((c, m - 1, j) if m <= 0 else (-c, m - 1, j + 2))
        return out

    @staticmethod
    def _Z(terms):
        return [(c, m, j + 1) for c, m, j in terms]

    def _d(self, k, terms):
        if k == 0:
            return [(0.5 * c, m, j) for c, m, j in self._D(terms)] + [(0.5 * c, m, j) for c, m, j in self._B(terms)]
        if k == 1:
            return [(-0.5j * c, m, j) for c, m, j in self._D(terms)] + [(0.5j * c, m, j) for c, m, j in self._B(terms)]
        return self._Z(terms)

    def ev(self, terms):
        return sum(c * self.H(m, j) for c, m, j in terms)

    def grad(self, m, j):
        t = [(1.0, m, j)]
        return [self.ev(self._d(k, t)) for k in range(3)]

    def hess(self, m, j):
        t = [(1.0, m, j)]
        return [[self.ev(self._d(k, self._d(i, t))) for i in range(3)] for k in range(3)]


def direct(kind, m, j, X, hm=None):
    """Complex generator in physical space at X (3, P) relative to its source.
    Returns u (3, P), g (3, 3, P) with g[k][i] = d_k u_i, and p (P)."""
    hm = Harm(X) if hm is None else hm
    x, y, z = X
    P = x.shape
    zero = np.zeros(P, complex)
    if kind == 'pot':
        u = hm.grad(m, j)
        g = hm.hess(m, j)
        return np.array(u), np.array(g), zero
    if kind == 'gz':
        H = hm.H(m, j)
        gH = hm.grad(m, j)
        hH = hm.hess(m, j)
        u = [-z * gH[0], -z * gH[1], H - z * gH[2]]
        g = [[-z * hH[k][i] for i in range(3)] for k in range(3)]
        for k in range(3):
            g[k][2] = g[k][2] + gH[k]
            g[2][k] = g[2][k] - gH[k]
        if j >= 1:
            gH1 = hm.grad(m, j - 1)
            hH1 = hm.hess(m, j - 1)
            u = [u[i] - j * gH1[i] for i in range(3)]
            g = [[g[k][i] - j * hH1[k][i] for i in range(3)] for k in range(3)]
        return np.array(u), np.array(g), -2.0 * hm.H(m, j + 1)
    if kind == 'gd':
        f = (1.0, 1j, 0.0)
        w = x + 1j * y
        dw = (1.0, 1j, 0.0)
        H = hm.H(m - 1, j)
        gH = hm.grad(m - 1, j)
        hH = hm.hess(m - 1, j)
        u = [f[i] * H - w * gH[i] for i in range(3)]
        g = [[f[i] * gH[k] - dw[k] * gH[i] - w * hH[k][i] for i in range(3)] for k in range(3)]
        return np.array(u), np.array(g), -2.0 * hm.H(m, j)
    raise ValueError(kind)


# ============================================================================== spectral scalars
class Spec:
    """Sum over terms {(n, c): (A, B)} of e^{i n phi_k} (A + B z) e^{c(kappa) z}; c in {'-k', '+k', '+l'}.
    A, B have shape (Q, ncol) on the kappa nodes."""

    def __init__(self, terms=None):
        self.t = dict(terms or {})

    def __add__(self, o):
        t = dict(self.t)
        for k, (A, B) in o.t.items():
            if k in t:
                t[k] = (t[k][0] + A, t[k][1] + B)
            else:
                t[k] = (A, B)
        return Spec(t)

    def scale(self, s, shift=0):
        """Multiply by s (array (Q,1) or scalar) and by e^{i shift phi_k}."""
        return Spec({(n + shift, c): (s * A, s * B) for (n, c), (A, B) in self.t.items()})


class Kern:
    """Quadrature nodes and the exponential rates for one floor."""

    def __init__(self, kq, wq, lam):
        self.k, self.w, self.lam = kq[:, None], wq[:, None], lam[:, None]

    def rate(self, c):
        return {'-k': -self.k, '+k': self.k, '+l': self.lam}[c]


def sdz(s, K):
    """d/dz of a Spec."""
    out = {}
    for (n, c), (A, B) in s.t.items():
        a = K.rate(c)
        out[(n, c)] = (B + a * A, a * B)
    return Spec(out)


def sdx(s, K):
    return s.scale(0.5j * K.k, +1) + s.scale(0.5j * K.k, -1)


def sdy(s, K):
    return s.scale(0.5 * K.k, +1) + s.scale(-0.5 * K.k, -1)


def sderiv(s, K, k):
    return (sdx, sdy, sdz)[k](s, K)


class Field:
    """Spectral vector field: poloidal l, toroidal t, vertical zc and pressure p, all of azimuthal order m (the
    e^{i m phi_k} factor is carried by the Spec orders). Cartesian x, y follow from l, t."""

    def __init__(self, l, t, zc, p):
        self.l, self.t, self.zc, self.p = l, t, zc, p

    def cart(self):
        up = (self.l + self.t.scale(1j)).scale(0.5, +1)   # order m+1
        um = (self.l + self.t.scale(-1j)).scale(0.5, -1)  # order m-1
        ux = up + um
        uy = up.scale(-1j) + um.scale(1j)
        return [ux, uy, self.zc]


def bessel_table(nmax, x):
    """J_0..J_nmax at x (any shape) from exact top orders and downward recurrence (stable)."""
    x = np.asarray(x, float)
    out = np.empty((nmax + 1,) + x.shape)
    small = x < 1e-12
    xs = np.where(small, 1.0, x)
    top = nmax + 1
    jp = jv(top, xs)
    jc = jv(nmax, xs)
    out[nmax] = jc
    for n in range(nmax, 0, -1):
        jm = (2.0 * n / xs) * jc - jp
        out[n - 1] = jm
        jp, jc = jc, jm
    if small.any():
        out[:, small] = 0.0
        out[0][small] = 1.0
    return out


class Cache:
    """Bessel and exponential tables for one point set and one node set."""

    def __init__(self, K, rho, phi, z):
        self.K, self.rho, self.phi, self.z = K, rho, phi, z
        self.kr = np.outer(rho, K.k[:, 0])
        self.J = None
        self.E = {}
        self.ph = np.exp(1j * phi)

    def Jn(self, n):
        if self.J is None or n >= len(self.J):
            self.J = bessel_table(max(n, 8) + 4, self.kr)
        return self.J[n]

    def En(self, c):
        if c not in self.E:
            self.E[c] = np.exp(np.outer(self.z, self.K.rate(c)[:, 0])) * (self.K.k * self.K.w)[:, 0]
        return self.E[c]


def evaluate(specs, K, rho, phi, z, cache=None):
    """Evaluate a list of Specs at points (rho, phi, z) (arrays of length P). Returns list of (P, ncol) complex.
    All terms with the same (order, rate) are stacked into one real matrix product."""
    P = len(rho)
    groups = {}
    for i, s in enumerate(specs):
        for (n, c), (A, B) in s.t.items():
            groups.setdefault((n, c), []).append((i, A, B))
    C = Cache(K, rho, phi, z) if cache is None else cache
    ph = C.ph
    out = [np.zeros((P, 1), complex) for _ in specs]
    for (n, c), items in groups.items():
        M = C.Jn(abs(n)) * C.En(c)
        if n < 0 and n % 2:
            M = -M
        widths = [A.shape[1] for _, A, _ in items]
        AA = np.hstack([np.broadcast_to(A, (A.shape[0], w)) for (_, A, _), w in zip(items, widths)])
        BB = np.hstack([np.broadcast_to(B, (A.shape[0], w)) for (_, A, B), w in zip(items, widths)])
        nz = np.any(BB != 0)
        cols = np.hstack([AA.real, AA.imag] + ([BB.real, BB.imag] if nz else []))
        R = M @ cols
        W = AA.shape[1]
        val = R[:, :W] + 1j * R[:, W:2 * W]
        if nz:
            Rz = (M * z[:, None]) @ np.hstack([BB.real, BB.imag])
            val = val + Rz[:, :W] + 1j * Rz[:, W:]
        fac = (TWO_PI * (1j ** n)) * (ph ** n)[:, None]
        val = fac * val
        o = 0
        for (i, _, _), w in zip(items, widths):
            out[i] = out[i] + val[:, o:o + w]
            o += w
    return out


def field_values(F, K, rho, phi, z, grad=True, cache=None):
    """u (3, P, ncol), g (3, 3, P, ncol) with g[k][i] = d_k u_i, p (P, ncol) of a spectral Field."""
    uc = F.cart()
    specs = list(uc) + [F.p]
    if grad:
        specs += [sderiv(uc[i], K, k) for k in range(3) for i in range(3)]
    v = evaluate(specs, K, rho, phi, z, cache)
    u = np.array(v[:3])
    p = v[3]
    g = np.array(v[4:]).reshape(3, 3, *p.shape) if grad else None
    return u, g, p


# ============================================================================== incident spectra
def incident(kind, m, j, K, s):
    """Spectral Field of generator (kind, m, j) with source at height s, valid for z < s (floor coordinates).
    Common factor Hh = i^m kappa^(m+j-1) e^{kappa (z - s)} / (2 pi)."""
    k = K.k
    Hh = (1j ** m) * k ** (m + j - 1) * np.exp(-k * s) / TWO_PI     # e^{kappa z} carried by the '+k' rate
    zero = 0.0 * Hh

    def S(a, b):  # (a + b (z - s)) Hh  ->  ((a - b s) + b z) Hh
        return Spec({(m, '+k'): ((a - b * s) * Hh, b * Hh)})
    if kind == 'pot':
        return Field(S(1j * k, zero), S(zero, zero), S(k, zero), S(zero, zero))
    if kind == 'gz':
        return Field(S(-1j * j + 0 * k, -1j * k), S(zero, zero), S(1.0 - j + 0 * k, -k), S(-2 * k, zero))
    if kind == 'gd':
        return Field(S(-1j * (j + 1) / k, -1j + 0 * k), S(2.0 / k, zero), S(-j / k, -1.0 + 0 * k),
                     S(-2.0 + 0 * k, zero))
    raise ValueError(kind)


# ============================================================================== floor operator
class Floor:
    """kind: 'brinkman' (stress-jump Brinkman bed), 'rigid' (no-slip impermeable plane), 'none' (no plane)."""

    def __init__(self, kind='brinkman', gam=1.0, ad=100.0, gs=None, gn=None, S=0.0, surf=1.0, fc=0.0):
        self.kind, self.gam, self.ad, self.S = kind, gam, ad, S
        self.gs = gam if gs is None else gs
        self.gn = gam if gn is None else gn
        self.surf, self.fc = surf, fc          # creep coefficients: on the bed surface (in the jump), along fibres

    def variant(self, surf, fc):
        """The same bed with other creep coefficients (the images of the flow do not depend on them)."""
        return Floor(self.kind, self.gam, self.ad, self.gs, self.gn, self.S, surf, fc)

    @classmethod
    def faltas2021(cls, eta, alpha, sigma):
        """The authors' 2021 convention: eta = sqrt(mu/mu~), alpha^2 = a^2 mu/(mu~ K), jump sigma mu/sqrt(K)."""
        g = 1.0 / eta ** 2
        return cls('brinkman', gam=g, ad=alpha ** 2 / eta ** 2, S=sigma * alpha / eta)

    def lam(self, k):
        if self.kind != 'brinkman':
            return np.sqrt(k * k + 1.0)
        return np.sqrt(k * k + self.ad / self.gam)

    def kern(self, kq, wq):
        return Kern(kq, wq, self.lam(kq))

    def respond(self, inc, K, creep=None):
        """Reflected (clear fluid) and transmitted (bed) Fields for incident Field `inc` (valid at z = 0) and an
        optional poloidal creep amplitude Spec `creep` (order m, rate ignored: its z = 0 value is used)."""
        k, lam = K.k, K.lam
        self._k, self._lam = k, lam
        # incident values at z = 0, grouped by order
        dinc = sdz(inc.l, K), sdz(inc.t, K), sdz(inc.zc, K)

        def at0(s, n):
            A = 0.0
            for (nn, c), (a, b) in s.t.items():
                if nn == n:
                    A = A + a
            return A
        orders = sorted({n for s in (inc.l, inc.t, inc.zc, inc.p) for (n, c) in s.t}
                        | ({n for (n, c) in creep.t} if creep is not None else set()))
        R = {}
        T = {}
        for n in orders:
            il, it, iz, ip = (at0(s, n) for s in (inc.l, inc.t, inc.zc, inc.p))
            dl, dt, dz = (at0(s, n) for s in dinc)
            cl = at0(creep, n) if creep is not None else 0.0
            il, it, iz, ip, dl, dt, dz, cl = (np.broadcast_to(np.asarray(v, complex), _shape(il, it, iz, ip, dl, dt,
                                              dz, cl)) for v in (il, it, iz, ip, dl, dt, dz, cl))
            R[n], T[n] = self._solve(k, lam, il, it, iz, ip, dl, dt, dz, cl)
        return self._fields(R, T)

    def _solve(self, k, lam, il, it, iz, ip, dl, dt, dz, cl):
        nc = il.shape[1]
        if self.kind == 'none':
            z = np.zeros_like(il)
            return (z, z, z), (z, z, z)
        if self.kind == 'rigid':
            # total velocity zero: i kappa F + il = 0; -Psi - kappa F + iz = 0 -> ; -i kappa W + it = 0
            F = -il / (1j * k)
            Psi = iz - k * F
            W = it / (1j * k)
            z = np.zeros_like(il)
            return (Psi, F, W), (z, z, z)
        g, ad, gs, gn, S = self.gam, self.ad, self.gs, self.gn, self.S
        M = self.poloidal_matrix(k[:, 0], lam[:, 0])
        Ninc = -ip + 2 * dz
        Tinc = dl + 1j * k * iz
        surf, fc = getattr(self, 'surf', 1.0), getattr(self, 'fc', 0.0)
        # creep amplitude cl = i kappa T on the floor: surface creep in the jump, fibre creep in the normal stress
        rhs = np.stack([-il, -iz, -Ninc - ad * fc * cl / (1j * k), -Tinc - S * surf * cl], 1)   # (Q, 4, nc)
        sol = np.linalg.solve(M, rhs)
        Psi, F, P, G = sol[:, 0], sol[:, 1], sol[:, 2], sol[:, 3]
        # toroidal (W, Qt)
        Qt = (-k * it - dt) / (1j * k * k + 1j * gs * k * lam + 1j * S * k)
        W = Qt + it / (1j * k)
        return (Psi, F, W), (P, G, Qt)

    def poloidal_matrix(self, kk, ll):
        """The 4 x 4 floor system for the poloidal unknowns (Psi, F, P, G) at wavenumbers kk (lam = ll)."""
        ad, gs, gn, S = self.ad, self.gs, self.gn, self.S
        M = np.zeros(kk.shape + (4, 4), complex)
        M[:, 0] = np.stack([0 * kk, 1j * kk, -1j * kk, -1j * kk * ll], -1)
        M[:, 1] = np.stack([-1 + 0 * kk, -kk, -kk, -kk * kk], -1)
        M[:, 2] = np.stack([2 * kk, 2 * kk * kk, -(ad + 2 * gn * kk * kk), -2 * gn * ll * kk * kk], -1)
        M[:, 3] = np.stack([0 * kk, -2j * kk * kk, -1j * gs * kk * 2 * kk - 1j * S * kk,
                            -1j * gs * kk * (ll * ll + kk * kk) - 1j * S * kk * ll], -1)
        return M

    def toroidal_denominator(self, kk, ll):
        return kk * kk + self.gs * kk * ll + self.S * kk

    def _fields(self, R, T):
        refl = [dict(), dict(), dict(), dict()]
        bed = [dict(), dict(), dict(), dict()]
        for n in R:
            Psi, F, W = R[n]
            z = 0 * Psi
            # reflected:  l = i k (z Psi + F), t = -i k W, zc = -Psi - k F - k z Psi, p = -2 k Psi   (e^{-k z})
            refl[0][(n, '-k')] = (1j * self._k * F, 1j * self._k * Psi)
            refl[1][(n, '-k')] = (-1j * self._k * W, z)
            refl[2][(n, '-k')] = (-Psi - self._k * F, -self._k * Psi)
            refl[3][(n, '-k')] = (-2 * self._k * Psi, z)
            P, G, Qt = T[n]
            # bed: l = i k P e^{kz} + i k lam G e^{lz}; t = -i k Q e^{lz}; zc = k P e^{kz} + k^2 G e^{lz};
            #      p = -ad P e^{kz}
            bed[0][(n, '+k')] = (1j * self._k * P, z)
            bed[0][(n, '+l')] = (1j * self._k * self._lam * G, z)
            bed[1][(n, '+l')] = (-1j * self._k * Qt, z)
            bed[2][(n, '+k')] = (self._k * P, z)
            bed[2][(n, '+l')] = (self._k ** 2 * G, z)
            bed[3][(n, '+k')] = (-self.ad * P, z)
        return Field(*[Spec(d) for d in refl]), Field(*[Spec(d) for d in bed])


def _shape(*a):
    return np.broadcast_shapes(*[np.shape(v) for v in a])


# ============================================================================== quadrature
def nodes(s_min, n_pow, rho_max=1.0, panel_osc=1.5, per_panel=16, tail=36.0):
    """Composite Gauss-Legendre nodes on [0, kmax] for integrands ~ kappa^n_pow e^{-kappa s_min} J(kappa rho)."""
    kmax = (n_pow + 2 + tail + 8 * np.sqrt(n_pow + 2)) / s_min
    width = min(1.0 / s_min, panel_osc * TWO_PI / max(rho_max, 1e-9))
    npan = int(np.ceil(kmax / width))
    xg, wg = np.polynomial.legendre.leggauss(per_panel)
    e = np.linspace(0, kmax, npan + 1)
    a, b = e[:-1, None], e[1:, None]
    return (0.5 * (b - a) * xg + 0.5 * (a + b)).ravel(), (0.5 * (b - a) * wg).ravel()
