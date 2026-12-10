"""Flow-field quantities of a solved problem: velocity on a grid (streamlines), liquid crossing the interface, and the
dissipation budget (slip, viscous in each medium, Darcy friction, interface stress jump).

Azimuthal structure: 'ax' amplitudes are independent of phi (integral 2 pi); 'as' amplitudes multiply cos(phi) or
sin(phi) (integral of the square: pi); 'sw' amplitudes are independent of phi (2 pi).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from mfs import Bisected, sphere_velocity

AZ = {'ax': 2 * np.pi, 'sw': 2 * np.pi, 'as': np.pi}


def grid_mats(pb, case, rho, z, stress=False, chunk=300, tag=None):
    """Unit-source field matrices (Np, Ncols) at points (rho, z) (both media), cached on the solver under `tag`."""
    key = ('grid', case, tag, stress)
    if tag is not None and key in pb._cache:
        return pb._cache[key]
    out = {}
    for sd in ('C', 'P'):
        idx = np.where((z < 0) if sd == 'C' else (z >= 0))[0]
        for i in range(0, len(idx), chunk):
            j = idx[i:i + chunk]
            _, f = pb.cyl_fields(case, sd, rho[j], z[j], stress=stress)
            for q, v in f.items():
                out.setdefault(q, np.zeros((len(rho), v.shape[1])))[j] = v
    if tag is not None:
        pb._cache[key] = out
    return out


def chunked_field(pb, case, coef, rho, z, stress=False, tag=None):
    m = grid_mats(pb, case, rho, z, stress=stress, tag=tag)
    return {q: v @ coef for q, v in m.items()}


def _gauss01(n, grade=1.0):
    x, w = leggauss(n)
    t, wt = 0.5 * (x + 1), 0.5 * w
    return t ** grade, wt * grade * t ** (grade - 1)


def volume_grid(side, alpha, rmax=8.0, nr=48, nmu=40):
    """Quadrature over one medium for 1 < r < rmax: r = 1 + (rmax - 1) t^2 (graded towards the sphere) and
    mu = |cos theta| = s^3 (graded towards the interface). Returns rho, z and the weights of dV / (azimuthal factor).
    The Hankel quadrature of the solver resolves the Bessel oscillations only for rho up to about 2 pi / kpanel x 3,
    so rmax must stay below that (kpanel = 1 for rmax = 8)."""
    t, wt = _gauss01(nr, 2.0)
    r = 1 + (rmax - 1) * t
    wr = wt * (rmax - 1)
    mu, wmu = _gauss01(nmu, 3.0)
    R, MU = np.meshgrid(r, mu, indexing='ij')
    W = np.outer(wr, wmu) * R ** 2
    sgn = 1.0 if side == 'P' else -1.0
    rho = (R * np.sqrt(1 - MU ** 2)).ravel()
    z = (sgn * R * MU).ravel()
    return rho, z, W.ravel()


def dissipation_density(f, lam, alpha, case):
    """Viscous (2 lam e:e) and Darcy (lam alpha^2 |u|^2) densities, already integrated over phi / AZ."""
    P = f['P']
    err = (f['s_rr'] + P) / (2 * lam)
    ezz = (f['s_zz'] + P) / (2 * lam)
    epp = -(err + ezz)
    erz = f['s_rz'] / (2 * lam)
    erp = f['s_rp'] / (2 * lam)
    epz = f['s_pz'] / (2 * lam)
    if case == 'sw':
        err = ezz = epp = erz = 0 * P
    ee = err ** 2 + ezz ** 2 + epp ** 2 + 2 * (erz ** 2 + erp ** 2 + epz ** 2)
    uu = f['Ur'] ** 2 + f['Up'] ** 2 + f['Uz'] ** 2
    return 2 * lam * ee, lam * alpha ** 2 * uu


def interface_grid(n=120, rmax=8.0):
    """rho in (1, rmax) on z = 0, graded at the contact circle."""
    t, wt = _gauss01(n, 2.0)
    rho = 1 + (rmax - 1) * t
    return rho, wt * (rmax - 1) * rho


def budget(pb, case, coef, which='t', beta=None, nr=40, nmu=40, nint=120):
    """Dissipation budget of one solved unit motion; every term already includes the azimuthal factor.
    Returns dict: slip_C, slip_P, visc_C, visc_P, darcy, jump, total (sum of terms), work (= -F.U or -T.Omega)."""
    b = pb.beta if beta is None else beta
    az = AZ[case]
    out = {}
    # surface: slip dissipation |sigma_t|^2 / beta on each hemisphere
    th, w, groups = pb.nodes(pb.Mf, True)
    cols, st = pb.states(case, th)
    s_t = {k: st[k] @ coef for k in ('srth', 'srph')}
    for idx, sd in groups:
        if np.isinf(b) or b == 0:
            out[f'slip_{sd}'] = 0.0
        else:
            if case == 'ax':
                q = s_t['srth'] ** 2
            elif case == 'sw':
                q = s_t['srph'] ** 2
            else:
                q = s_t['srth'] ** 2 + s_t['srph'] ** 2
            out[f'slip_{sd}'] = az * np.sum(w[idx] * q[idx]) / b
    # volumes
    for sd in ('C', 'P'):
        med = pb.medium(sd)
        rho, z, wv = volume_grid(sd, max(pb.P.alpha, 1e-9), nr=nr, nmu=nmu)
        f = chunked_field(pb, case, coef, rho, z, stress=True, tag=('vol', sd))
        dv, dd = dissipation_density(f, med.lam, med.alpha, case)
        out[f'visc_{sd}'] = az * np.sum(wv * dv)
        if sd == 'P':
            out['darcy'] = az * np.sum(wv * dd)
    # interface stress jump: beta_s alpha sqrt(lam) |u_h|^2
    rho, wi = interface_grid(nint)
    f = chunked_field(pb, case, coef, rho, np.zeros_like(rho) - 1e-12, stress=False, tag=('if', nint))
    uh2 = f['Ur'] ** 2 + f['Up'] ** 2
    out['jump'] = az * pb.Sj * np.sum(wi * uh2)
    out['total'] = sum(out.values())
    return out


def collar(pb, case, coef, n=400, rmax=8.0):
    """Liquid crossing the interface next to the particle. Along z = 0 the normal-velocity amplitude W(rho) of the
    solved flow keeps the sign it has at the contact circle out to the reversal radius rho0 (first zero). Returns
    rho0 and the flux through the annulus 1 < rho < rho0: for 'ax' 2 pi int W rho drho (positive = into P); for
    'as' (W cos phi) the flux in one direction, int |W| rho drho * 2 (= int over phi of max(W cos phi, 0))."""
    t = np.linspace(0, 1, n + 1)[1:] ** 2
    rho = 1 + (rmax - 1) * t
    f = chunked_field(pb, case, coef, rho, np.zeros_like(rho) - 1e-12, stress=False, tag=('collar', n))
    W = f['Uz']
    sgn = np.sign(W[0])
    k = np.where(np.sign(W) != sgn)[0]
    if len(k) == 0:
        return np.nan, np.nan
    k = k[0]
    r0 = rho[k - 1] - W[k - 1] * (rho[k] - rho[k - 1]) / (W[k] - W[k - 1])
    rr = np.concatenate([[1.0], rho[:k], [r0]])
    ww = np.concatenate([[W[0]], W[:k], [0.0]])
    q = np.trapezoid(ww * rr, rr)
    return r0, (2 * np.pi * q if case == 'ax' else 2 * abs(q))
