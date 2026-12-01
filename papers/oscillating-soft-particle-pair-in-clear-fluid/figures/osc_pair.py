r"""Two-frame boundary-collocation solver for two coaxial soft particles (slip core + unsteady-Brinkman shell whose
matrix oscillates with the core) performing small-amplitude rectilinear oscillations along their line of centres in an
unbounded clear viscous fluid (unsteady Stokes), with the Ochoa-Tapia--Whitaker stress jump at each shell surface.

Time dependence Re[(.) exp(-i omega t)].  Dimensionless: lengths / b1, velocities / U1, viscosity mu (fluid) = 1.
Exterior:  (lap - lam^2) u = grad p,                 lam^2   = -i Wo^2,          Re lam > 0.
Shell k:   (lap - al_k^2) u = grad p_k / mu_k - alD_k^2 U_k e_z,
           al_k^2 = alD_k^2 + lam^2,  alD_k^2 = phi_k / K_k (Darcy part, in units of b1^-2),  mu_k = 1/phi_k.
Core k:    u_r = U_k cos th ;  u_th + U_k sin th = (lam_k a_k / mu_k) tau_rth   (Navier slip, lam_k = mu_k/(a_k beta_k)).
Surface b_k: continuity of u_r, u_th, tau_rr ;  tau_krth - tau_rth = (xi/sqrt K_k)(u_th + U_k sin th)  (jump on the
           velocity relative to the oscillating matrix; jump='absolute' reproduces the u_th form of the guide papers).
Force: F_k = lam^2 [ 2 pi A^(3)_k2 + \oint z u_r dS ]  (oscillatory force theorem) and by direct quadrature.
"""
import numpy as np
from scipy.special import kve, ive, eval_legendre, roots_legendre


def G(n, z):
    return (eval_legendre(n - 2, z) - eval_legendre(n, z)) / (2 * n - 1)


def csqrt(z):
    """square root with positive real part"""
    s = np.sqrt(complex(z))
    return s if s.real >= 0 else -s


def mode(kind, n, r, al, rref):
    """f, f', f'' and pressure factor pc (p = mu al^2 pc P_{n-1}) for psi = f(r) G_n.
    Bessel modes are normalised by their value at rref (exponentially scaled, complex arguments allowed)."""
    if kind == 'rn':
        return r**n / rref**n, n * r**(n - 1) / rref**n, n * (n - 1) * r**(n - 2) / rref**n, r**(n - 1) / (n - 1) / rref**n
    if kind == 'r1n':
        s = rref**(n - 1)
        return r**(1 - n) * s, (1 - n) * r**(-n) * s, n * (n - 1) * r**(-n - 1) * s, -r**(-n) / n * s
    nu = n - 0.5
    if kind == 'K':
        sc = np.exp(-al * (r - rref)) / kve(nu, al * rref) / np.sqrt(rref)
        Kn, Kp = kve(nu, al * r) * sc, kve(nu + 1, al * r) * sc
        f = np.sqrt(r) * Kn; fp = (n * Kn - al * r * Kp) / np.sqrt(r)
    else:
        sc = np.exp(np.real(al) * (r - rref)) / ive(nu, al * rref) / np.sqrt(rref)   # ive = iv exp(-|Re z|)
        In, Ip = ive(nu, al * r) * sc, ive(nu + 1, al * r) * sc
        f = np.sqrt(r) * In; fp = (n * In + al * r * Ip) / np.sqrt(r)
    fpp = (n * (n - 1) / r**2 + al**2) * f
    return f, fp, fpp, 0.0


def fields(kind, n, r, th, al, mu, rref):
    """u_r, u_th, tau_rr, tau_rth, tau_thth for psi = f(r) G_n(cos th) (frame-local)."""
    f, fp, fpp, pc = mode(kind, n, r, al, rref)
    z = np.cos(th); s = np.sin(th)
    P = eval_legendre(n - 1, z); g = G(n, z)
    p = mu * al**2 * pc * P
    ur = -f * P / r**2
    ut = fp * g / (r * s)
    trt = mu * g / (r * s) * (fpp - 2 * fp / r + n * (n - 1) * f / r**2)
    trr = -p - 2 * mu * (fp / r**2 - 2 * f / r**3) * P
    ttt = -p + 2 * mu / r**2 * (fp * (P - z * g / (1 - z**2)) - f * P / r)
    return np.array([ur, ut, trr, trt, ttt])


def rotate(F, c, s):
    ur, ut, trr, trt, ttt = F
    return np.array([c * ur + s * ut, -s * ur + c * ut,
                     c * c * trr + 2 * c * s * trt + s * s * ttt,
                     c * s * (ttt - trr) + (c * c - s * s) * trt])


SHELL = ['rn', 'r1n', 'K', 'I']
EXT = ['r1n', 'K']


