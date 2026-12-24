"""Thermophoresis of an aerosol sphere between two side walls x = -h1, x = h2, above the floor (or without floor).

Assembles the sphere generators (sphere.py, thermal.py) and the wall sources (walls.py; with a floor their images
come from greens.py) into one least-squares collocation system for the temperature and one for the flow.
Wall thermal condition: 'T0' (walls at the far-field temperature, T' = 0) or 'insulated' (dT'/dn = 0).
Rigid-body unknowns of the particle: chosen by `modes` (e.g. ('Uz', 'Oy')): the particle is held on its vertical
path (Ux = 0) and is free of Fz and of the torque Ty.
"""
import numpy as np
from images import Floor
from sphere import SphereImages, sphere_points, frames, slip_rows
from thermal import ThermalSphere, far_field
from walls import WallLayout, stokeslet, source, blake_reflected
from solver import torque_row, brock


def lsq(A, B, rcond=1e-8):
    """Least squares with column equilibration; columns of (numerically) zero norm are dropped."""
    nrm = np.linalg.norm(A, axis=0)
    keep = nrm > 1e-13 * nrm.max()
    sc = np.zeros_like(nrm)
    sc[keep] = 1 / nrm[keep]
    C = np.zeros((A.shape[1],) + B.shape[1:])
    Ck, *_ = np.linalg.lstsq(A[:, keep] * sc[keep], B, rcond=rcond)
    C[keep] = Ck * (sc[keep][:, None] if B.ndim == 2 else sc[keep])
    return C



class LSQ:
    """lsq() with the SVD factorization kept, for many right-hand sides with one matrix (same cutoff rule)."""

    def __init__(self, A, rcond=1e-8):
        nrm = np.linalg.norm(A, axis=0)
        self.keep = nrm > 1e-13 * nrm.max()
        self.sc = 1 / nrm[self.keep]
        U, s, Vt = np.linalg.svd(A[:, self.keep] * self.sc, full_matrices=False)
        r = s > rcond * s[0]
        self.U, self.s, self.Vt = U[:, r], s[r], Vt[r]
        self.n = A.shape[1]

    def __call__(self, B):
        Ck = self.Vt.T @ ((self.U.T @ B) / (self.s[:, None] if B.ndim == 2 else self.s))
        C = np.zeros((self.n,) + B.shape[1:])
        C[self.keep] = Ck * (self.sc[:, None] if B.ndim == 2 else self.sc)
        return C


