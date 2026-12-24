"""Tabulated floor images of point forces and point heat sources (for the wall sources of walls.py).

For a source at height s above the floor and a field point at height z, horizontal offset (rho, phi), the reflected
field is a sum over azimuthal orders n of
    2 pi i^n e^{i n phi} [K0 + s K1 + z K2 + s z K3](rho, t),   t = z + s,
    Kp(rho, t) = int_0^inf f_p(kappa) e^{-kappa t} J_n(kappa rho) kappa dkappa,
where f_p are the reflection amplitudes of images.Floor for the source at s = 0 (p = 0, 2) and their s-derivative
parts (p = 1, 3). Each Kp is tabulated once per floor on a grid uniform in log R (R = sqrt(rho^2 + t^2)) and in
u = psi/psi_max(R) (psi = atan(rho/t), cos psi_max = t_min/R), multiplied by R^q to remove the decay, and
interpolated by 4-point Lagrange polynomials in each direction.
Sources: 'fz' (force e_z), 'fh' (horizontal force; Re -> e_x, Im -> e_y), 'heat' (bed creep flow driven by a unit
point heat source 1/r: creep velocity Cb grad_s T on the floor surface, T = (1 + R_T)/r there), 'heatf' (the flow
driven by unit creep along the fibres inside the bed, images.Floor with fc = 1, for the same source).
For the forces the table holds only the difference between the floor's reflection and the rigid-plane reflection;
the rigid part is Blake's closed-form image (walls.blake_reflected), added exactly by the caller. Without this split,
sources close to the floor nearly cancel their own image and the table error is amplified.
"""
import numpy as np
try:
    import numba

    @numba.njit(parallel=True, cache=True)
    def _interp(tabT, iR, iU, wR, wU, out):
        M = iR.shape[0]
        K = tabT.shape[2]
        for p in numba.prange(M):
            for a in range(4):
                for b in range(4):
                    w = wR[a, p] * wU[b, p]
                    r = iR[p] + a
                    c = iU[p] + b
                    for k in range(K):
                        out[p, k] += w * tabT[r, c, k]
except ImportError:          # pure-numpy fallback (slower)
    _interp = None
from images import incident, Field, Spec, sderiv, bessel_table, TWO_PI, Floor


def _split_s(F):
    """Incident Field at s = 0, A + B z  ->  the part linear in s: A(s) = A - s B  =>  I1 = (-B, 0)."""
    def one(S):
        return Spec({k: (-B, 0 * B) for k, (A, B) in S.t.items()})
    return Field(one(F.l), one(F.t), one(F.zc), one(F.p))


def _sub(F1, F2):
    def one(a, b):
        t = dict(a.t)
        for k, (A, B) in b.t.items():
            t[k] = (t[k][0] - A, t[k][1] - B) if k in t else (-A, -B)
        return Spec(t)
    return Field(one(F1.l, F2.l), one(F1.t, F2.t), one(F1.zc, F2.zc), one(F1.p, F2.p))


def _outputs(R, K, grad):
    uc = R.cart()
    outs = list(uc)
    if grad:
        outs += [sderiv(uc[i], K, k) for k in range(3) for i in range(3)]
    return outs


