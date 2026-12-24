"""Thermophoresis of an aerosol sphere above a stress-jump Brinkman bed (no side walls in this module).

Floor coordinates: bed surface z = 0, sphere centre (0, 0, h), radius 1. Velocities in units of nu E / T0, so the
particle creep is Cs grad_s T, the bed creep Cb grad_s T, temperatures in units of E a.
Particle: T - Tp = Ct dT/dr, dT/dr = kp dTp/dr; v.n = (U + Om x r).n,
          (v - Cm tau.n)_t = (U + Om x r)_t + Cs (grad_s T)   (Ct = C_t Kn, Cm = C_m Kn).
Bed: images.Floor with the creep amplitude Cb grad_s T on the floor.
"""
import numpy as np
from images import Floor, Field, Spec, Harm, direct, field_values, Cache
from sphere import SphereImages, sphere_points, frames, slip_rows
from thermal import ThermalSphere, far_field


def brock(kp, Cs=1.17, Ct=0.0, Cm=0.0):
    """Unbounded thermophoretic speed in units of nu E/T0 (Brock form with the frictional slip used here)."""
    return 2 * Cs * (1 + kp * Ct) / ((1 + 2 * Cm) * (2 + kp + 2 * kp * Ct))


class Thermophoresis:
    def __init__(self, floor, h, kb, kp, Ct=0.0, Cm=0.0, Cs=1.17, Cb=0.0, N=12, mmax=None, d=(0, 0, 1),
                 nth=None, nph=None, Cf=0.0):
        self.floor, self.h, self.kp, self.Ct, self.Cm, self.Cs, self.Cb = floor, h, kp, Ct, Cm, Cs, Cb
        self.Cf = Cf                        # creep along the fibres inside the bed
        self.N = N
        self.mmax = N if mmax is None else mmax
        self.d = np.asarray(d, float)
        self.th = ThermalSphere(h, kb, N, self.mmax)
        self.fl = SphereImages(floor, h, N, self.mmax)
        nth = nth or 2 * N + 4
        nph = nph or 2 * self.mmax + 3
        self.Xl, self.n = sphere_points(nth, nph)
        self.X = self.Xl + np.array([0, 0, h])[:, None]

    # ------------------------------------------------------------------ thermal
    def solve_thermal(self):
        n, X = self.n, self.X
        T, gT = self.th.gas(X)
        dT = np.einsum('ipg,ip->pg', gT, n)
        Vi, dVi = self.th.interior(n)
        Ti, gTi = far_field(self.d, X)
        dTi = np.einsum('ip,ip->p', gTi, n)
        A = np.block([[T - self.Ct * dT, -Vi], [dT, -self.kp * dVi]])
        b = np.concatenate([-(Ti - self.Ct * dTi), -dTi])
        sc = 1 / np.maximum(np.linalg.norm(A, axis=0), 1e-300)
        c, *_ = np.linalg.lstsq(A * sc, b, rcond=None)
        c *= sc
        self.t_res = np.linalg.norm(A @ c - b) / np.linalg.norm(b)
        ne = T.shape[1]
        self.a, self.b = c[:ne], c[ne:]
        self.gradT = gT @ self.a + gTi                      # (3, P) total gas gradient on the sphere
        return self.a

    # ------------------------------------------------------------------ bed creep flow
    def creep_field(self, X, K=None, grad=True):
        """Velocity (and gradient) of the flow driven by the bed creep, at floor-coordinate points X."""
        P = X.shape[1]
        if (self.Cb == 0 and self.Cf == 0) or self.floor.kind != 'brinkman':
            return np.zeros((3, P)), np.zeros((3, 3, P)), np.zeros(P)
        rho = np.hypot(X[0], X[1])
        phi = np.arctan2(X[1], X[0])
        K = K or self.fl.kern(max(X[2].min(), 0.0), rho.max())
        cs = self.th.floor_creep_spec(K, 1.0)
        fl = self.floor.variant(self.Cb, self.Cf)
        u = np.zeros((3, P), complex)
        g = np.zeros((3, 3, P), complex)
        p = np.zeros(P, complex)
        cache = Cache(K, rho, phi, X[2])
        for m, items in cs.items():
            cl = sum(self.a[c] * v for c, v in items)
            empty = Field(Spec(), Spec(), Spec(), Spec())
            R, _ = fl.respond(empty, K, creep=Spec({(m, '+k'): (cl, 0 * cl)}))
            ur, gr, pr = field_values(R, K, rho, phi, X[2], grad=grad, cache=cache)
            u += ur[..., 0]
            p += pr[:, 0]
            if grad:
                g += gr[..., 0]
        return u.real, g.real, p.real

    # ------------------------------------------------------------------ flow
    def solve(self, modes=('Uz',), free=None):
        """modes: rigid-body unknowns among 'Ux', 'Uz', 'Oy' (velocity of the centre, rotation about y).
        free: the matching force/torque-free conditions (default: Fz for Uz, Fx for Ux, Ty for Oy).
        Returns dict of the unknowns."""
        self.solve_thermal()
        n, Xl = self.n, self.Xl
        u, g, p = self.fl.fields(self.X)
        A = slip_rows(u, g, n, self.Cm)
        et, ep = frames(n)
        P = n.shape[1]

        def rhs_vec(V):
            return np.concatenate([np.einsum('ip,ip->p', V, n), np.einsum('ip,ip->p', V, et),
                                   np.einsum('ip,ip->p', V, ep)])
        # slip forcing: particle creep and the bed-creep flow (moved to the right side)
        gs = self.gradT - n * np.einsum('ip,ip->p', self.gradT, n)
        uc, gc, _ = self.creep_field(self.X)
        tn = np.einsum('ijp,jp->ip', gc, n) + np.einsum('jip,jp->ip', gc, n)
        wc = uc - self.Cm * tn
        b0 = rhs_vec(self.Cs * gs) - np.concatenate([np.einsum('ip,ip->p', uc, n), np.einsum('ip,ip->p', wc, et),
                                                    np.einsum('ip,ip->p', wc, ep)])
        rb = {'Ux': np.array([1, 0, 0.])[:, None] + 0 * Xl, 'Uz': np.array([0, 0, 1.])[:, None] + 0 * Xl,
              'Oy': np.cross(np.array([0, 1, 0.]), Xl.T).T}
        B = np.column_stack([b0] + [rhs_vec(rb[k]) for k in modes])
        sc = 1 / np.maximum(np.linalg.norm(A, axis=0), 1e-300)
        C, *_ = np.linalg.lstsq(A * sc, B, rcond=None)
        C = C * sc[:, None]
        self.f_res = np.linalg.norm(A @ C - B, axis=0) / np.linalg.norm(B, axis=0)
        L = self.loads(C)                                 # (3 loads: Fx, Fz, Ty) x columns
        free = free or [{'Ux': 'Fx', 'Uz': 'Fz', 'Oy': 'Ty'}[k] for k in modes]
        idx = {'Fx': 0, 'Fz': 1, 'Ty': 2}
        M = np.array([[L[idx[f], 1 + j] for j in range(len(modes))] for f in free])
        r = -np.array([L[idx[f], 0] for f in free])
        x = np.linalg.solve(M, r)
        self.C = C[:, 0] + C[:, 1:] @ x
        return dict(zip(modes, x))

    def loads(self, C):
        """Fx, Fz, Ty (units mu a (nu E/T0)) of the solution columns C, from the singular sphere generators only
        (image and creep fields are regular inside the sphere and carry no load). Torque by quadrature of the
        direct fields."""
        gens = self.fl.gens
        sc = self.fl.sc
        out = np.zeros((3, C.shape[1]))
        iz = gens.index(('gz', 0, 0))
        out[1] = -8 * np.pi * C[iz] * sc[iz]
        if ('gd', 1, 0) in gens:
            ix = gens.index(('gd', 1, 0))
            out[0] = -8 * np.pi * C[ix] * sc[ix]
            out[2] = self.torque_rows() @ C
        return out

    def torque_rows(self):
        if not hasattr(self, '_trow'):
            self._trow = torque_row(self.fl)
        return self._trow


