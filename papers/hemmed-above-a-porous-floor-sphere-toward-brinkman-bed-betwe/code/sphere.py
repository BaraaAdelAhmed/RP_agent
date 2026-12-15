"""Sphere-centred singular generators with their exact floor images, evaluated on the sphere (and elsewhere).

Floor coordinates: floor z = 0, sphere centre (0, 0, h), radius 1. Generators (see images.py) of degree n = m + j:
    m = 0: ('gz', 0, n-1), ('pot', 0, n)              n = 1..N   (axisymmetric, no swirl)
    m >= 1: ('gz', m, n-m), ('gd', m, n-m), ('pot', m, n-m)   n = m..N
The real part of each is one basis field, symmetric about y = 0. The force on the sphere is 8 pi times the
coefficient of ('gz', 0, 0) along z, with a minus sign (force on the sphere); likewise Re ('gd', 1, 0) along x.
"""
import numpy as np
from images import direct, incident, field_values, nodes, Harm


def generators(N, mmax=None):
    mmax = N if mmax is None else mmax
    g = []
    for m in range(0, mmax + 1):
        for n in range(max(m, 1), N + 1):
            if m == 0:
                g += [('gz', 0, n - 1), ('pot', 0, n)]
            else:
                g += [('gz', m, n - m), ('gd', m, n - m), ('pot', m, n - m)]
    return g


def gen_scale(kind, m, j):
    """Rough size of a generator on the unit sphere, used to normalize the columns: ~ (n+m)!/... via j! m! 2^m."""
    from math import lgamma, log
    n = m + j
    return np.exp(-(lgamma(j + 1) + lgamma(2 * m + 1) / 2 + lgamma(j + 2 * m + 1) / 2 - lgamma(m + 1)))


class SphereImages:
    """Total (direct + floor image) velocity, gradient and pressure of the sphere generators at given points."""

    def __init__(self, floor, h, N, mmax=None, gens=None):
        self.floor, self.h, self.N = floor, h, N
        self.gens = generators(N, mmax) if gens is None else gens
        self.sc = np.array([gen_scale(*g) for g in self.gens])

    def kern(self, zmin, rho_max):
        kq, wq = nodes(self.h + zmin, self.N + 2, rho_max=rho_max)
        return self.floor.kern(kq, wq)

    def _image_part(self, X, grad):
        from images import Cache
        G = len(self.gens)
        P = X.shape[1]
        u = np.zeros((3, P, G))
        g = np.zeros((3, 3, P, G))
        p = np.zeros((P, G))
        rho = np.hypot(X[0], X[1])
        phi = np.arctan2(X[1], X[0])
        K = self.kern(max(X[2].min(), 0.0), rho.max())
        cache = Cache(K, rho, phi, X[2])
        for m in sorted({m for (_, m, _) in self.gens}):
            idx = [c for c, gg in enumerate(self.gens) if gg[1] == m]
            R = None
            for c in idx:
                kind, _, j = self.gens[c]
                Rc, _ = self.floor.respond(incident(kind, m, j, K, self.h), K)
                R = Rc if R is None else _hcat(R, Rc)
            ur, gr, pr = field_values(R, K, rho, phi, X[2], grad=grad, cache=cache)
            s = self.sc[idx]
            u[..., idx] = ur.real * s
            if grad:
                g[..., idx] = gr.real * s
            p[:, idx] = pr.real * s
        return u, g, p

    def fields(self, X, grad=True, image=True, direct_part=True, chunk=160):
        """X: (3, P) floor coordinates (z > 0). Returns real u (3, P, G), g (3, 3, P, G), p (P, G)."""
        P, G = X.shape[1], len(self.gens)
        Xl = X - np.array([0, 0, self.h])[:, None]
        u = np.zeros((3, P, G))
        g = np.zeros((3, 3, P, G))
        p = np.zeros((P, G))
        if direct_part:
            hm = Harm(Xl)
            for c, (kind, m, j) in enumerate(self.gens):
                ud, gd, pd = direct(kind, m, j, Xl, hm)
                u[..., c] = ud.real * self.sc[c]
                g[..., c] = gd.real * self.sc[c]
                p[:, c] = pd.real * self.sc[c]
        if image and self.floor.kind != 'none':
            rho_all = np.hypot(X[0], X[1])
            order = np.argsort(rho_all)
            for c0 in range(0, P, chunk):
                idp = order[c0:c0 + chunk]
                ur, gr, pr = self._image_part(X[:, idp], grad)
                u[:, idp] += ur
                if grad:
                    g[:, :, idp] += gr
                p[idp] += pr
        return u, g, p


def _hcat(F1, F2):
    from images import Field, Spec

    def cat(a, b):
        keys = set(a.t) | set(b.t)
        out = {}
        for k in keys:
            if k in a.t and k in b.t:
                out[k] = (np.hstack([a.t[k][0], b.t[k][0]]), np.hstack([a.t[k][1], b.t[k][1]]))
            else:
                raise ValueError("mismatched spectral terms")
        return Spec(out)
    return Field(cat(F1.l, F2.l), cat(F1.t, F2.t), cat(F1.zc, F2.zc), cat(F1.p, F2.p))


def sphere_points(nth, nph):
    """Points on the half sphere y >= 0 (phi in [0, pi]), theta from +z at the midpoints of nth equal intervals.
    Returns X (3, P) relative to the centre and the unit normals (the same array values)."""
    th = np.pi * (np.arange(nth) + 0.5) / nth
    ph = np.array([0.0]) if nph == 1 else np.pi * np.arange(nph) / (nph - 1)
    T, Ph = np.meshgrid(th, ph, indexing='ij')
    n = np.array([np.sin(T) * np.cos(Ph), np.sin(T) * np.sin(Ph), np.cos(T)]).reshape(3, -1)
    return n.copy(), n


def frames(n):
    """Spherical unit vectors (e_theta, e_phi) at unit normals n (3, P)."""
    th = np.arccos(np.clip(n[2], -1, 1))
    ph = np.arctan2(n[1], n[0])
    et = np.array([np.cos(th) * np.cos(ph), np.cos(th) * np.sin(ph), -np.sin(th)])
    ep = np.array([-np.sin(ph), np.cos(ph), 0 * ph])
    return et, ep


def slip_rows(u, g, n, Kn):
    """Rows of the sphere conditions for basis fields: normal velocity and tangential (v - Kn tau.n).
    Returns array (3P, G) ordered [normal, theta, phi]."""
    et, ep = frames(n)
    tn = np.einsum('ijpg,jp->ipg', g, n) + np.einsum('jipg,jp->ipg', g, n)  # tau_ij n_j, g[k][i] = d_k u_i
    w = u - Kn * tn
    rn = np.einsum('ipg,ip->pg', u, n)
    rt = np.einsum('ipg,ip->pg', w, et)
    rp = np.einsum('ipg,ip->pg', w, ep)
    return np.vstack([rn, rt, rp])
