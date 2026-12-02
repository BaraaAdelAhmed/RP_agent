"""Thermophoresis of two aerosol spheres side by side (gradient normal to the line of centres).

Two-frame multipole boundary collocation for
  * the temperature field (Laplace inside and outside, temperature jump, flux continuity),
  * the Stokes flow with thermal creep, frictional slip and thermal-stress slip,
  * the freely suspended pair (each sphere force- and torque-free) and the rigid doublet.

Dimensionless variables: lengths / a1, temperature disturbance / (E_inf a1), velocities / (nu E_inf / T0),
stresses / (mu nu E_inf / (T0 a1)).  Sphere 1 is centred at the origin, sphere 2 at (0, 0, d); the imposed
temperature is T = -x.  Slip condition on sphere i (n = outward normal, P = I - n n):
  u = U_i e_x + Om_i e_y x (X - O_i) + Cs_i P.grad T + Cm_i Kn_1 P.(Pi.n) - Cm_i Ch_i Kn_1 P.(grad grad T).n
Temperature jump: T_gas - T_i = Ct_i Kn_1 dT/dn ;  flux: k_i* dT_i/dn = dT/dn.
(Kn_1 = l / a1: the jump and slip lengths are Ct_i l and Cm_i l for both spheres, same gas.)
"""
import numpy as np
from scipy.special import lpmv
import basis_fields as bf

PHI0 = np.pi / 4  # collocation meridian: both cos(phi) and sin(phi) parts are non-zero


# ----------------------------------------------------------------------------------------------- geometry helpers
def legendre1(nmax, theta):
    """F[n-1] = P_n^1(cos theta), F1[n-1] = dF/dtheta for n = 1..nmax (any sign convention, used consistently)."""
    z = np.cos(theta)
    s = np.sin(theta)
    P = np.array([lpmv(1, n, z) for n in range(0, nmax + 1)])  # P[0] = 0
    n = np.arange(1, nmax + 1)[:, None]
    F = P[1:]
    # (z^2 - 1) dP_n^1/dz = n z P_n^1 - (n + 1) P_{n-1}^1 ;  dF/dtheta = -sin(theta) dP/dz
    F1 = (n * z * F - (n + 1) * P[:-1]) / s
    return F, F1


def sph_basis(theta, phi):
    st, ct, sp_, cp = np.sin(theta), np.cos(theta), np.sin(phi), np.cos(phi)
    er = np.stack([st * cp, st * sp_, ct], -1)
    et = np.stack([ct * cp, ct * sp_, -st], -1)
    ep = np.stack([-sp_, cp, np.zeros_like(st)], -1)
    return er, et, ep


def to_local(X, O):
    Y = X - O
    r = np.linalg.norm(Y, axis=-1)
    theta = np.arccos(np.clip(Y[..., 2] / r, -1, 1))
    phi = np.arctan2(Y[..., 1], Y[..., 0])
    return r, theta, phi


def vec_cart(c, theta, phi, keys=('ur', 'ut', 'up')):
    """Cartesian vector from cos/sin-phi amplitudes (arrays shape (N, K))."""
    er, et, ep = sph_basis(theta, phi)
    cp, sp_ = np.cos(phi), np.sin(phi)
    return (c[keys[0]][..., None] * cp[..., None] * er + c[keys[1]][..., None] * cp[..., None] * et
            + c[keys[2]][..., None] * sp_[..., None] * ep)


def ten_cart(c, theta, phi, pre):
    er, et, ep = sph_basis(theta, phi)
    cp, sp_ = np.cos(phi)[..., None, None], np.sin(phi)[..., None, None]
    o = lambda a, b: a[..., :, None] * b[..., None, :]
    T = (c[pre + 'rr'][..., None, None] * cp * o(er, er) + c[pre + 'tt'][..., None, None] * cp * o(et, et)
         + c[pre + 'pp'][..., None, None] * cp * o(ep, ep)
         + c[pre + 'rt'][..., None, None] * cp * (o(er, et) + o(et, er))
         + c[pre + 'rp'][..., None, None] * sp_ * (o(er, ep) + o(ep, er))
         + c[pre + 'tp'][..., None, None] * sp_ * (o(et, ep) + o(ep, et)))
    return T