class Channel:
    def __init__(self, floor, h, h1, h2, kb, kp, Ct=0.0, Cm=0.0, Cs=1.17, Cb=0.0, N=10, mmax=None, d=(0, 0, 1),
                 wall_thermal='T0', layout=None, nth=None, nph=None, green=None, Cf=0.0):
        self.floor, self.h, self.h1, self.h2 = floor, h, h1, h2
        self.kp, self.Ct, self.Cm, self.Cs, self.Cb = kp, Ct, Cm, Cs, Cb
        self.Cf = Cf                        # creep along the fibres inside the bed
        self.N = N
        self.mmax = N if mmax is None else mmax
        self.d = np.asarray(d, float)
        self.wall_thermal = wall_thermal
        self.has_floor = floor.kind != 'none'
        self.th = ThermalSphere(h, kb if self.has_floor else 1.0, N, self.mmax)
        self.fl = SphereImages(floor, h, N, self.mmax)
        nth = nth or 2 * N + 4
        nph = nph or 2 * self.mmax + 3
        self.Xl, self.n = sphere_points(nth, nph)
        self.X = self.Xl + np.array([0, 0, h])[:, None]
        self.L = layout or WallLayout(h, h1, h2, floor=self.has_floor)
        self.green = green
        if floor.kind == 'brinkman' and green is None:
            raise ValueError("a floor needs a Green-function table (greens.py)")

    # ---------------------------------------------------------------- source fields
    def _pairs(self):
        S = self.L.src['X']
        return S, S * np.array([1, -1, 1])[:, None]

    def thermal_sources(self, X, grad=True):
        """T and grad T at X (3, P) of the wall heat-source pairs (with floor images). (P, S), (3, P, S)."""
        Sp, Sm = self._pairs()
        R = self.th.R if self.has_floor else 0.0
        T = np.zeros((X.shape[1], Sp.shape[1]))
        gT = np.zeros((3,) + T.shape)
        for Sx in (Sp, Sm):
            for img, fac in ((False, 1.0), (True, R)):
                if fac == 0:
                    continue
                Ss = Sx * np.array([1, 1, -1])[:, None] if img else Sx
                Rv = X[:, :, None] - Ss[:, None, :]
                r = np.sqrt(np.sum(Rv * Rv, 0))
                T += fac / r
                gT -= fac * Rv / r ** 3
        sc = self.L.src['sp']
        return T * sc, gT * sc

    def flow_sources(self, X, grad=True):
        """Velocity (3, P, C) and gradient (3, 3, P, C) of the wall force pairs (with floor images), C = 3 S."""
        Sp, Sm = self._pairs()
        P, S = X.shape[1], Sp.shape[1]
        u = np.zeros((3, P, S, 3))
        g = np.zeros((3, 3, P, S, 3)) if grad else None
        for Sx, sy in ((Sp, 1.0), (Sm, -1.0)):
            Rv = (X[:, :, None] - Sx[:, None, :]).reshape(3, -1)
            for j in range(3):
                f = np.zeros(3)
                f[j] = sy if j == 1 else 1.0
                uu, gg, _ = stokeslet(Rv, f)
                u[..., j] += uu.reshape(3, P, S)
                if grad:
                    g[..., j] += gg.reshape(3, 3, P, S)
            if self.has_floor:
                uu, gg = blake_reflected(X, Sx, sy, grad=grad)
                u += uu
                if grad:
                    g += gg
                if self.floor.kind == 'brinkman':
                    uu, gg = self.green.reflected(X, Sx, sy, grad=grad)
                    u += uu
                    if grad:
                        g += gg
        sc = self.L.src['sp'][:, None]
        u = (u * sc).reshape(3, P, 3 * S)
        if grad:
            g = (g * sc).reshape(3, 3, P, 3 * S)
        return u, g

    def creep_flow(self, X, grad=True, chunk=160):
        """Bed-creep flow at X from the solved temperature (sphere harmonics and wall heat sources)."""
        P = X.shape[1]
        u = np.zeros((3, P))
        g = np.zeros((3, 3, P))
        if (self.Cb == 0 and self.Cf == 0) or self.floor.kind != 'brinkman':
            return u, g
        from images import Field, Spec, field_values, Cache
        fl = self.floor.variant(self.Cb, self.Cf)
        order = np.argsort(np.hypot(X[0], X[1]))
        for c0 in range(0, P, chunk):
            idp = order[c0:c0 + chunk]
            Xc = X[:, idp]
            rho, phi = np.hypot(Xc[0], Xc[1]), np.arctan2(Xc[1], Xc[0])
            K = self.fl.kern(max(Xc[2].min(), 0.0), rho.max())
            cache = Cache(K, rho, phi, Xc[2])
            for m, items in self.th.floor_creep_spec(K, 1.0).items():
                cl = sum(self.a[cc] * v for cc, v in items)
                R, _ = fl.respond(Field(Spec(), Spec(), Spec(), Spec()), K,
                                          creep=Spec({(m, '+k'): (cl, 0 * cl)}))
                ur, gr, _ = field_values(R, K, rho, phi, Xc[2], grad=grad, cache=cache)
                u[:, idp] += ur[..., 0].real
                if grad:
                    g[:, :, idp] += gr[..., 0].real
        Sp, Sm = self._pairs()
        srcs = [(src, coef) for src, coef in (('heat', self.Cb), ('heatf', self.Cf)) if coef != 0]
        if len(srcs) == 2:                      # both creeps: one interpolation of the summed table
            srcs = [(self.green.combined(self.Cf / self.Cb), self.Cb)]
        for src, coef in srcs:
            w = self.q * self.L.src['sp'] * (coef / self.green.Cb)    # the table holds creep coefficient green.Cb
            for Sx in (Sp, Sm):
                uu, gg = self.green.heat_creep(X, Sx, grad=grad, src=src)
                u += uu @ w
                if grad:
                    g += gg @ w
        return u, g

    # ---------------------------------------------------------------- wall-condition rows
    def _wall_normals(self):
        k = self.L.col['kind']
        nv = np.zeros((3, len(k)))
        nv[0, k == 0] = 1.0      # left wall face, normal into the fluid (+x)
        nv[0, k == 1] = -1.0
        nv[2, k >= 2] = 1.0
        return nv

    # ---------------------------------------------------------------- thermal
    def solve_thermal(self):
        key = (self.kp, self.Ct)
        if getattr(self, '_tkey', None) == key:
            return None                                     # already solved for these thermal parameters
        self._tkey = key
        n, X = self.n, self.X
        Xw = self.L.col['X']
        Xd = self.L.lid['X']
        T, gT = self.th.gas(X)
        dT = np.einsum('ipg,ip->pg', gT, n)
        Vi, dVi = self.th.interior(n)
        Ts, gTs = self.thermal_sources(X)
        dTs = np.einsum('ips,ip->ps', gTs, n)
        Ti, gTi = far_field(self.d, X)
        dTi = np.einsum('ip,ip->p', gTi, n)
        Tw, gTw = self.th.gas(Xw)
        Tws, gTws = self.thermal_sources(Xw)
        ni, ns = Vi.shape[1], Ts.shape[1]
        if self.wall_thermal == 'T0':
            Aw = np.hstack([Tw, np.zeros((Xw.shape[1], ni)), Tws])
        else:
            nv = self._wall_normals()
            Aw = np.hstack([np.einsum('ipg,ip->pg', gTw, nv), np.zeros((Xw.shape[1], ni)),
                            np.einsum('ips,ip->ps', gTws, nv)])
        Td, _ = self.th.gas(Xd)
        Tds, _ = self.thermal_sources(Xd)
        Ad = np.hstack([Td, np.zeros((Xd.shape[1], ni)), Tds])
        A = np.vstack([np.hstack([T - self.Ct * dT, -Vi, Ts - self.Ct * dTs]),
                       np.hstack([dT, -self.kp * dVi, dTs]), Aw, Ad])
        b = np.concatenate([-(Ti - self.Ct * dTi), -dTi, np.zeros(Xw.shape[1] + Xd.shape[1])])
        c = lsq(A, b)
        self.t_res = np.linalg.norm(A @ c - b) / np.linalg.norm(b)
        ne = T.shape[1]
        self.a, self.ai, self.q = c[:ne], c[ne:ne + ni], c[ne + ni:]
        self.gradT = gT @ self.a + gTs @ self.q + gTi
        self.t_wall_res = np.max(np.abs(Aw @ c)) / max(np.max(np.abs(Ti)), 1.0)
        return c

    # ---------------------------------------------------------------- flow
    def solve(self, modes=('Uz', 'Oy'), free=None, rhs_extra=None):
        self.solve_thermal()
        n, Xl, P = self.n, self.Xl, self.n.shape[1]
        Xw = np.hstack([self.L.col['X'], self.L.lid['X']])
        Pw = Xw.shape[1]
        A = self.flow_matrix()
        et, ep = frames(n)

        def rhs_vec(V):
            return np.concatenate([np.einsum('ip,ip->p', V, n), np.einsum('ip,ip->p', V, et),
                                   np.einsum('ip,ip->p', V, ep), np.zeros(3 * Pw)])
        gsT = self.gradT - n * np.einsum('ip,ip->p', self.gradT, n)
        b0 = rhs_vec(self.Cs * gsT)
        if (self.Cb != 0 or self.Cf != 0) and self.floor.kind == 'brinkman':
            uc, gc = self.creep_flow(self.X)
            tn = np.einsum('ijp,jp->ip', gc, n) + np.einsum('jip,jp->ip', gc, n)
            wc = uc - self.Cm * tn
            ucw, _ = self.creep_flow(Xw, grad=False)
            b0 = b0 - np.concatenate([np.einsum('ip,ip->p', uc, n), np.einsum('ip,ip->p', wc, et),
                                      np.einsum('ip,ip->p', wc, ep), ucw[0], ucw[1], ucw[2]])
        if rhs_extra is not None:
            b0 = b0 + rhs_extra
        rb = {'Ux': np.array([1, 0, 0.])[:, None] + 0 * Xl, 'Uz': np.array([0, 0, 1.])[:, None] + 0 * Xl,
              'Oy': np.cross(np.array([0, 1, 0.]), Xl.T).T}
        B = np.column_stack([b0] + [rhs_vec(rb[k]) for k in modes])
        C = self.flow_lsq()(B)
        R = A @ C - B
        self.f_res = np.linalg.norm(R, axis=0) / np.maximum(np.linalg.norm(B, axis=0), 1e-300)
        G = len(self.fl.gens)
        Lc = self.loads(C[:G])
        free = free or [{'Ux': 'Fx', 'Uz': 'Fz', 'Oy': 'Ty'}[k] for k in modes]
        idx = {'Fx': 0, 'Fz': 1, 'Ty': 2}
        M = np.array([[Lc[idx[f], 1 + j] for j in range(len(modes))] for f in free])
        r = -np.array([Lc[idx[f], 0] for f in free])
        x = np.linalg.solve(M, r)
        self.C = C[:, 0] + C[:, 1:] @ x
        self.wall_res = np.max(np.abs((A @ self.C - B[:, 0] - B[:, 1:] @ x)[3 * P:]))
        return dict(zip(modes, x))

    def background_rhs(self, bg, Cw):
        """rhs_extra for solve(): the sphere sits in the wall-creep background flow Cw * bg (background.Background,
        which already satisfies the wall, strip, bed and far-field conditions), so the disturbance must cancel it
        on the sphere surface (with frictional slip). Wall and lid rows get zero."""
        n = self.n
        ub, gb = bg.velocity3d(self.X)
        ub, gb = Cw * ub, Cw * gb
        et, ep = frames(n)
        tn = np.einsum('ijp,jp->ip', gb, n) + np.einsum('jip,jp->ip', gb, n)
        wb = ub - self.Cm * tn
        Pw = self.L.col['X'].shape[1] + self.L.lid['X'].shape[1]
        return -np.concatenate([np.einsum('ip,ip->p', ub, n), np.einsum('ip,ip->p', wb, et),
                                np.einsum('ip,ip->p', wb, ep), np.zeros(3 * Pw)])

    def flow_lsq(self):
        """Cached SVD solver of the flow matrix."""
        if getattr(self, '_lsq', None) is None:
            self._lsq = LSQ(self.flow_matrix())
        return self._lsq

    def flow_matrix(self):
        """Collocation matrix of the flow problem (sphere slip rows, then wall/strip/lid velocity rows); cached."""
        if getattr(self, '_A', None) is None:
            n = self.n
            Xw = np.hstack([self.L.col['X'], self.L.lid['X']])
            u, g, _ = self.fl.fields(self.X)
            us, gs_ = self.flow_sources(self.X)
            uw, _, _ = self.fl.fields(Xw, grad=False)
            uws, _ = self.flow_sources(Xw, grad=False)
            self._A = np.vstack([np.hstack([slip_rows(u, g, n, self.Cm), slip_rows(us, gs_, n, self.Cm)])] +
                                [np.hstack([uw[i], uws[i]]) for i in range(3)])
        return self._A

    def resistance(self, U=(0, 0, 0), Om=(0, 0, 0)):
        """Isothermal resistance: sphere (frictional slip Cm) moving with U, Om; returns Fx, Fz, Ty (mu a U)."""
        n, Xl, P = self.n, self.Xl, self.n.shape[1]
        Xw = np.hstack([self.L.col['X'], self.L.lid['X']])
        A = self.flow_matrix()
        V = np.array(U, float)[:, None] + np.cross(np.array(Om, float), Xl.T).T
        et, ep = frames(n)
        b = np.concatenate([np.einsum('ip,ip->p', V, n), np.einsum('ip,ip->p', V, et),
                            np.einsum('ip,ip->p', V, ep), np.zeros(3 * Xw.shape[1])])
        c = self.flow_lsq()(b)
        self.f_res = np.linalg.norm(A @ c - b) / np.linalg.norm(b)
        self.wall_res = np.max(np.abs((A @ c - b)[3 * P:]))
        self.c_res = c
        L = self.loads(c[:len(self.fl.gens), None])[:, 0]
        return L

    def velocity(self, X, c=None):
        """Disturbance velocity (3, P) of a solution vector c (default: last resistance solution) at X."""
        c = self.c_res if c is None else c
        G = len(self.fl.gens)
        u, _, _ = self.fl.fields(X, grad=False)
        us, _ = self.flow_sources(X, grad=False)
        return np.einsum('ipg,g->ip', u, c[:G]) + np.einsum('ipg,g->ip', us, c[G:])

    def loads(self, C):
        gens, sc = self.fl.gens, self.fl.sc
        out = np.zeros((3, C.shape[1]))
        iz = gens.index(('gz', 0, 0))
        out[1] = -8 * np.pi * C[iz] * sc[iz]
        if ('gd', 1, 0) in gens:
            ix = gens.index(('gd', 1, 0))
            out[0] = -8 * np.pi * C[ix] * sc[ix]
            if not hasattr(self, '_trow'):
                self._trow = torque_row(self.fl)
            out[2] = self._trow @ C
        return out
