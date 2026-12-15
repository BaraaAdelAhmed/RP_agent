"""Side walls x = -h1 and x = h2 (solid blocks outside the channel), resting on the floor z = 0 (model W-a: the bed
continues under them and is sealed there), or unbounded in z when there is no floor.

The wall-induced fields are sums of point forces (flow) and point heat sources (temperature) placed inside the wall
solids on surfaces offset from the wall faces and from the sealed floor strips. With a floor, every source carries its
exact floor image (thermal: mirror image; flow: images.Floor through greens.py). Only y >= 0 is collocated: sources
come in mirror pairs about y = 0.
"""
import numpy as np


def graded(a, b, foci, d0, grow, dmax=np.inf):
    """1-D points from a to b (inclusive of a, b) with local spacing min_f (d0 + grow |s - f|), capped at dmax."""
    foci = np.atleast_1d(foci)
    pts = [a]
    s = a
    while True:
        d = min(dmax, np.min(d0 + grow * np.abs(s - foci)))
        s = s + d
        if s >= b - 0.3 * d:
            break
        pts.append(s)
    pts.append(b)
    return np.array(pts)


class WallLayout:
    """Collocation points and source points for the two walls (and the sealed strips if floor=True).

    h: sphere-centre height (floor coordinates); h1, h2: distances from the sphere axis to the left/right walls.
    Y, Z: patch half-length along y and height (no floor: |z - h| <= Z). d0: finest spacing (at the sphere's
    footprint and at the wall-floor junction), grow: spacing growth rate, ratio: collocation/source density ratio,
    off: source offset in units of the local spacing. Xs: strip length (floor only). cg: finest wall spacing as a
    fraction of the sphere-wall clearance. dc: finest spacing at the wall foot (wall-bed junction), default d0. gy: growth
    rate along the foot line (default grow), used for rows within zb of the foot."""

    def __init__(self, h, h1, h2, floor=True, Y=None, Z=None, Xs=None, d0=0.3, grow=0.25, dmax=3.0, ratio=1.5,
                 off=1.0, cg=0.4, dc=None, gy=None, zb=1.0):
        self.h, self.h1, self.h2, self.floor, self.cg = h, h1, h2, floor, cg
        self.fc = 1.0 if dc is None else dc / d0           # wall-foot spacing dc relative to d0
        self.gy, self.zb = gy, zb
        
        W = h1 + h2
        Y = Y if Y is not None else 6 * W
        Z = Z if Z is not None else (h + 6 * W if floor else 6 * W)
        Xs = Xs if Xs is not None else 2 * W
        self.Y, self.Z, self.Xs = Y, Z, Xs
        self.grow0 = grow
        col = self._surface(d0 / ratio, grow / ratio, dmax / ratio, 0.0)
        src = self._surface(d0, grow, dmax, off)
        lid = self._lids(d0 / ratio, grow / ratio, dmax / ratio)
        self.col, self.src, self.lid = col, src, lid

    def _lids(self, d0, grow, dmax):
        """Fluid points on the far boundary of the patch (z = Z, and z = h - Z without floor; y = Y), where the
        disturbance is set to zero. This fixes the far-field state (no flow, no temperature disturbance at
        infinity), which a truncated set of wall sources cannot fix by itself."""
        h, h1, h2 = self.h, self.h1, self.h2
        W = h1 + h2
        dl = max(d0 + grow * min(self.Y, self.Z), d0)
        nx = max(3, int(np.ceil(W / min(dl, W / 3))))
        xs = -h1 + W * (np.arange(nx) + 0.5) / nx
        ys = graded(0.0, self.Y, [0.0], d0, grow, dmax)
        if self.floor:
            zs = graded(0.0, self.Z, [0.0, h], d0, grow, dmax)
            zl = [self.Z]
        else:
            zs = np.concatenate([h - graded(0.0, self.Z, [0.0], d0, grow, dmax)[:0:-1],
                                 h + graded(0.0, self.Z, [0.0], d0, grow, dmax)])
            zl = [h - self.Z, h + self.Z]
        P = [(x, y, z) for z in zl for y in ys[:-1] for x in xs] + [(x, self.Y, z) for z in zs for x in xs]
        return dict(X=np.array(P).T)

    def _surface(self, d0, grow, dmax, off):
        """Returns dict with 'X' (3, P), 'kind' (P,) in {0: left wall, 1: right wall, 2: left strip, 3: right
        strip}, and 'sp' (P,) local spacing. On each wall the finest spacing is min(d0, cg * gap), gap being the
        sphere-wall clearance, so that the lubrication region between sphere and wall is resolved."""
        h, h1, h2 = self.h, self.h1, self.h2
        dc = d0 * self.fc
        gy = grow if self.gy is None else self.gy * grow / self.grow0
        Xs, Ks, Ss = [], [], []
        for k, (xw, sgn) in enumerate(((-h1, -1.0), (h2, 1.0))):
            gap = abs(xw) - 1.0
            dw = min(d0, self.cg * gap)
            ys0 = graded(0.0, self.Y, [0.0], dw, grow, dmax)

            def yrow(d):
                """y grid of a row at distance d from the wall foot: growth gy at the foot, grow beyond zb."""
                if self.gy is None or not self.floor or d >= self.zb:
                    return ys0
                return graded(0.0, self.Y, [0.0], dw, min(grow, gy + (grow - gy) * d / self.zb), dmax)

            if self.floor:
                zs = np.unique(np.concatenate([graded(0.0, self.Z, [h], dw, grow, dmax),
                                               graded(0.0, self.Z, [0.0], dc, grow, dmax)]))
                zs = _thin(zs, dw, grow, h, dc)
            else:
                zs = np.concatenate([h - graded(0.0, self.Z, [0.0], dw, grow, dmax)[:0:-1],
                                     h + graded(0.0, self.Z, [0.0], dw, grow, dmax)])
            for z in zs:
                for y in yrow(z):
                    r = np.hypot(y, z - h)
                    sp = min(dmax, dw + grow * r)
                    if self.floor:
                        sp = min(sp, dc + grow * z + gy * y if self.gy is not None else dc + grow * np.hypot(y, z))
                    if self.floor and off > 0 and z < off * sp:
                        continue                       # this region is covered by the strip sources
                    Xs.append((xw + sgn * off * sp, y, z))
                    Ks.append(k)
                    Ss.append(sp)
            if self.floor:
                xs = graded(0.0, self.Xs, [0.0], dc, grow, dmax)
                if off == 0:
                    xs = xs[1:]                        # x = 0 is the wall-face point at z = 0
                for x in xs:
                    for y in yrow(x):
                        sp = min(dmax, dc + grow * x + gy * abs(y), dw + grow * np.hypot(x + gap + 1, np.hypot(y, h)))
                        Xs.append((xw + sgn * (x + off * sp), y, off * sp))
                        Ks.append(2 + k)
                        Ss.append(sp)
        return dict(X=np.array(Xs).T, kind=np.array(Ks), sp=np.array(Ss))


