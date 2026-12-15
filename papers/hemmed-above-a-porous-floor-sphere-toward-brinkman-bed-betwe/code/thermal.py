"""Temperature disturbance of the sphere above a conducting bed: exterior harmonics with exact mirror images.

Floor coordinates (floor z = 0, sphere centre (0, 0, h)). Gas conductivity 1, bed kb (= k_b/k), particle kp (= k*).
Far field: T_inf = d . x (unit gradient E in direction d, lengths a, temperature E a). For d = e_z the bed far field
is z/kb, so T_inf satisfies the floor conditions by itself.
A gas harmonic Hc(m, j) about the centre reflects at the floor as R (-1)^j Hc(m, j) about the image point (0, 0, -h),
R = (1 - kb)/(1 + kb); in the bed it is (1 + R) Hc(m, j) about the centre. kb = 0: insulated floor (R = 1);
kb = inf: floor at the far-field temperature (R = -1).
"""
import numpy as np
from scipy.special import lpmv, gammaln
from images import Harm, Spec, TWO_PI


def ext_generators(N, mmax=None):
    mmax = N if mmax is None else mmax
    return [(m, n - m) for m in range(0, mmax + 1) for n in range(m, N + 1)]


def int_generators(N, mmax=None):
    mmax = N if mmax is None else mmax
    return [(m, n) for m in range(0, mmax + 1) for n in range(m, N + 1)]


def ext_scale(m, j):
    n = m + j
    return np.exp(-(gammaln(j + 1) + 0.5 * gammaln(n + m + 1) - 0.5 * gammaln(n - m + 1)))


class ThermalSphere:
    def __init__(self, h, kb, N, mmax=None):
        self.h, self.kb, self.N = h, kb, N
        self.R = -1.0 if np.isinf(kb) else (1.0 - kb) / (1.0 + kb)
        self.ext = ext_generators(N, mmax)
        self.int = int_generators(N, mmax)
        self.sc = np.array([ext_scale(m, j) for m, j in self.ext])

    def gas(self, X, image=True):
        """Gas-side T and grad T of the exterior generators (with images) at floor-coordinate points X (3, P).
        Returns T (P, G), gT (3, P, G)."""
        Xl = X - np.array([0, 0, self.h])[:, None]
        hm = Harm(Xl)
        G = len(self.ext)
        T = np.zeros((X.shape[1], G))
        gT = np.zeros((3, X.shape[1], G))
        hi = Harm(X + np.array([0, 0, self.h])[:, None]) if image else None
        for c, (m, j) in enumerate(self.ext):
            v = hm.H(m, j)
            g = hm.grad(m, j)
            if image and self.R != 0:
                f = self.R * (-1.0) ** j
                v = v + f * hi.H(m, j)
                g = [g[k] + f * hi.grad(m, j)[k] for k in range(3)]
            T[:, c] = v.real * self.sc[c]
            gT[:, :, c] = np.array(g).real * self.sc[c]
        return T, gT

    def interior(self, n_hat):
        """Interior growing harmonics r^n Pt_n^m cos(m phi) on the unit sphere: value and d/dr (= n value)."""
        mu = n_hat[2]
        ph = np.arctan2(n_hat[1], n_hat[0])
        V = np.array([(-1.0) ** m * lpmv(m, n, mu) * np.cos(m * ph) for m, n in self.int]).T
        nn = np.array([n for m, n in self.int])
        return V, V * nn

    def floor_creep_spec(self, K, Cb):
        """Poloidal creep amplitude c_l = Cb i kappa T^(floor) for each exterior generator, as a list of Specs
        (one per azimuthal order, columns in generator order). Floor T = (1 + R) x incident."""
        out = {}
        for c, (m, j) in enumerate(self.ext):
            Hh = (1j ** m) * K.k ** (m + j - 1) * np.exp(-K.k * self.h) / TWO_PI
            cl = Cb * 1j * K.k * (1.0 + self.R) * Hh * self.sc[c]
            out.setdefault(m, []).append((c, cl))
        return out


def far_field(d, X, kb=None):
    """T_inf = d . x in the gas and its gradient."""
    d = np.asarray(d, float)
    return d @ X, np.repeat(d[:, None], X.shape[1], 1)
