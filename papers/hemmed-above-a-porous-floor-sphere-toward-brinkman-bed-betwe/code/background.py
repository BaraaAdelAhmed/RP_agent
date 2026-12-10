"""Background thermo-osmotic flow driven by thermal creep along the side walls (milestone M4).

The far-field gradient is normal to the bed, so the creep velocity along the wall faces is uniform, w = C_s^w
(units nu E / T0, toward the hot side, +z), and the bed carries no creep. The flow is independent of y: a 2D Stokes
problem in the channel -h1 < x < h2, z > 0, above the stress-jump Brinkman bed (which continues beneath the walls,
sealed there: v = 0 on the strips z = 0 under the walls). The wall creep is smoothed as C_s^w (1 - e^{-z/ell})
over a short length ell (default 0.05 a) above the wall foot, where it would otherwise jump to the zero velocity
of the wall base. Far above the bed the flow is fully developed with zero
net volume flux:  w_inf(x) = C_s^w (1 - 6 xi (1 - xi)),  xi = (x + h1) / W.

Solution: 2D Stokeslets (line forces) inside the wall solids and above a lid z = Z on which w_inf is imposed, each
with its exact reflection by the bed. The reflection is computed as the mirror Stokeslet (closed form) plus a regular
Fourier integral of the difference between the bed reflection (images.Floor._solve with kappa = |k|) and the mirror
field, so that the logarithmic growth of 2D Stokeslets never enters a Fourier integral.

2D Stokeslet (mu = 1): u = [-f ln r + (f.r) r / r^2] / (4 pi), p = (f.r) / (2 pi r^2).
"""
import numpy as np

from walls import graded

FOUR_PI = 4 * np.pi


def stokeslet2d(R, f, grad=True):
    """R (2, P), f (2,) -> u (2, P), g (2, 2, P) with g[k][i] = d_k u_i."""
    r2 = R[0] ** 2 + R[1] ** 2
    fr = f[0] * R[0] + f[1] * R[1]
    u = (-np.array(f)[:, None] * 0.5 * np.log(r2) + fr * R / r2) / FOUR_PI
    if not grad:
        return u, None
    g = np.empty((2, 2) + r2.shape)
    for k in range(2):
        for i in range(2):
            g[k, i] = (-f[i] * R[k] / r2 + f[k] * R[i] / r2 + (i == k) * fr / r2
                       - 2 * fr * R[i] * R[k] / r2 ** 2) / FOUR_PI
    return u, g


def k_nodes(t_min, dx_max, decay=26.0, n=8):
    """Gauss-Legendre nodes on (0, decay / t_min]: geometric panels near 0, then panels of width
    min(0.5, 2 / dx_max), which resolve e^{i k dx} for |dx| <= dx_max."""
    xg, wg = np.polynomial.legendre.leggauss(n)
    h = min(0.5, 2.0 / max(dx_max, 1.0))
    kmax = decay / t_min
    br = np.concatenate([[0.0], np.geomspace(1e-8, h, 12), np.arange(2 * h, kmax + h, h)])
    a, b = br[:-1, None], br[1:, None]
    kq = (0.5 * (b - a) * xg[None, :] + 0.5 * (a + b)).ravel()
    wq = (0.5 * (b - a) * wg[None, :]).ravel()
    return kq, wq