def _thin(zs, dw, grow, h, d0):
    """Merge two graded sets, dropping points closer than half the local target spacing."""
    out = [zs[0]]
    for z in zs[1:]:
        tgt = min(dw + grow * abs(z - h), d0 + grow * z)
        if z - out[-1] >= 0.5 * tgt:
            out.append(z)
    if out[-1] != zs[-1]:
        out[-1] = zs[-1]
    return np.array(out)


# ------------------------------------------------------------------------------------------- free-space kernels
def stokeslet(R, f):
    """Free Stokeslet u = f/r + (f.r) r/r^3 at separations R (3, P) for force f (3,) or (3, P).
    Returns u (3, P), g (3, 3, P) with g[k][i] = d_k u_i, p (P) (p = 2 f.r/r^3)."""
    r2 = np.sum(R * R, 0)
    r = np.sqrt(r2)
    f = np.broadcast_to(np.asarray(f, float).reshape(3, -1), R.shape)
    fr = np.sum(f * R, 0)
    u = f / r + fr * R / r ** 3
    g = np.empty((3, 3) + r.shape)
    for k in range(3):
        for i in range(3):
            g[k, i] = (-f[i] * R[k] + f[k] * R[i] + (i == k) * fr) / r ** 3 - 3 * fr * R[i] * R[k] / r ** 5
    return u, g, 2 * fr / r ** 3


