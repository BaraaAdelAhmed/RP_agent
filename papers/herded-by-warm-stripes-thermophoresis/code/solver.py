"""Mobility functions of an aerosol sphere above a micro-heater array (Sections 2-4, Appendix B).

Scales: lengths a, temperature disturbance A, velocities V_a = nu A / (T0 a), viscosity mu.  The sphere centre is
at height H above the wall z = 0 and at lateral phase phi = k x_c.  Physical results are Im[exp(i phi) X] of
complex amplitudes X.  The mirror symmetry of the heater gives
    U_x = U_ref f_x cos(phi),  U_z = U_ref [f_z sin(phi) - G m],  Omega_y = (U_ref / a) f_O cos(phi),
with U_ref = C_s nu A k / T0 = C_s ka V_a.

Method.  The flow is split into the creep cell u_bg (exact, satisfies the wall condition) and a disturbance u_d
with no slip on the wall.  The disturbance satisfies, on the sphere,
    u_d = U + Omega x r + w + lambda (tau_d . n)_t,   w = u_s + lambda (tau_bg . n)_t - u_bg,
where u_s is the thermal slip and lambda = C_m Kn.  The Lorentz reciprocal theorem with an auxiliary problem
(rigid motion U^, Omega^ of the same Navier-slip sphere near the no-slip wall, traction t^) gives
    U . F^ + Omega . L^ + integral_S w . t^ dS = U^ . F + Omega^ . L,
where F, L are the hydrodynamic force and torque on the particle (zero, or the weight).  The Navier-slip terms
cancel because both problems carry the same slip length.  The auxiliary problems depend only on H and lambda and
are solved once by rings of Blake point forces (flow.py).

Parameters: ka, H, kappa = k_p/k_f, Kn = l/a; C_t, C_m, C_s, C_h (particle); beta = C_sw/C_s (wall creep).
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np

import thermal
from flow import RingMFS, ring_pressure_matrix, sphere_frame

COEF = dict(Ct=2.18, Cm=1.14, Cs=1.17, Ch=3.0)      # Talbot et al. (1980); C_h as in Chang and Keh (2012)


def ring_rule(H):
    """(Nr, K, rho) giving drag errors below 1e-6 (checked against Brenner 1961 down to H = 1.02, Sec. 4.3)."""
    gap = H - 1.0
    if gap > 1.0:
        return 28, 64, 0.8
    if gap > 0.3:
        return 36, 64, 0.8
    if gap > 0.1:
        return 48, 64, 0.8
    if gap > 0.04:
        return 80, 96, 0.8
    return 96, 128, 0.85


def discretisation(H, Nr=None, rho=None):
    """Source rings (polar angles, radius) and collocation angles for the auxiliary problems."""
    Nr0, _, rho0 = ring_rule(H)
    Nr = Nr or Nr0
    rho = rho or rho0
    u = (np.arange(Nr) + 0.5) / Nr
    v = (np.arange(3 * Nr) + 0.5) / (3 * Nr)
    return np.pi * u, rho, np.pi * v


def thermal_N(H, ka):
    """Truncation of the thermal multipoles: the image terms decay as (2H - 1)^-l; N is chosen for 1e-10."""
    return int(np.clip(np.ceil(23.0 / np.log(2 * H - 1)) + 10 * ka, 30, 600))


def quadrature_N(H):
    return int(np.clip(60 + 40 / (H - 1.0) ** 0.5, 100, 600))


AUX_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "aux")


def auxiliary(H, lam, Nr=None, rho=None, K=None, cache=True):
    """Auxiliary problems, cached in memory and on disk (results/aux) when the default discretisation is used."""
    default = Nr is None and rho is None and K is None
    key = (round(float(H), 10), round(float(lam), 10))
    if default and key in _MEM:
        return _MEM[key]
    path = os.path.join(AUX_DIR, f"H{key[0]:.10f}_lam{key[1]:.10f}.npz")
    out = _load_aux(path) if default and cache and os.path.exists(path) else None
    if out is not None and len(out["theta"]) != quadrature_N(H):
        out = None                                   # stale file from another discretisation: recompute it
    if out is None:
        out = _auxiliary(float(H), float(lam), Nr, rho, K or ring_rule(H)[1])
        if default and cache:
            os.makedirs(AUX_DIR, exist_ok=True)
            _save_aux(path, out)
    if default:
        _MEM[key] = out
    return out


_MEM: dict = {}


def _save_aux(path, out):
    flat = dict(mu=out["mu"], w=out["w"], theta=out["theta"])
    for p in ("z", "x", "o"):
        a = out[p]
        flat[f"{p}_F"] = a["F"]; flat[f"{p}_L"] = a["L"]; flat[f"{p}_m"] = a["m"]; flat[f"{p}_res"] = a["residual"]
        for c in ("r", "t", "p"):
            flat[f"{p}_t{c}"] = a["t"][c]
    tmp = path + ".tmp.npz"
    np.savez(tmp, **flat)
    os.replace(tmp, path)


def _load_aux(path):
    d = np.load(path)
    out = dict(mu=d["mu"], w=d["w"], theta=d["theta"])
    for p in ("z", "x", "o"):
        out[p] = dict(F=d[f"{p}_F"], L=d[f"{p}_L"], m=int(d[f"{p}_m"]), residual=float(d[f"{p}_res"]),
                      t={c: d[f"{p}_t{c}"] for c in ("r", "t", "p")})
    return out


def _auxiliary(H, lam, Nr, rho, K):
    """Auxiliary resistance problems for a Navier-slip sphere (slip length lam) near the no-slip wall.
    Returns the Gauss nodes (mu), weights, and per problem the spherical components of the traction at the nodes
    (mode amplitudes), with the force and torque on the sphere.  Problems: 'z' (U^_z = 1, m = 0),
    'x' (U^_x = 1, m = 1), 'o' (Omega^_y = 1, m = 1)."""
    theta_s, rho_, theta_c = discretisation(H, Nr, rho)
    Nq = quadrature_N(H)
    xq, wq = np.polynomial.legendre.leggauss(Nq)
    thq = np.arccos(xq)
    out = dict(mu=xq, w=wq, theta=thq)
    for name, m, motion in (("z", 0, (0.0, 0.0, 1.0, 0.0)), ("x", 1, (1.0, 0.0, 0.0, 0.0)),
                            ("o", 1, (0.0, 0.0, 0.0, 1.0))):
        mfs = RingMFS(m, H, theta_s, rho_, K)
        phi0 = np.pi / 4 if m == 1 else 0.0
        cm, sm = np.cos(m * phi0), np.sin(m * phi0)
        def frame(th):
            return sphere_frame(th, np.full_like(th, phi0))
        er, et, ep = frame(theta_c)
        X = er + np.array([0, 0, H])
        A = mfs.velocity_matrix(X)
        G = mfs.gradient_matrix(X)
        S = G + np.swapaxes(G, 1, 2)
        trac = np.einsum("pijq,pj->piq", S, er)
        Ux, Uy, Uz, Om = motion
        rig = np.array([Ux, Uy, Uz])[None, :] + Om * np.cross(np.array([0.0, 1.0, 0.0]), er)
        keep = np.ones(A.shape[2], bool)
        if m == 0:
            keep[1::3] = False
        rows, rhs = [], []
        comps = [(er, cm, False), (et, cm, True)] + ([(ep, sm, True)] if m == 1 else [])
        for e, fac, tang in comps:
            M = np.einsum("piq,pi->pq", A, e)
            if tang:
                M = M - lam * np.einsum("piq,pi->pq", trac, e)
            rows.append(M[:, keep] / fac)
            rhs.append(np.einsum("pi,pi->p", rig, e) / fac)
        Mat = np.vstack(rows); R = np.concatenate(rhs)
        sc = np.linalg.norm(Mat, axis=0)
        q, *_ = np.linalg.lstsq(Mat / sc, R, rcond=None)
        q = q / sc
        qa = np.zeros(A.shape[2]); qa[keep] = q
        F, L = mfs.force_torque(H)
        # traction (with pressure) at the Gauss nodes, phi = phi0, divided by the azimuthal factor
        erq, etq, epq = frame(thq)
        Xq = erq + np.array([0, 0, H])
        Gq = mfs.gradient_matrix(Xq)
        Sq = np.einsum("pijq,q->pij", Gq + np.swapaxes(Gq, 1, 2), qa)
        pq = ring_pressure_matrix(mfs, Xq) @ qa
        t = np.einsum("pij,pj->pi", Sq, erq) - pq[:, None] * erq
        amp = dict(r=np.einsum("pi,pi->p", t, erq) / cm, t=np.einsum("pi,pi->p", t, etq) / cm)
        amp["p"] = np.einsum("pi,pi->p", t, epq) / sm if m == 1 else np.zeros(Nq)
        res = np.abs(Mat @ q - R).max()
        out[name] = dict(F=F @ qa, L=L @ qa, t=amp, residual=res, m=m)
    return out


def creep_cell(X, ka, H, beta, Cs):
    """Complex amplitude of the wall-creep cell (in V_a) at points X relative to the centre; wall creep speed
    C_sw ka = beta Cs ka.  Physical velocity: Im[exp(i phi) u]."""
    x, z = X[..., 0], X[..., 2] + H
    e = beta * Cs * ka * np.exp(1j * ka * x - ka * z)
    return np.stack([1j * (1 - ka * z) * e, np.zeros_like(e), ka * z * e], -1)


def creep_cell_grad(X, ka, H, beta, Cs):
    """g[..., i, j] = d u_i / d x_j of the creep cell (analytic)."""
    x, z = X[..., 0], X[..., 2] + H
    e = beta * Cs * ka * np.exp(1j * ka * x - ka * z)
    g = np.zeros(X.shape + (3,), dtype=complex)
    ux = 1j * (1 - ka * z) * e; uz = ka * z * e
    g[..., 0, 0] = 1j * ka * ux
    g[..., 0, 2] = -1j * ka * e - ka * ux
    g[..., 2, 0] = 1j * ka * uz
    g[..., 2, 2] = ka * e - ka * uz
    return g


def surface_data(ka, H, kappa, Kn, Ct, Cm, Cs, Ch, beta, theta, creep_on=True, thermal_on=True, Kf=64):
    """Mode amplitudes (m = 0 and m = 1) of the effective surface velocity w at the polar angles theta.
    Returns {m: (w_r, w_t, w_p)}, with w_r, w_t multiplying cos(m varphi) and w_p multiplying sin(m varphi)."""
    lam = Cm * Kn
    vp = 2 * np.pi * np.arange(Kf) / Kf
    TT, VV = np.meshgrid(theta, vp, indexing="ij")
    er, et, ep = sphere_frame(TT, VV)
    if creep_on and beta != 0.0:
        ub = creep_cell(er, ka, H, beta, Cs)
        gb = creep_cell_grad(er, ka, H, beta, Cs)
        tb = np.einsum("tvij,tvj->tvi", gb + np.swapaxes(gb, -1, -2), er)
        wfull = -ub + lam * (tb - np.einsum("tvi,tvi->tv", tb, er)[..., None] * er)
    else:
        wfull = np.zeros(TT.shape + (3,), dtype=complex)
    out = {}
    for m in (0, 1):
        norm = (1.0 / Kf) if m == 0 else (2.0 / Kf)
        wr = norm * np.sum(np.einsum("tvi,tvi->tv", wfull, er) * np.cos(m * VV), axis=1)
        wt = norm * np.sum(np.einsum("tvi,tvi->tv", wfull, et) * np.cos(m * VV), axis=1)
        wp = norm * np.sum(np.einsum("tvi,tvi->tv", wfull, ep) * np.sin(m * VV), axis=1) if m else 0 * wr
        if thermal_on:
            alpha, b = thermal.solve_mode(m, ka, H, kappa, Ct * Kn, N=thermal_N(H, ka))
            Gt, Gp, Ht, Hp = thermal.surface_fields(m, alpha, b, theta)
            wt = wt + Cs * Gt - lam * Ch * Ht
            if m:
                wp = wp + Cs * Gp - lam * Ch * Hp
        out[m] = (wr, wt, wp)
    return out


def motion(ka, H, kappa, Kn, Ct, Cm, Cs, Ch, beta, weight=0.0, creep_on=True, thermal_on=True, aux_kw=None):
    """Complex amplitudes (U_x, U_z, Omega_y) in V_a (and V_a / a); `weight` is the hydrodynamic force needed
    to balance gravity (in mu V_a a), a real number added to U_z."""
    lam = Cm * Kn
    aux = auxiliary(float(H), float(lam), **(aux_kw or {}))
    th, w = aux["theta"], aux["w"]
    data = surface_data(ka, H, kappa, Kn, Ct, Cm, Cs, Ch, beta, th, creep_on, thermal_on)
    def integral(prob):
        a = aux[prob]; m = a["m"]
        wr, wt, wp = data[m]
        phi_int = 2 * np.pi if m == 0 else np.pi
        return phi_int * np.sum(w * (wr * a["t"]["r"] + wt * a["t"]["t"] + wp * a["t"]["p"]))
    az, ax, ao = aux["z"], aux["x"], aux["o"]
    Uz = (weight - integral("z")) / az["F"][2]
    Mat = np.array([[ax["F"][0], ax["L"][1]], [ao["F"][0], ao["L"][1]]])
    Ux, Om = np.linalg.solve(Mat, -np.array([integral("x"), integral("o")]))
    return Ux, Uz, Om


def brock_factor(kappa, Kn, Ct=COEF["Ct"], Cm=COEF["Cm"], Cs=COEF["Cs"], Ch=COEF["Ch"]):
    """Isolated-sphere thermophoretic speed / (C_s nu |grad T| / T0) for this slip condition (frictional factor
    1 + 2 C_m Kn, thermal-stress slip of Chang and Keh 2012); Appendix A."""
    Ctt, Cmm = Ct * Kn, Cm * Kn
    return 2 * ((1 + Ctt * kappa) + (Cmm * Ch / Cs) * (1 + Ctt * kappa - kappa)) / (
        (1 + 2 * Cmm) * (2 + kappa + 2 * Ctt * kappa))


def mobility(ka, H, kappa, Kn, beta=1.0, coef=None, **kw):
    """f_x, f_z, f_O in U_ref = C_s ka V_a, and the symmetry check (parts that must vanish)."""
    c = dict(COEF); c.update(coef or {})
    Uref = c["Cs"] * ka
    Ux, Uz, Om = motion(ka, H, kappa, Kn, beta=beta, **c, **kw)
    return dict(fx=Ux.imag / Uref, fz=Uz.real / Uref, fO=Om.imag / Uref,
                sym=max(abs(Ux.real), abs(Uz.imag), abs(Om.real)) / Uref)


def settling_mobility(H, Kn, coef=None, **kw):
    """m(H) >= 0: settling speed under a fixed weight divided by the unbounded slip-sphere value."""
    c = dict(COEF); c.update(coef or {})
    lam = c["Cm"] * Kn
    aux = auxiliary(float(H), float(lam), **kw)
    Uz = 1.0 / aux["z"]["F"][2]                                  # hydrodynamic force +1 balances unit weight
    U_inf = (1 + 3 * lam) / (6 * np.pi * (1 + 2 * lam))
    return -Uz / U_inf