class Bed2D:
    """Reflection of 2D Stokeslets at S (2, Ns) = (x0, s) by the floor (images.Floor: 'brinkman' or 'rigid').
    Pairs with point and source both within zt of the floor use a fine wavenumber grid (decay to t_min); all
    others use a coarse one (decay to zt)."""

    def __init__(self, floor, S, t_min, dx_max, zt=0.25):
        self.floor, self.zt = floor, zt
        self.S = np.asarray(S, float)
        self.grids = {'coarse': k_nodes(zt, dx_max), 'fine': k_nodes(t_min, dx_max)}
        self._amp = {}

    def amp(self, grid, js):
        """Amplitudes (dPsi, dF) (Q, len(js)) per force component, of reflection minus mirror Stokeslet."""
        key = (grid, js.tobytes())
        if key in self._amp:
            return self._amp[key]
        kq, _ = self.grids[grid]
        k = kq[:, None]
        s = self.S[1, js][None, :]
        lam = self.floor.lam(k)
        E = np.exp(-k * s)
        out = []
        for fx, fz in ((1.0, 0.0), (0.0, 1.0)):
            # incident (below the source, e^{k (z - s)}):  Psi = p^/(2k), p^ = (-i fx - fz)/2
            Pi = (-1j * fx - fz) / (4 * k) + 0 * s
            Fi = (fz / (4 * k) + Pi) / k
            il = 1j * k * (-s * Pi + Fi) * E
            iz = (-Pi + k * Fi - k * s * Pi) * E
            ip = 2 * k * Pi * E
            dl = 1j * k * (Pi + k * (-s * Pi + Fi)) * E
            dz = k * k * (Fi - s * Pi) * E
            zero = 0 * il
            one = np.ones(il.shape)
            (Pr, Fr, _), _ = self.floor._solve(k * one, lam * one, il, zero, iz, ip, dl, zero, dz, zero)
            # mirror Stokeslet (force -f at (x0, -s)), upper form e^{-k (z + s)}, referred to e^{-k z}
            Pu = (1j * fx - fz) / (4 * k) + 0 * s
            Fu = (-Pu - fz / (4 * k)) / k
            Pm, Fm = -Pu * E, -Fu * E
            out.append((Pr - Pm, Fr - (Fm + s * Pm)))
        self._amp[key] = out
        return out

    def field(self, X, grad=True):
        """Reflected velocity (2, P, Ns, 2) [component, point, source, force] and gradient (2, 2, P, Ns, 2)."""
        P, Ns = X.shape[1], self.S.shape[1]
        u = np.zeros((2, P, Ns, 2))
        g = np.zeros((2, 2, P, Ns, 2)) if grad else None
        pn = X[1] < self.zt
        sn = self.S[1] < self.zt
        groups = [('coarse', np.where(~pn)[0], np.arange(Ns)),
                  ('coarse', np.where(pn)[0], np.where(~sn)[0]),
                  ('fine', np.where(pn)[0], np.where(sn)[0])]
        for grid, ip_, js in groups:
            if len(ip_) and len(js):
                uu, gg = self._group(X[:, ip_], grid, js, grad)
                u[:, ip_[:, None], js[None, :]] = uu
                if grad:
                    g[:, :, ip_[:, None], js[None, :]] = gg
        for c, f in enumerate(((1.0, 0.0), (0.0, 1.0))):
            Rm = (X[:, :, None] - (self.S * np.array([1, -1])[:, None])[:, None, :]).reshape(2, -1)
            um, gm = stokeslet2d(Rm, (-f[0], -f[1]), grad)
            u[..., c] += um.reshape(2, P, Ns)
            if grad:
                g[..., c] += gm.reshape(2, 2, P, Ns)
        return u, g

    def _group(self, X, grid, js, grad, chunk=48):
        k, w = self.grids[grid]
        kk = k[:, None]
        P = X.shape[1]
        u = np.zeros((2, P, len(js), 2))
        g = np.zeros((2, 2, P, len(js), 2)) if grad else None
        ph0 = np.exp(-1j * kk * self.S[0, js][None, :])
        amps = self.amp(grid, js)
        for c0 in range(0, P, chunk):
            sl = slice(c0, c0 + chunk)
            x, z = X[0, sl][:, None], X[1, sl][:, None]
            L = w[None, :] * np.exp(1j * k[None, :] * x - k[None, :] * z) / np.pi
            Lz = L * z
            for c in range(2):
                dP, dF = amps[c]
                A, B = dP * ph0, dF * ph0
                # u = ik (z dP + dF) e^{ikx - kz};  w = (-dP - k dF - k z dP) e^{ikx - kz}
                u[0, sl, :, c] = (Lz @ (1j * kk * A) + L @ (1j * kk * B)).real
                u[1, sl, :, c] = (L @ (-A - kk * B) + Lz @ (-kk * A)).real
                if grad:
                    g[0, 0, sl, :, c] = (Lz @ (-kk * kk * A) + L @ (-kk * kk * B)).real
                    g[0, 1, sl, :, c] = (L @ (1j * kk * (-A - kk * B)) + Lz @ (-1j * kk * kk * A)).real
                    g[1, 0, sl, :, c] = (L @ (1j * kk * (A - kk * B)) + Lz @ (-1j * kk * kk * A)).real
                    g[1, 1, sl, :, c] = (L @ (kk * kk * B) + Lz @ (kk * kk * A)).real
        return u, g