def source(R):
    """1/r and its gradient."""
    r = np.sqrt(np.sum(R * R, 0))
    return 1 / r, -R / r ** 3


def blake_reflected(X, S, sy=1.0, grad=True, chunk=200):
    """Chunked over field points; see _blake."""
    P, Ns = X.shape[1], S.shape[1]
    u = np.zeros((3, P, Ns, 3))
    g = np.zeros((3, 3, P, Ns, 3)) if grad else None
    for c0 in range(0, P, chunk):
        sl = slice(c0, c0 + chunk)
        uu, gg = _blake(X[:, sl], S, sy, grad)
        u[:, sl] = uu
        if grad:
            g[:, :, sl] = gg
    return u, g


def _blake(X, S, sy=1.0, grad=True):
    """Image part (Blake 1971) of unit point forces at S (3, Ns) above a no-slip plane z = 0, at points X (3, P):
    u_i = -G_ij(R) + 2 s (d_ja d_ak - d_j3 d_3k) d/dR_k [s R_i/R^3 - (d_i3/R + R_i R_3/R^3)],  R = x - S*,
    with G the Stokeslet of stokeslet() (no 8 pi). Force j = 1 is multiplied by sy.
    Returns u (3, P, Ns, 3) and g (3, 3, P, Ns, 3) (g[k][i] = d_k u_i), the gradient by complex-step
    differentiation (exact to round-off)."""
    P, Ns = X.shape[1], S.shape[1]

    def vel(Xc):
        Rv = Xc[:, :, None] - (S * np.array([1, 1, -1])[:, None])[:, None, :]        # (3, P, Ns)
        s = S[2][None, :]
        R2 = Rv[0] ** 2 + Rv[1] ** 2 + Rv[2] ** 2
        R = np.sqrt(R2)
        R3, R5, R7 = R ** 3, R ** 5, R ** 7
        u = np.zeros((3, P, Ns, 3), dtype=Rv.dtype)
        # Stokeslet image -G_ij(R)
        for i in range(3):
            for j in range(3):
                u[i, ..., j] = -((i == j) / R + Rv[i] * Rv[j] / R3)
        # Q_i = s R_i/R^3 - (d_i3/R + R_i R_3/R^3); dQ_i/dR_k
        for i in range(3):
            for k in range(3):
                dQ = s * ((i == k) / R3 - 3 * Rv[i] * Rv[k] / R5) \
                    - (-(i == 2) * Rv[k] / R3 + ((i == k) * Rv[2] + (k == 2) * Rv[i]) / R3
                       - 3 * Rv[i] * Rv[2] * Rv[k] / R5)
                for j in range(3):
                    coef = (1.0 if (j == k and j < 2) else 0.0) - (1.0 if (j == 2 and k == 2) else 0.0)
                    if coef:
                        u[i, ..., j] = u[i, ..., j] + 2 * s * coef * dQ
        u[..., 1] *= sy
        return u
    if not grad:
        return vel(X.astype(float)), None
    u = vel(X.astype(complex)).real
    eps = 1e-30
    g = np.zeros((3, 3, P, Ns, 3))
    for k in range(3):
        Xc = X.astype(complex)
        Xc[k] = Xc[k] + 1j * eps
        g[k] = vel(Xc).imag / eps
    return u, g
