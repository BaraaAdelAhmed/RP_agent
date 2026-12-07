"""Independent check: slip sphere (or rigid sphere) moving normal to a rigid
no-slip plane, Stimson-Jeffery stream function in bipolar coordinates.
The basis satisfies Stokes' equations and the wall conditions exactly; the
kinematic and Navier-slip conditions on the sphere are imposed by least squares.
Drag ratio is returned relative to the unbounded slip-sphere (Basset) drag.
The least-squares system becomes ill-conditioned for N > ~50, so with slip it is used only for delta <= 0.9
(4 significant figures at delta = 0.9; 10+ digits for delta <= 0.6)."""
import numpy as np
from scipy.special import eval_legendre


def _basis(xi, eta, c, N):
    """psi_n and its (xi, eta) partials for the 2N wall-satisfying functions."""
    h = np.cosh(xi) - np.cos(eta)
    mu = np.cos(eta)
    out = []
    for n in range(1, N + 1):
        p, q = n - 0.5, n + 1.5
        P = [eval_legendre(k, mu) for k in (n - 1, n, n + 1)]
        G = (P[0] - P[2]) / (2 * n + 1)
        dG_deta = np.sin(eta) * P[1]            # dG/dmu = -P_n, dmu/deta = -sin
        f1 = np.cosh(p * xi) - np.cosh(q * xi)
        f1x = p * np.sinh(p * xi) - q * np.sinh(q * xi)
        f2 = q * np.sinh(p * xi) - p * np.sinh(q * xi)
        f2x = p * q * (np.cosh(p * xi) - np.cosh(q * xi))
        for f, fx in ((f1, f1x), (f2, f2x)):
            hp = h ** -1.5
            psi = hp * f * G
            pxi = hp * (fx * G - 1.5 * np.sinh(xi) / h * f * G)
            peta = hp * (f * dG_deta - 1.5 * np.sin(eta) / h * f * G)
            out.append((psi, pxi, peta))
    return out


def _vel(xi, eta, c, N):
    """velocity (u_rho, u_z) of every basis function at (xi, eta)."""
    h = np.cosh(xi) - np.cos(eta)
    rho = c * np.sin(eta) / h
    z_x = c * (1 - np.cosh(xi) * np.cos(eta)) / h**2
    z_e = -c * np.sinh(xi) * np.sin(eta) / h**2
    r_x, r_e = z_e, -z_x
    det = z_x * r_e - z_e * r_x
    res = []
    for psi, px, pe in _basis(xi, eta, c, N):
        pz = (r_e * px - r_x * pe) / det
        pr = (-z_e * px + z_x * pe) / det
        res.append((-pz / rho, pr / rho))
    return np.array(res)          # (2N, 2, npts)


def solve(delta, beta, N=None, M=None, cs=1e-30):
    """delta = a/h (radius / centre-to-wall distance); beta = beta* (inf = no slip)."""
    xi0 = np.arccosh(1.0 / delta)
    a = 1.0
    c = a * np.sinh(xi0)
    if N is None:
        N = int(min(140, 25 + 12 / xi0))
    if M is None:
        M = 3 * N
    eta, _ = np.polynomial.legendre.leggauss(M)
    eta = 0.5 * np.pi * (eta + 1)
    zc = c / np.tanh(xi0)
    hh = np.cosh(xi0) - np.cos(eta)
    rho = c * np.sin(eta) / hh
    z = c * np.sinh(xi0) / hh
    nr, nz = rho / a, (z - zc) / a
    tr, tz = nz, -nr
    u = _vel(xi0 + 0j, eta, c, N).real
    dux = _vel(xi0 + 1j * cs, eta, c, N).imag / cs
    due = _vel(xi0, eta + 1j * cs, c, N).imag / cs
    z_x = c * (1 - np.cosh(xi0) * np.cos(eta)) / hh**2
    z_e = -c * np.sinh(xi0) * np.sin(eta) / hh**2
    r_x, r_e = z_e, -z_x
    det = z_x * r_e - z_e * r_x
    du_dz = (r_e * dux - r_x * due) / det
    du_dr = (-z_e * dux + z_x * due) / det
    urho, uz = u[:, 0], u[:, 1]
    e_rr = du_dr[:, 0]
    e_zz = du_dz[:, 1]
    e_rz = 0.5 * (du_dz[:, 0] + du_dr[:, 1])
    tt = 2 * (tr * (e_rr * nr + e_rz * nz) + tz * (e_rz * nr + e_zz * nz))  # mu=1
    V = 1.0
    A1 = urho * nr + uz * nz
    b1 = V * nz * np.ones(M)
    ut = urho * tr + uz * tz
    if np.isinf(beta):
        A2, b2 = ut, V * tz * np.ones(M)
    else:
        A2, b2 = ut - tt / beta, V * tz * np.ones(M)
    A = np.vstack([A1.T, A2.T])
    b = np.concatenate([b1, b2])
    sc = np.linalg.norm(A, axis=0)
    x = np.linalg.lstsq(A / sc, b, rcond=None)[0] / sc
    Bsum = sum(x[1::2]) * 2.0
    F = 2 * np.sqrt(2) * np.pi / c * Bsum
    basset = 6 * np.pi * (1 + 2 / beta) / (1 + 3 / beta) if not np.isinf(beta) else 6 * np.pi
    res = np.linalg.norm(A @ x - b) / np.linalg.norm(b)
    return F / basset, res