class Pair:
    """Geometry/material of the pair; solve() for given complex velocities (U1, U2)."""

    def __init__(self, Wo, delta, a1=0.5, a2=0.5, b2=1.0, alD1=5.0, alD2=5.0, lam1=0.0, lam2=0.0, xi=0.0,
                 phi1=None, phi2=None, gamma=0.05, N=24, single=False, jump='relative', finert=1.0):
        self.Wo = Wo
        self.lam = csqrt(-1j * Wo**2)                       # exterior screening parameter
        self.b = [1.0, b2]; self.a = [a1, a2]
        self.alD = [alD1, alD2]
        self.phi = [phi1 if phi1 is not None else 1 / (1 + gamma * alD1),
                    phi2 if phi2 is not None else 1 / (1 + gamma * alD2)]
        self.mu = [1 / p for p in self.phi]
        self.finert = finert   # pore-fluid inertia = finert * rho/eps (model: 1; sensitivity: eps, eps^2)
        self.al = [csqrt(alD1**2 + finert * self.lam**2), csqrt(alD2**2 + finert * self.lam**2)]
        self.sl = [lam1, lam2]
        self.J = [xi * alD1 / np.sqrt(self.phi[0]), xi * alD2 / np.sqrt(self.phi[1])]
        self.single = single
        self.jump = jump
        self.h = (1.0 + b2) / delta if not single else np.inf
        self.N = N

    # unknown layout: particle k block of 6N (shell A,B,C,D ; ext A3,B3) then c1, c2
    def idx(self, k, t, n):
        return 6 * self.N * k + t * self.N + (n - 2)

    def rref(self, kind, k):
        return {'rn': self.b[k], 'r1n': self.a[k], 'K': self.a[k], 'I': self.b[k]}[kind]

    def solve(self, U):
        N = self.N; M = N + 1
        th = np.pi * (np.arange(1, M + 1) - 0.5) / M
        nU = 12 * N + 2
        parts = [0, 1] if not self.single else [0]
        A = np.zeros((12 * M, nU), complex); R = np.zeros(12 * M, complex)
        row = 0
        for k in parts:
            j = 1 - k
            zk = 0.0 if k == 0 else self.h; zj = self.h if k == 0 else 0.0
            mk, a, b, al = self.mu[k], self.a[k], self.b[k], self.al[k]
            for t in th:
                ct, st = np.cos(t), np.sin(t)
                for ti, kd in enumerate(SHELL):                     # core
                    for n in range(2, N + 2):
                        F = fields(kd, n, a, t, al, mk, self.rref(kd, k))
                        A[row, self.idx(k, ti, n)] = F[0]
                        A[row + 1, self.idx(k, ti, n)] = F[1] - self.sl[k] * a / mk * F[3]
                R[row] = U[k] * ct; R[row + 1] = -U[k] * st
                row += 2
                for ti, kd in enumerate(SHELL):                     # shell side of r = b
                    for n in range(2, N + 2):
                        F = fields(kd, n, b, t, al, mk, self.rref(kd, k))
                        c = self.idx(k, ti, n)
                        A[row, c] += F[0]; A[row + 1, c] += F[1]
                        A[row + 2, c] += F[2]; A[row + 3, c] += F[3] - self.J[k] * F[1]
                A[row + 2, 12 * N + k] = -1.0                       # pressure constant c_k in tau_krr
                for ti, kd in enumerate(EXT):                       # exterior, self frame
                    for n in range(2, N + 2):
                        F = fields(kd, n, b, t, self.lam, 1.0, b)
                        c = self.idx(k, 4 + ti, n)
                        A[row:row + 4, c] -= F[:4]
                if not self.single:                                 # exterior, neighbour frame
                    x = b * st; zg = zk + b * ct
                    rj = np.hypot(x, zg - zj); tj = np.arctan2(x, zg - zj)
                    cr, sr = np.cos(t - tj), np.sin(t - tj)
                    for ti, kd in enumerate(EXT):
                        for n in range(2, N + 2):
                            Fo = rotate(fields(kd, n, rj, tj, self.lam, 1.0, self.b[j]), cr, sr)
                            A[row:row + 4, self.idx(j, 4 + ti, n)] -= Fo
                # oscillating shell matrix: tau_krr contains -mu_k alD^2 U_k r cos th  -> RHS
                R[row + 2] = mk * self.alD[k]**2 * U[k] * b * ct
                if self.jump == 'relative':   # jump acts on u_th - (matrix velocity)_th = u_th + U_k sin th
                    R[row + 3] = self.J[k] * U[k] * st
                row += 4
        if self.single:
            keep = [i for i in range(nU) if i < 6 * N or i == 12 * N]
            A = A[:6 * M][:, keep]; R = R[:6 * M]
        cn = np.linalg.norm(A, axis=0); cn[cn == 0] = 1
        rn = np.linalg.norm(A, axis=1); rn[rn == 0] = 1
        As = A / rn[:, None] / cn[None, :]
        x = np.linalg.lstsq(As, R / rn, rcond=None)[0] / cn
        if self.single:
            full = np.zeros(nU, complex); full[keep] = x; x = full
        self.x = x; self.U = U
        self.resid = np.linalg.norm(A @ (x if not self.single else x[keep]) - R) / np.linalg.norm(R)
        return x

    # ------------------------------------------------------------ evaluation of the fields
    def exterior(self, k, r, t):
        """exterior field (u_r,u_th,trr,trt,ttt) at a point given in frame k (sum of both frames)."""
        N = self.N; out = np.zeros(5, complex)
        zk = 0.0 if k == 0 else self.h
        for m in ([0, 1] if not self.single else [0]):
            zm = 0.0 if m == 0 else self.h
            if m == k:
                rm, tm, c, s = r, t, 1.0, 0.0
            else:
                x = r * np.sin(t); zg = zk + r * np.cos(t)
                rm = np.hypot(x, zg - zm); tm = np.arctan2(x, zg - zm)
                c, s = np.cos(t - tm), np.sin(t - tm)
            for ti, kd in enumerate(EXT):
                for n in range(2, N + 2):
                    F = fields(kd, n, rm, tm, self.lam, 1.0, self.b[m])
                    if m != k:
                        F = np.concatenate([rotate(F, c, s), [0]])
                    out += self.x[self.idx(m, 4 + ti, n)] * F
        return out

    def shell(self, k, r, t):
        N = self.N; out = np.zeros(5, complex)
        for ti, kd in enumerate(SHELL):
            for n in range(2, N + 2):
                out += self.x[self.idx(k, ti, n)] * fields(kd, n, r, t, self.al[k], self.mu[k], self.rref(kd, k))
        out[2] += -self.mu[k] * self.alD[k]**2 * self.U[k] * r * np.cos(t) - self.x[12 * self.N + k]
        return out

    def force_theorem(self, k):
        """F_k = lam^2 [2 pi A_k2 + oint z u_r dS], with the flux term from the n = 2 shell modes."""
        N = self.N; n = 2; b = self.b[k]
        # coefficient of r^{-1} G_2 in the exterior (frame k): mode r1n normalised by rref=b -> f = r^{-1} b
        A3 = self.x[self.idx(k, 4, n)] * b
        # oint z u_r dS over r=b using the shell field (u_r continuous): only n = 2 survives -> -(4 pi/3) psi_2(b)
        psi2 = sum(self.x[self.idx(k, ti, n)] * mode(kd, n, b, self.al[k], self.rref(kd, k))[0]
                   for ti, kd in enumerate(SHELL))
        flux = -4 * np.pi / 3 * b * psi2
        return self.lam**2 * (2 * np.pi * A3 + flux)

    def flux_b(self, k):
        """oint_{r=b_k} z u_r dS (volume flux moment through the outer sphere), from the n = 2 shell modes."""
        b = self.b[k]
        psi2 = sum(self.x[self.idx(k, ti, 2)] * mode(kd, 2, b, self.al[k], self.rref(kd, k))[0]
                   for ti, kd in enumerate(SHELL))
        return -4 * np.pi / 3 * b * psi2

    def force_solid(self, k):
        """hydrodynamic force on the solid parts (core + shell matrix) of particle k:
        traction on r = b_k minus the rate of change of the pore-fluid momentum in the shell,
        F_s = F_b - mu_k lam^2 int_shell u_z dV,  int_shell u_z dV = flux_b - (4 pi/3) a^3 U_k."""
        Vu = self.flux_b(k) - 4 * np.pi / 3 * self.a[k]**3 * self.U[k]
        return self.force_theorem(k) - self.finert * self.mu[k] * self.lam**2 * Vu

    def force_quad(self, k, side='ext', nq=200):
        """axial force by quadrature of the traction on r = b_k: exterior field, or shell field + jump term."""
        xg, wg = roots_legendre(nq)
        t = np.arccos(xg); b = self.b[k]; F = 0
        for tt, w in zip(t, wg):
            if side == 'ext':
                ur, ut, trr, trt, _ = self.exterior(k, b, tt)
            else:
                ur, ut, trr, trt, _ = self.shell(k, b, tt)
                trt = trt - self.J[k] * (ut + (self.U[k] * np.sin(tt) if self.jump == 'relative' else 0))
            F += w * (trr * np.cos(tt) - trt * np.sin(tt))
        return 2 * np.pi * b**2 * F


def impedance(Wo, delta, **kw):
    """Z (2x2) with F_k = -sum_j Z_kj U_j, normalised by 6 pi mu b1."""
    P = Pair(Wo, delta, **kw)
    Z = np.zeros((2, 2), complex)
    for j in range(2):
        U = [0, 0]; U[j] = 1.0
        P.solve(U)
        for k in range(2):
            Z[k, j] = -P.force_solid(k) / (6 * np.pi)
    return Z


def single_Z(Wo, k=0, **kw):
    P = Pair(Wo, 0.5, single=True, N=kw.pop('N', 4), **kw)
    if k == 1:   # use particle-2 properties as particle 1
        raise NotImplementedError
    P.solve([1.0, 0.0])
    return -P.force_solid(0) / (6 * np.pi)