class Background:
    """Wall-creep background flow in the channel above the floor (rigid or Brinkman), unit wall creep C_s^w = 1."""

    def __init__(self, floor, h1, h2, d0=0.3, dc=0.01, grow=0.3, Z=None, Xs=None, off=1.0, ratio=1.6, ell=0.1, rc=0.0,
                 rcond=1e-7, flux_weight=1.0, dmax=1.0):
        self.floor, self.h1, self.h2, self.ell = floor, h1, h2, ell
        self.rc, self.rcond, self.flux_weight, self.dmax = rc, rcond, flux_weight, dmax
        W = h1 + h2
        self.W = W
        self.Z = Z if Z is not None else 6 * W
        self.Xs = Xs if Xs is not None else W
        self.src = self._layout(d0, dc, grow, off, dmax)
        self.col, self.kind = self._collocation(d0 / ratio, dc / ratio, grow / ratio, dmax / ratio)
        t_min = min(self.src[1].min(), 1.0)          # t = z + s >= s_min
        dx_max = W + 2 * self.Xs + 2
        self.bed = Bed2D(floor, self.src, t_min, dx_max) if floor.kind != 'none' else None
        self._solve()

    def _layout(self, d0, dc, grow, off, dmax):
        S = []
        zs = graded(0.0, self.Z, [0.0], dc, grow, dmax)
        for xw, sg in ((-self.h1, -1.0), (self.h2, 1.0)):
            for z in zs:
                sp = min(dmax, dc + grow * z)
                if z < off * sp:
                    continue
                S.append((xw + sg * off * sp, z))
            xs = graded(0.0, self.Xs, [0.0], dc, grow, dmax)
            for x in xs:
                sp = min(dmax, dc + grow * x)
                S.append((xw + sg * (x + off * sp), off * sp))
        # sources above the lid
        nl = int(np.ceil((self.W + 4) / d0))
        for x in np.linspace(-self.h1 - 2, self.h2 + 2, nl):
            S.append((x, self.Z + off * 2 * d0))
        return np.array(S).T

    def _collocation(self, d0, dc, grow, dmax):
        X, K = [], []
        zs = graded(0.0, self.Z, [0.0], dc, grow, dmax)
        for k, xw in enumerate((-self.h1, self.h2)):
            sg = -1.0 if k == 0 else 1.0
            for z in zs[1:]:
                X.append((xw, z))
                K.append(k)
            for x in graded(0.0, self.Xs, [0.0], dc, grow, dmax)[1:]:
                X.append((xw + sg * x, 0.0))
                K.append(2 + k)
        nl = int(np.ceil(self.W / (0.5 * d0)))
        for x in -self.h1 + self.W * (np.arange(nl) + 0.5) / nl:
            X.append((x, self.Z))
            K.append(4)
        X.append((-self.h1, 0.0)); K.append(0)                      # wall feet: no-slip corner
        X.append((self.h2, 0.0)); K.append(1)
        return np.array(X).T, np.array(K)

    def basis(self, X, grad=True):
        """Velocity (2, P, 2 Ns) and gradient (2, 2, P, 2 Ns) of the source basis (with floor reflections)."""
        P, Ns = X.shape[1], self.src.shape[1]
        u = np.zeros((2, P, Ns, 2))
        g = np.zeros((2, 2, P, Ns, 2)) if grad else None
        R = (X[:, :, None] - self.src[:, None, :]).reshape(2, -1)
        for c, f in enumerate(((1.0, 0.0), (0.0, 1.0))):
            uu, gg = stokeslet2d(R, f, grad)
            u[..., c] = uu.reshape(2, P, Ns)
            if grad:
                g[..., c] = gg.reshape(2, 2, P, Ns)
        if self.bed is not None:
            ur, gr = self.bed.field(X, grad)
            u += ur
            if grad:
                g += gr
        u = u.reshape(2, P, 2 * Ns)
        if grad:
            g = g.reshape(2, 2, P, 2 * Ns)
        return u, g

    def target(self, X, kind):
        """Prescribed velocity (2, P): walls (0, 1 - exp(-z/ell)); strips and wall feet (0, 0); lid (0, w_inf).
        The creep is smoothed over ell above the wall foot, where the slipping wall face meets the wall base
        sealed on the bed (a velocity discontinuity otherwise, as at the corners of a lid-driven cavity)."""
        v = np.zeros((2, X.shape[1]))
        wall = (kind <= 1) & (X[1] > 0)
        v[1, wall] = 1.0 - np.exp(-X[1, wall] / self.ell)
        lid = kind == 4
        xi = (X[0, lid] + self.h1) / self.W
        v[1, lid] = 1.0 - 6 * xi * (1 - xi)
        return v

    def _solve(self):
        # collocation points within rc of a wall foot are dropped (corner singularity, see the module notes)
        dfoot = np.minimum(np.hypot(self.col[0] + self.h1, self.col[1]), np.hypot(self.col[0] - self.h2, self.col[1]))
        keep = dfoot >= self.rc
        self.col, self.kind = self.col[:, keep], self.kind[keep]
        u, _ = self.basis(self.col, grad=False)
        A = np.vstack([u[0], u[1]])
        b = self.target(self.col, self.kind).ravel()
        # zero net volume flux across the channel (at z = W / 2): the strips under the walls are finite, and without
        # this row the bed could carry fluid from under the channel to beyond their ends
        xg, wg = np.polynomial.legendre.leggauss(64)
        xq = -self.h1 + 0.5 * self.W * (xg + 1)
        uq, _ = self.basis(np.array([xq, np.full_like(xq, 0.5 * self.W)]), grad=False)
        fr = (0.5 * self.W * wg) @ uq[1]
        wt = self.flux_weight * np.sqrt(len(b)) / self.W
        A = np.vstack([A, wt * fr])
        b = np.concatenate([b, [0.0]])
        sc = np.linalg.norm(A, axis=0)
        sc[sc == 0] = 1.0
        c, *_ = np.linalg.lstsq(A / sc, b, rcond=self.rcond)
        self.c = c / sc
        self.res = np.abs(A @ self.c - b).max()

    def velocity(self, X, grad=True):
        """Background velocity (2, P) = (u_x, u_z) and gradient (2, 2, P) at X (2, P) = (x, z)."""
        u, g = self.basis(X, grad)
        return u @ self.c, (g @ self.c if grad else None)

    def velocity3d(self, X, grad=True):
        """At 3D points X (3, P) (floor coordinates, the channel axis x = 0): u (3, P), g (3, 3, P)."""
        u2, g2 = self.velocity(X[[0, 2]], grad)
        P = X.shape[1]
        u = np.zeros((3, P))
        u[0], u[2] = u2[0], u2[1]
        if not grad:
            return u, None
        g = np.zeros((3, 3, P))
        for a, A in ((0, 0), (1, 2)):
            for b, B in ((0, 0), (1, 2)):
                g[A, B] = g2[a, b]
        return u, g