def colloc_theta(K, gap_at_zero=True, cluster=0.0):
    """K collocation angles in (0, pi): Gauss-Legendre nodes in cos(theta); optional clustering towards the gap."""
    x, _ = np.polynomial.legendre.leggauss(K)
    x = np.sort(x)[::-1]  # theta increasing
    if cluster > 0:  # map x in (-1,1) -> denser near x = +1 (theta = 0)
        x = 1 - (1 - x) ** (1 + cluster) / 2 ** cluster
    th = np.arccos(x)
    return th if gap_at_zero else np.pi - th[::-1]


# ----------------------------------------------------------------------------------------------- the solver
class Pair:
    def __init__(self, a2=1.0, d=3.0, k=(1.0, 1.0), Kn=0.05, Ct=(2.18, 2.18), Cm=(1.14, 1.14), Cs=(1.17, 1.17),
                 Ch=(0.0, 0.0), N=20, K=None, cluster=0.0, single=False):
        self.a = np.array([1.0, a2])
        self.d = d
        self.O = np.array([[0, 0, 0.0], [0, 0, d]])
        self.k, self.Kn = np.array(k, float), Kn
        self.Ct, self.Cm, self.Cs, self.Ch = map(lambda v: np.array(v, float), (Ct, Cm, Cs, Ch))
        self.N = N
        self.K = K or 2 * N
        self.cluster = cluster
        self.single = single  # True: sphere 1 alone (validation)
        self.ns = 1 if single else 2
        self.th = [colloc_theta(self.K, gap_at_zero=True, cluster=cluster),
                   colloc_theta(self.K, gap_at_zero=False, cluster=cluster)]
        self.X, self.nrm, self.et, self.ep = [], [], [], []
        for i in range(2):
            ph = np.full(self.K, PHI0)
            er, et, ep = sph_basis(self.th[i], ph)
            self.X.append(self.O[i] + self.a[i] * er)
            self.nrm.append(er); self.et.append(et); self.ep.append(ep)
        self._thermal()
        self._flow()

    # ---- basis evaluation of frame j at points X (K,3): returns dict of Cartesian arrays with leading axis n
    def _eval_temp(self, j, X, kind):
        r, th, ph = to_local(X, self.O[j])
        F, F1 = legendre1(self.N, th)
        n = np.arange(1, self.N + 1)[:, None]
        rs = r[None, :] / self.a[j]  # scaled radius: column scaling (r/a_j)^(-n-1) or (r/a_j)^n
        c = (bf.temp_ext if kind == 'ext' else bf.temp_int)(rs, th[None, :], n, F, F1)
        # derivatives were taken w.r.t. scaled r: rescale by 1/a_j per derivative
        aj = self.a[j]
        T = c['T'] * np.cos(ph)
        g = vec_cart({'ur': c['gr'] / aj, 'ut': c['gt'] / aj, 'up': c['gp'] / aj}, th[None, :], ph[None, :])
        cH = {k: v / aj ** 2 for k, v in c.items() if k.startswith('H')}
        H = ten_cart(cH, th[None, :], ph[None, :], 'H')
        return T, g, H

    def _eval_flow(self, j, X):
        r, th, ph = to_local(X, self.O[j])
        F, F1 = legendre1(self.N, th)
        n = np.arange(1, self.N + 1)[:, None]
        rs = r[None, :] / self.a[j]
        aj = self.a[j]
        U, S = [], []
        for fun in (bf.flow_A, bf.flow_B, bf.flow_C):
            c = fun(rs, th[None, :], n, F, F1)
            # velocities computed with scaled length: u has units of (length)^... keep as basis scaling,
            # stresses need one 1/a_j for the derivative
            U.append(vec_cart(c, th[None, :], ph[None, :]))
            cP = {k: v / aj for k, v in c.items() if k.startswith('P')}
            S.append(ten_cart(cP, th[None, :], ph[None, :], 'P'))
        return np.concatenate(U, 0), np.concatenate(S, 0)  # (3N, K, 3), (3N, K, 3, 3)

    # ---- temperature problem
    def _thermal(self):
        N, K, ns = self.N, self.K, self.ns
        nunk = 2 * N * ns  # [S_1, R_1, S_2, R_2]
        A = np.zeros((2 * K * ns, nunk))
        b = np.zeros(2 * K * ns)
        self.Tcache = []
        for i in range(ns):
            X, nv = self.X[i], self.nrm[i]
            row = 2 * K * i
            # exterior contributions from each frame
            for j in range(ns):
                T, g, H = self._eval_temp(j, X, 'ext')
                dn = np.einsum('nkc,kc->nk', g, nv)
                cols = slice(2 * N * j, 2 * N * j + N)
                A[row:row + K, cols] = (T - self.Ct[i] * self.Kn * dn).T     # jump: T_gas - T_i - Ct Kn dT/dn = 0
                A[row + K:row + 2 * K, cols] = (-dn).T                      # flux: k_i dT_i/dn - dT/dn = 0
            Ti, gi, _ = self._eval_temp(i, X, 'int')
            dni = np.einsum('nkc,kc->nk', gi, nv)
            cols = slice(2 * N * i + N, 2 * N * (i + 1))
            A[row:row + K, cols] = (-Ti).T
            A[row + K:row + 2 * K, cols] = (self.k[i] * dni).T
            # imposed field T = -x, grad = -e_x
            Tinf = -X[:, 0]
            dninf = -nv[:, 0]
            b[row:row + K] = -(Tinf - self.Ct[i] * self.Kn * dninf)
            b[row + K:row + 2 * K] = dninf
        # equilibrate rows (the flux rows carry k_i, which can be large) and columns before the least-squares solve
        rs = np.linalg.norm(A, axis=1); rs[rs == 0] = 1
        As, bs = A / rs[:, None], b / rs
        cs = np.linalg.norm(As, axis=0); cs[cs == 0] = 1
        sol, *_ = np.linalg.lstsq(As / cs, bs, rcond=None)
        sol = sol / cs
        self.Tres = np.linalg.norm(As @ sol - bs) / np.linalg.norm(bs)
        self.Tcoef = sol

    def temp_fields(self, X):
        """Gas temperature, gradient and Hessian (Cartesian) at points X (exterior)."""
        N = self.N
        T = -X[:, 0].copy()
        g = np.zeros_like(X); g[:, 0] = -1
        H = np.zeros(X.shape + (3,))
        for j in range(self.ns):
            S = self.Tcoef[2 * N * j: 2 * N * j + N]
            Tj, gj, Hj = self._eval_temp(j, X, 'ext')
            T += S @ Tj; g += np.einsum('n,nkc->kc', S, gj); H += np.einsum('n,nkcd->kcd', S, Hj)
        return T, g, H

    # ---- flow problem
    def _flow(self):
        N, K, ns = self.N, self.K, self.ns
        nunk = 3 * N * ns
        A = np.zeros((3 * K * ns, nunk))
        B = np.zeros((3 * K * ns, 1 + 2 * ns))  # columns: thermal, U_1..U_ns, Om_1..Om_ns
        for i in range(ns):
            X, nv, et, ep = self.X[i], self.nrm[i], self.et[i], self.ep[i]
            row = 3 * K * i
            proj = np.stack([nv, et, ep], 1)  # (K, 3, 3): rows = components in frame i
            for j in range(ns):
                U, S = self._eval_flow(j, X)
                tr = np.einsum('nkcd,kd->nkc', S, nv)  # traction
                # tangential slip operator: subtract Cm Kn P.(Pi.n); radial component untouched
                lhs = np.einsum('kac,nkc->nka', proj, U)
                lhs[:, :, 1:] -= self.Cm[i] * self.Kn * np.einsum('kac,nkc->nka', proj[:, 1:], tr)
                A[row:row + 3 * K, 3 * N * j:3 * N * (j + 1)] = np.transpose(lhs, (1, 2, 0)).reshape(3 * K, 3 * N)
            # right-hand sides
            T, g, H = self.temp_fields(X)
            Hn = np.einsum('kcd,kd->kc', H, nv)
            slip = self.Cs[i] * g - self.Cm[i] * self.Ch[i] * self.Kn * Hn
            rhs_T = np.einsum('kac,kc->ka', proj, slip); rhs_T[:, 0] = 0
            B[row:row + 3 * K, 0] = rhs_T.reshape(-1)
            ex = np.tile([1.0, 0, 0], (K, 1))
            B[row:row + 3 * K, 1 + i] = np.einsum('kac,kc->ka', proj, ex).reshape(-1)
            rot = np.cross(np.array([0, 1.0, 0]), X - self.O[i])
            B[row:row + 3 * K, 1 + ns + i] = np.einsum('kac,kc->ka', proj, rot).reshape(-1)
        # column equilibration
        sc = np.linalg.norm(A, axis=0); sc[sc == 0] = 1
        sol, *_ = np.linalg.lstsq(A / sc, B, rcond=None)
        sol = sol / sc[:, None]
        self.Fres = np.linalg.norm(A @ sol - B, axis=0) / np.maximum(np.linalg.norm(B, axis=0), 1e-300)
        self.Fcoef = sol
        # force and torque on sphere i from B_i1 and C_i1 (Stokeslet and rotlet of frame i)
        kF, kT = force_torque_constants()
        self.FT = np.zeros((2 * ns, 1 + 2 * ns))
        for i in range(ns):
            # basis is scaled with r/a_i: force ~ a_i, torque ~ a_i^2 times the unit-sphere constants (= 8 pi)
            self.FT[i] = kF * sol[3 * N * i + N] * self.a[i] ** (-1 + 2)
            self.FT[ns + i] = kT * sol[3 * N * i + 2 * N] * self.a[i] ** (1 + 1)

    # ---- field evaluation (exterior points), lab frame, for given particle velocities
    def flow_at(self, X, V):
        """Velocity (Cartesian) at points X (K,3) for particle velocities V = (U_1..U_ns, Om_1..Om_ns)."""
        coef = self.Fcoef[:, 0] + self.Fcoef[:, 1:] @ np.asarray(V)
        u = np.zeros_like(X)
        N = self.N
        for j in range(self.ns):
            U, _ = self._eval_flow(j, X)
            u += np.einsum('n,nkc->kc', coef[3 * N * j:3 * N * (j + 1)], U)
        return u

    def slip_parts(self, i, V):
        """Tangential components (theta, phi amplitudes on the collocation meridian) of the three slip terms on
        sphere i: thermal creep, frictional slip, thermal-stress slip."""
        X, nv, et, ep = self.X[i], self.nrm[i], self.et[i], self.ep[i]
        T, g, H = self.temp_fields(X)
        Hn = np.einsum('kcd,kd->kc', H, nv)
        coef = self.Fcoef[:, 0] + self.Fcoef[:, 1:] @ np.asarray(V)
        N = self.N
        tr = np.zeros_like(X)
        for j in range(self.ns):
            _, S = self._eval_flow(j, X)
            tr += np.einsum('n,nkcd,kd->kc', coef[3 * N * j:3 * N * (j + 1)], S, nv)
        parts = {'creep': self.Cs[i] * g, 'friction': self.Cm[i] * self.Kn * tr,
                 'stress': -self.Cm[i] * self.Ch[i] * self.Kn * Hn}
        return {k: (np.einsum('kc,kc->k', v, et), np.einsum('kc,kc->k', v, ep)) for k, v in parts.items()}

    def velocities(self):
        """Free pair: U_i, Om_i such that every force and torque vanishes."""
        ns = self.ns
        M = self.FT[:, 1:]
        f0 = self.FT[:, 0]
        V = np.linalg.solve(M, -f0)
        return V[:ns], V[ns:]

    def doublet(self, zc=None):
        """Rigid doublet: velocity U_d of the point zc on the axis and common angular velocity Om_d."""
        assert self.ns == 2
        zc = self.d / 2 if zc is None else zc
        z = self.O[:, 2] - zc
        # V = (U1, U2, Om1, Om2) = T @ (Ud, Omd) with U_i = Ud + Omd z_i (e_y x z e_z = z e_x)
        Tm = np.array([[1, z[0]], [1, z[1]], [0, 1], [0, 1]])
        Fv = self.FT[:2]; Tv = self.FT[2:]
        # total force and total torque about zc: T1 + T2 + sum z_i F_i (e_z x e_x = e_y)
        Ftot = Fv.sum(0)
        Ttot = Tv.sum(0) + z[0] * Fv[0] + z[1] * Fv[1]
        R = np.vstack([Ftot, Ttot])
        sol = np.linalg.solve(R[:, 1:] @ Tm, -R[:, 0])
        return sol[0], sol[1]


