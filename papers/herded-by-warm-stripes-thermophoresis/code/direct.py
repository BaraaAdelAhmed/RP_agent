"""Direct least-squares collocation of the full problem (independent cross-check of solver.py at moderate gaps).

Scales: lengths a, temperature disturbance A, velocities V_a = nu A / (T0 a), viscosity mu.  The sphere centre
is at height H above the wall z = 0 and at lateral phase phi = k x_c.  Physical results are Im[exp(i phi) X]
of complex amplitudes X; by the mirror symmetry of the heater,
    U_x = U_ref f_x cos(phi),  U_z = U_ref [f_z sin(phi) - G m],  Omega_y = (U_ref / a) f_O cos(phi),
with U_ref = C_s nu A k / T0 = C_s ka V_a.

Parameters: ka, H, kappa = k_p/k_f, Kn = l/a; C_t, C_m, C_s, C_h (particle), beta = C_sw/C_s (wall creep).
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np

import thermal
from flow import RingMFS, sphere_frame

COEF = dict(Ct=2.18, Cm=1.14, Cs=1.17, Ch=3.0)      # Talbot et al. (1980); C_h as in Chang and Keh (2012)


def discretisation(H, Nr=None):
    """Source rings and collocation angles, graded toward the wall (theta = pi) as the gap closes."""
    gap = H - 1.0
    if Nr is None:
        Nr = 24 if gap > 1.0 else (32 if gap > 0.3 else (44 if gap > 0.1 else 60))
    u = (np.arange(Nr) + 0.5) / Nr
    # grading: map u -> theta with clustering near pi controlled by the gap
    c = min(1.0, max(0.0, 1.0 - gap)) * 0.85
    theta_s = np.pi * (u + c * np.sin(np.pi * u) * u / np.pi * 0 + 0.0)
    theta_s = np.pi * (u - c * np.sin(2 * np.pi * u) / (2 * np.pi) * (u > 0.5) * 1.0)
    theta_s = np.pi * np.where(u > 0.5, 1 - (1 - u) ** (1 + c) * 0.5 ** (-c), u)
    rho = 0.80 if gap > 0.5 else (0.85 if gap > 0.15 else 0.9)
    v = (np.arange(3 * Nr) + 0.5) / (3 * Nr)
    theta_c = np.pi * np.where(v > 0.5, 1 - (1 - v) ** (1 + c) * 0.5 ** (-c), v)
    return theta_s, rho, theta_c


def creep_cell(X, ka, H, beta, Cs):
    """Complex amplitude of the wall-creep cell (velocity, in V_a) at points X relative to the centre; the wall
    creep speed is C_sw ka = beta Cs ka.  Physical velocity: Im[exp(i phi) u]."""
    x, z = X[:, 0], X[:, 2] + H
    Uw = beta * Cs * ka
    e = Uw * np.exp(1j * ka * x - ka * z)
    return np.stack([1j * (1 - ka * z) * e, np.zeros_like(e), ka * z * e], -1)


def _grad_fd(fun, X, h=1e-5):
    g = np.zeros(X.shape + (3,), dtype=complex)               # g[p, i, j] = d u_i/d x_j
    for j in range(3):
        d = np.zeros(3); d[j] = h
        g[:, :, j] = (fun(X + d) - fun(X - d)) / (2 * h)
    return g


def solve_mode(m, ka, H, kappa, Kn, Ct, Cm, Cs, Ch, beta, thermal_on=True, creep_on=True, rigid=None,
               force_z=0.0, Nr=None, Nth=None, K=64, return_all=False):
    """Least-squares collocation for azimuthal mode m (0 or 1).  Returns the complex motion unknowns:
    m = 0: [U_z];  m = 1: [U_x, Omega_y];  m >= 2: no motion (the force and torque of these modes vanish), only the
    ring amplitudes, which are needed for the flow field.  `rigid` prescribes the motion (resistance problems)."""
    Ctt, Cmm = Ct * Kn, Cm * Kn
    theta_s, rho, theta_c = discretisation(H, Nr)
    mfs = RingMFS(m, H, theta_s, rho, K)
    phi0 = np.pi / (4 * m) if m >= 1 else 0.0              # cos(m phi0) and sin(m phi0) both nonzero
    vp = np.full_like(theta_c, phi0)
    er, et, ep = sphere_frame(theta_c, vp)
    Xrel = er                                                   # collocation points relative to centre (r = 1)
    Xabs = Xrel + np.array([0, 0, H])
    A = mfs.velocity_matrix(Xabs)                               # (P, 3, Q)
    G = mfs.gradient_matrix(Xabs)                               # (P, 3, 3, Q)
    S = G + np.swapaxes(G, 1, 2)                                # strain-rate (stress with mu = 1, minus pressure)
    trac = np.einsum("pijq,pj->piq", S, er)                     # tau . n (tangential part used only)
    cm, sm = np.cos(m * phi0), np.sin(m * phi0)
    comps = [("r", er, cm), ("t", et, cm)] + ([("p", ep, sm)] if m >= 1 else [])

    # data: background creep cell and its traction, projected on mode m (FFT over varphi)
    Kf = 64
    vpf = 2 * np.pi * np.arange(Kf) / Kf
    TT, VV = np.meshgrid(theta_c, vpf, indexing="ij")
    erf, etf, epf = sphere_frame(TT, VV)
    def bg(Xr):
        return creep_cell(Xr, ka, H, beta, Cs) if creep_on else np.zeros(Xr.shape, dtype=complex)
    Xf = erf.reshape(-1, 3)
    ub = bg(Xf).reshape(TT.shape + (3,))
    gb = _grad_fd(bg, Xf).reshape(TT.shape + (3, 3))
    tb = np.einsum("tvij,tvj->tvi", gb + np.swapaxes(gb, -1, -2), erf)
    def proj(field, e, kind):
        val = np.einsum("tvi,tvi->tv", field, e)
        w = np.cos(m * VV) if kind != "p" else np.sin(m * VV)
        norm = (1.0 / Kf) if m == 0 else (2.0 / Kf)
        return norm * np.sum(val * w, axis=1)
    # thermal slip (mode m)
    if thermal_on:
        alpha, b = thermal.solve_mode(m, ka, H, kappa, Ctt, N=thermal_N(H, ka))
        Gt, Gp, Ht, Hp = thermal.surface_fields(m, alpha, b, theta_c)
    else:
        Gt = Gp = Ht = Hp = np.zeros_like(theta_c, dtype=complex)

    # assemble rows: unknowns [ring amplitudes (Q), motion (nm)]
    Q = A.shape[2]
    keep = np.ones(Q, bool)
    if m == 0:
        keep[1::3] = False                                      # c_phi has no effect for m = 0
    nm = 1 if m == 0 else (2 if m == 1 else 0)
    rows, rhs = [], []
    for name, e, fac in comps:
        Arow = np.einsum("piq,pi->pq", A, e)
        if name == "r":
            M = Arow
            data = -proj(ub, erf if True else None, "r")
            therm = 0.0
        else:
            M = Arow - Cmm * np.einsum("piq,pi->pq", trac, e)
            ef = etf if name == "t" else epf
            data = -proj(ub, ef, name) + Cmm * proj(tb, ef, name)
            therm = (Cs * Gt - Cmm * Ch * Ht) if name == "t" else (Cs * Gp - Cmm * Ch * Hp)
        # rigid-body motion columns (amplitudes of the mode at phi0 divided by fac)
        rig = np.zeros((len(theta_c), nm))
        if m == 0:
            rig[:, 0] = e[:, 2]                                 # U_z e_z . e
        elif m == 1:
            rig[:, 0] = e[:, 0]                                 # U_x e_x . e
            om = np.cross(np.array([0.0, 1.0, 0.0]), Xrel)      # Omega_y e_y x r
            rig[:, 1] = np.einsum("pi,pi->p", om, e)
        Mfull = np.hstack([M[:, keep] / fac, -rig / fac])
        rows.append(Mfull); rhs.append(data + therm)
    Mat = np.vstack(rows); R = np.concatenate(rhs)
    F, L = mfs.force_torque(H)
    wgt = 1e3
    if m == 0:
        crow = np.concatenate([F[2, keep], np.zeros(nm)]); cr = [force_z]
        cons = [crow]
    elif m >= 2:
        cons, cr = [], []
    else:
        cons = [np.concatenate([F[0, keep], np.zeros(nm)]), np.concatenate([L[1, keep], np.zeros(nm)])]
        cr = [0.0, 0.0]
    if rigid is not None:                                       # resistance problem: prescribe the motion
        cons = []; cr = []
        for k, val in enumerate(rigid):
            c = np.zeros(Mat.shape[1]); c[Q - (~keep).sum() + k] = 1.0
            cons.append(c); cr.append(val)
    if cons:
        Mat = np.vstack([Mat] + [wgt * c for c in cons]); R = np.concatenate([R, wgt * np.array(cr, dtype=complex)])
    scale = np.linalg.norm(Mat, axis=0); scale[scale == 0] = 1
    sol, *_ = np.linalg.lstsq(Mat / scale, R, rcond=None)
    sol = sol / scale
    motion = sol[len(sol) - nm:]
    if return_all:
        amps = sol[:len(sol) - nm]
        Fh = F[:, keep] @ amps; Lh = L[:, keep] @ amps
        nc = len(cons)
        resvec = (Mat[:len(Mat) - nc] @ sol - R[:len(R) - nc])
        full = np.zeros(Q, dtype=complex); full[keep] = amps
        return dict(motion=motion, F=Fh, L=Lh, residual=np.abs(resvec).max(), amps=amps, amps_full=full,
                    resvec=resvec, theta_c=theta_c, theta_s=theta_s, rho=rho, K=K)
    return motion


def thermal_N(H, ka):
    """Truncation of the thermal multipoles: the image terms decay as (2H - 1)^-l, so N is chosen for 1e-10."""
    return int(np.clip(np.ceil(23.0 / np.log(2 * H - 1)) + 10 * ka, 30, 600))


def brock_factor(kappa, Kn, Ct=COEF["Ct"], Cm=COEF["Cm"], Cs=COEF["Cs"], Ch=COEF["Ch"]):
    """Isolated-sphere thermophoretic velocity divided by C_s nu |grad T| / T0 (formulation of the slip condition
    with the frictional-slip factor 1 + 2 C_m Kn and the thermal-stress slip of Chang and Keh 2012)."""
    Ctt, Cmm = Ct * Kn, Cm * Kn
    return 2 * ((1 + Ctt * kappa) + (Cmm * Ch / Cs) * (1 + Ctt * kappa - kappa)) / (
        (1 + 2 * Cmm) * (2 + kappa + 2 * Ctt * kappa))


def mobility(ka, H, kappa, Kn, beta=1.0, coef=None, **kw):
    """f_x, f_z, f_O (in U_ref = C_s ka V_a) and the settling mobility m(H) (U_z under unit weight divided by
    the unbounded value), plus the imaginary/real parts that symmetry requires to vanish (check)."""
    c = dict(COEF); c.update(coef or {})
    Uref = c["Cs"] * ka
    Uz = solve_mode(0, ka, H, kappa, Kn, beta=beta, **c, **kw)[0]
    Ux, Om = solve_mode(1, ka, H, kappa, Kn, beta=beta, **c, **kw)
    out = dict(fx=Ux.imag / Uref, fz=Uz.real / Uref, fO=Om.imag / Uref,
               sym=max(abs(Ux.real), abs(Uz.imag), abs(Om.real)) / Uref)
    return out


def settling_mobility(H, Kn, coef=None, **kw):
    """m(H): normal velocity under a unit downward force, divided by the unbounded slip-sphere value."""
    c = dict(COEF); c.update(coef or {})
    Cmm = c["Cm"] * Kn
    Uz = solve_mode(0, 0.1, H, 1.0, Kn, thermal_on=False, creep_on=False, force_z=1.0, beta=0.0, **c, **kw)[0]
    U_inf = (1 + 3 * Cmm) / (6 * np.pi * (1 + 2 * Cmm))       # velocity under unit force, slip sphere
    return (Uz.real) / U_inf