def torque_row(fl):
    """Torque T_y on the sphere per unit coefficient of each generator (quadrature of the direct traction)."""
    mu, w = np.polynomial.legendre.leggauss(24)
    th = np.arccos(mu)
    nph = 8
    ph = 2 * np.pi * np.arange(nph) / nph
    T_, P_ = np.meshgrid(th, ph, indexing='ij')
    W = (w[:, None] * np.ones_like(P_) * 2 * np.pi / nph).ravel()
    nq = np.array([np.sin(T_) * np.cos(P_), np.sin(T_) * np.sin(P_), np.cos(T_)]).reshape(3, -1)
    row = np.zeros(len(fl.gens))
    hm = Harm(nq)
    for c, (kind, m, j) in enumerate(fl.gens):
        if m not in (1,):
            continue
        ud, gd, pd = direct(kind, m, j, nq, hm)
        gd, pd = gd.real, pd.real
        tr = -pd * nq + np.einsum('kip,kp->ip', gd, nq) + np.einsum('ikp,kp->ip', gd, nq)
        row[c] = (np.cross(nq.T, tr.T).T[1] * W).sum() * fl.sc[c]
    return row


def resistance(floor, h, N, mmax, slip=0.0, U=(0, 0, 0), Om=(0, 0, 0), nth=None, nph=None):
    """Force (Fx, Fz) and torque Ty on a sphere with frictional slip coefficient `slip` (= 1/beta*) moving with U
    and Om above the floor (no creep). Units mu a U. Returns (Fx, Fz, Ty, residual)."""
    fl = SphereImages(floor, h, N, mmax)
    nth = nth or 2 * N + 4
    nph = nph or 2 * mmax + 3
    Xl, n = sphere_points(nth, nph)
    u, g, p = fl.fields(Xl + np.array([0, 0, h])[:, None])
    A = slip_rows(u, g, n, slip)
    V = np.array(U, float)[:, None] + np.cross(np.array(Om, float), Xl.T).T
    et, ep = frames(n)
    b = np.concatenate([np.einsum('ip,ip->p', V, n), np.einsum('ip,ip->p', V, et), np.einsum('ip,ip->p', V, ep)])
    sc = 1 / np.maximum(np.linalg.norm(A, axis=0), 1e-300)
    c, *_ = np.linalg.lstsq(A * sc, b, rcond=None)
    c = c * sc
    res = np.linalg.norm(A @ c - b) / np.linalg.norm(b)
    iz = fl.gens.index(('gz', 0, 0))
    Fz = -8 * np.pi * c[iz] * fl.sc[iz]
    Fx = Ty = 0.0
    if ('gd', 1, 0) in fl.gens:
        ix = fl.gens.index(('gd', 1, 0))
        Fx = -8 * np.pi * c[ix] * fl.sc[ix]
        Ty = torque_row(fl) @ c
    return Fx, Fz, Ty, res