_FT_CACHE = {}


def force_torque_constants():
    """Force (x) per unit B_1 and torque (y) per unit C_1 for a sphere of unit radius (mu = 1), by quadrature."""
    if 'v' in _FT_CACHE:
        return _FT_CACHE['v']
    nt, nph = 64, 64
    x, w = np.polynomial.legendre.leggauss(nt)
    th = np.arccos(x)
    ph = 2 * np.pi * np.arange(nph) / nph
    TH, PH = np.meshgrid(th, ph, indexing='ij')
    W = np.repeat(w[:, None], nph, 1) * (2 * np.pi / nph)
    F, F1 = legendre1(1, TH.ravel())
    r = np.ones(TH.size)
    out = []
    for fun, comp in ((bf.flow_B, 0), (bf.flow_C, 1)):
        c = fun(r[None], TH.ravel()[None], np.array([[1]]), F, F1)
        S = ten_cart({k: v for k, v in c.items() if k.startswith('P')}, TH.ravel()[None], PH.ravel()[None], 'P')[0]
        er, _, _ = sph_basis(TH.ravel(), PH.ravel())
        t = np.einsum('kcd,kd->kc', S, er)
        if comp == 0:
            val = np.sum(W.ravel() * t[:, 0])
        else:
            val = np.sum(W.ravel() * np.cross(er, t)[:, 1])
        out.append(val)
    _FT_CACHE['v'] = tuple(out)
    return _FT_CACHE['v']


def U0_single(k=1.0, Kn=0.05, Ct=2.18, Cm=1.14, Cs=1.17, Ch=0.0, a=1.0):
    """Closed-form thermophoretic velocity of an isolated sphere (units nu E_inf / T0), Kn = l / a1."""
    ct, cm = Ct * Kn / a, Cm * Kn / a
    return 2 * (Cs * (1 + ct * k) + cm * Ch * (1 + ct * k - k)) / ((1 + 2 * cm) * (2 + k + 2 * ct * k))


if __name__ == '__main__':
    print('force/torque constants', force_torque_constants())
    for Ch in (0.0, 3.0):
        for k in (0.1, 1, 10, 100):
            p = Pair(single=True, k=(k, k), Ch=(Ch, Ch), N=6)
            U, Om = p.velocities()
            print(f'single Ch={Ch} k*={k}: U={U[0]:.10f} exact={U0_single(k=k, Ch=Ch):.10f} Om={Om[0]:.2e} '
                  f'res T {p.Tres:.1e} F {p.Fres.max():.1e}')