class GreenTable:
    def __init__(self, floor, t_min=0.2, R_max=120.0, per_decade=24, nu=40, grad=True, Cb=0.0, RT=0.0,
                 tail=50.0, per_panel=12):
        self.floor, self.t_min, self.R_max, self.grad = floor, t_min, R_max, grad
        self.Cb, self.RT = Cb, RT
        nl = int(np.ceil(np.log10(R_max / t_min) * per_decade)) + 1
        self.lg = np.linspace(np.log(t_min), np.log(R_max), nl)
        self.u = np.linspace(0.0, 1.0, nu)
        self.dl, self.du = self.lg[1] - self.lg[0], self.u[1] - self.u[0]
        self.tail, self.per_panel = tail, per_panel
        self.kern = {}              # source -> list of (output q, order n, piece p, power)
        self.tab = {}               # source -> complex array (nkern, nl, nu)
        sources = ['fz', 'fh'] + (['heat', 'heatf'] if Cb != 0 else [])
        for src in sources:
            self._build(src)

    def ensure_fibre(self):
        """Add the fibre-creep source to a table built before it existed."""
        if 'heatf' not in self.tab:
            self._build('heatf')
            self._tT = {}

    # ---------------------------------------------------------------- spectra on given nodes
    def _spectra(self, src, kq):
        K = self.floor.kern(kq, np.ones_like(kq))
        if src in ('heat', 'heatf'):
            Hh = np.exp(0 * K.k) / (TWO_PI * K.k)
            cl = self.Cb * 1j * K.k * (1 + self.RT) * Hh
            empty = Field(Spec(), Spec(), Spec(), Spec())
            fl = self.floor.variant(1.0, 0.0) if src == 'heat' else self.floor.variant(0.0, 1.0)
            R0, _ = fl.respond(empty, K, creep=Spec({(0, '+k'): (cl, 0 * cl)}))
            parts = [(0, R0)]
        else:
            kind, m = ('gz', 0) if src == 'fz' else ('gd', 1)
            I0 = incident(kind, m, 0, K, 0.0)
            rigid = Floor('rigid')
            parts = []
            for ps, I in ((0, I0), (1, _split_s(I0))):
                Rb, _ = self.floor.respond(I, K)
                Rr, _ = rigid.respond(I, rigid.kern(kq, np.ones_like(kq)))
                parts.append((ps, _sub(Rb, Rr)))
        items = []
        for ps, R in parts:
            for q, S in enumerate(_outputs(R, K, self.grad and True)):
                for (n, c), (A, B) in S.t.items():
                    pw = 1 + (q >= 3)
                    items.append((q, n, ps, pw, A[:, 0]))                  # A part: piece ps (0 or 1)
                    items.append((q, n, ps + 2, pw, B[:, 0]))              # B part (times z): piece 2 or 3
        return items

    def _build(self, src):
        probe = self._spectra(src, np.array([0.5, 1.0]))
        meta = [(q, n, p, pw) for (q, n, p, pw, _) in probe]
        nk = len(meta)
        tab = np.zeros((nk, len(self.lg), len(self.u)), complex)
        orders = sorted({abs(n) for (_, n, _, _) in meta})
        xg, wg = np.polynomial.legendre.leggauss(self.per_panel)
        for i, lg in enumerate(self.lg):
            R = np.exp(lg)
            cpm = min(1.0, self.t_min / R)
            psi = self.u * np.arccos(cpm)
            rho, t = R * np.sin(psi), R * np.cos(psi)
            kmax = self.tail / max(self.t_min, 1e-9)
            width = min(1.0 / self.t_min, np.pi / max(R, 1e-9))
            npan = int(np.ceil(kmax / width))
            e = np.linspace(0, kmax, npan + 1)
            Vs = {nn: 0.0 for nn in orders}
            step = max(1, 20000 // self.per_panel)                         # panels per chunk (bounded memory)
            for c0 in range(0, npan, step):
                c1 = min(c0 + step, npan)
                a, b = e[c0:c1][:, None], e[c0 + 1:c1 + 1][:, None]
                kq = (0.5 * (b - a) * xg + 0.5 * (a + b)).ravel()
                wq = (0.5 * (b - a) * wg).ravel()
                items = self._spectra(src, kq)
                F = np.array([it[4] for it in items]).T                   # (Q, nk)
                E = np.exp(-np.outer(t, kq)) * (kq * wq)
                J = bessel_table(max(orders), np.outer(rho, kq))
                for nn in orders:
                    sel = [j for j, (q, n, p, pw) in enumerate(meta) if abs(n) == nn]
                    M = J[nn] * E
                    Vs[nn] = Vs[nn] + M @ F[:, sel].real + 1j * (M @ F[:, sel].imag)    # (nu, nsel)
            for nn in orders:
                sel = [j for j, (q, n, p, pw) in enumerate(meta) if abs(n) == nn]
                V = Vs[nn]
                for jj, j in enumerate(sel):
                    n = meta[j][1]
                    sgn = (-1.0) ** n if n < 0 else 1.0
                    p, pw = meta[j][2], meta[j][3]
                    powr = pw + (p in (1, 2)) + 2 * (p == 3)
                    tab[j, i, :] = sgn * V[:, jj] * R ** powr
        self.kern[src] = meta
        self.tab[src] = tab

    # ---------------------------------------------------------------- interpolation
    def _weights(self, R, t):
        """4-point Lagrange weights and indices in (log R, u)."""
        lg = np.log(R)
        if np.any(R > self.R_max * (1 + 1e-9)) or np.any(t < self.t_min * (1 - 1e-9)):
            raise ValueError(f"Green table range exceeded: R_max {R.max():.3g} > {self.R_max}, "
                             f"t_min {t.min():.3g} < {self.t_min}")
        cpm = np.minimum(1.0, self.t_min / R)
        pm = np.arccos(cpm)
        psi = np.arctan2(np.sqrt(np.maximum(R * R - t * t, 0)), t)
        u = np.where(pm > 0, psi / np.where(pm > 0, pm, 1), 0.0)
        out = []
        for x, x0, dx, nmax in ((lg, self.lg[0], self.dl, len(self.lg)), (u, 0.0, self.du, len(self.u))):
            f = (x - x0) / dx
            i0 = np.clip(np.floor(f).astype(int) - 1, 0, nmax - 4)
            r = f - i0
            w = np.stack([-(r - 1) * (r - 2) * (r - 3) / 6, r * (r - 2) * (r - 3) / 2,
                          -r * (r - 1) * (r - 3) / 2, r * (r - 1) * (r - 2) / 6])
            out.append((i0, w))
        return out

    def kernels(self, src, R, t, sel=None):
        """Interpolated kernels (nk, M) at pairs with R, t (descaled); only rows `sel` if given."""
        (iR, wR), (iU, wU) = self._weights(R, t)
        meta = self.kern[src]
        sel = np.arange(len(meta)) if sel is None else np.asarray(sel)
        key = (src, tuple(sel))
        if not hasattr(self, '_tT'):
            self._tT = {}
        if key not in self._tT:
            self._tT[key] = np.ascontiguousarray(np.moveaxis(self.tab[src][sel], 0, -1))
        tabT = self._tT[key]
        if _interp is not None:
            out = np.zeros((len(R), len(sel)), complex)
            _interp(tabT, iR, iU, np.ascontiguousarray(wR), np.ascontiguousarray(wU), out)
            val = out.T
        else:
            nl, nu = tabT.shape[:2]
            flat = tabT.reshape(nl * nu, -1)
            val = 0.0
            for a in range(4):
                for b in range(4):
                    val = val + flat[(iR + a) * nu + iU + b].T * (wR[a] * wU[b])
        pw = np.array([meta[j][3] + (meta[j][2] in (1, 2)) + 2 * (meta[j][2] == 3) for j in sel])
        return val / R[None, :] ** pw[:, None]

    def field(self, src, dx, dy, z, s, nout):
        """Complex outputs (nout, M) of source `src` at pair separations (dx, dy), field height z, source s."""
        rho = np.hypot(dx, dy)
        t = z + s
        R = np.hypot(rho, t)
        sel = [j for j, m in enumerate(self.kern[src]) if m[0] < nout]
        Kv = self.kernels(src, R, t, sel)
        eph = np.exp(1j * np.arctan2(dy, dx))
        out = np.zeros((nout,) + dx.shape, complex)
        fac = {0: 1.0, 1: s, 2: z, 3: s * z}
        for jj, j in enumerate(sel):
            q, n, p, pw = self.kern[src][j]
            out[q] += TWO_PI * (1j ** n) * eph ** n * fac[p] * Kv[jj]
        return out

    def reflected(self, X, S, sy, grad=True, chunk=200000):
        """Floor images minus Blake's rigid-plane images of the three unit forces at sources S (3, Ns) at X (3, P).
        Force j = 1 (y) is multiplied by sy. Returns u (3, P, Ns, 3), g (3, 3, P, Ns, 3) (g[k][i] = d_k u_i)."""
        P, Ns = X.shape[1], S.shape[1]
        nout = 12 if grad else 3
        dx = (X[0][:, None] - S[0][None, :]).ravel()
        dy = (X[1][:, None] - S[1][None, :]).ravel()
        z = np.repeat(X[2], Ns)
        s = np.tile(S[2], P)
        out = np.zeros((nout, 3, P * Ns))
        for c0 in range(0, P * Ns, chunk):
            sl = slice(c0, c0 + chunk)
            fz = self.field('fz', dx[sl], dy[sl], z[sl], s[sl], nout)
            fh = self.field('fh', dx[sl], dy[sl], z[sl], s[sl], nout)
            out[:, 0, sl] = fh.real
            out[:, 1, sl] = sy * fh.imag
            out[:, 2, sl] = fz.real
        u = out[:3].reshape(3, 3, P, Ns).transpose(0, 2, 3, 1)
        g = out[3:].reshape(3, 3, 3, P, Ns).transpose(0, 1, 3, 4, 2) if grad else None
        return u, g

    def combined(self, r):
        """Key of the source 'heat' + r 'heatf' (surface creep plus r times the fibre creep), built once by adding
        the two tables, which share their kernel layout; one interpolation then serves both creeps."""
        key = f'heatc{r:.12g}'
        if key not in self.tab:
            self.ensure_fibre()
            self.tab[key] = self.tab['heat'] + r * self.tab['heatf']
            self.kern[key] = self.kern['heat']
        return key

    def heat_creep(self, X, S, grad=True, chunk=200000, src='heat'):
        """Bed-creep flow of unit heat sources at S (3, Ns) at points X: u (3, P, Ns), g (3, 3, P, Ns); src 'heat'
        for creep on the bed surface (coefficient self.Cb), 'heatf' for creep along the fibres (coefficient self.Cb)."""
        P, Ns = X.shape[1], S.shape[1]
        nout = 12 if grad else 3
        dx = (X[0][:, None] - S[0][None, :]).ravel()
        dy = (X[1][:, None] - S[1][None, :]).ravel()
        z = np.repeat(X[2], Ns)
        s = np.tile(S[2], P)
        out = np.zeros((nout, P * Ns))
        for c0 in range(0, P * Ns, chunk):
            sl = slice(c0, c0 + chunk)
            out[:, sl] = self.field(src, dx[sl], dy[sl], z[sl], s[sl], nout).real
        u = out[:3].reshape(3, P, Ns)
        g = out[3:].reshape(3, 3, P, Ns) if grad else None
        return u, g
