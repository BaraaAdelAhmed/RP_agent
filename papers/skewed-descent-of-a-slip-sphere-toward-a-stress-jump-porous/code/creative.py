"""Creative analyses (standards 5b): the exact small-slip identity and the dissipation budget.

(1) Lorentz reciprocity gives, for the drop moving with prescribed U (torque-free interior),
        d f / d(1/beta*) |_{beta* -> inf} = -(1/(6 pi U^2)) int_S |P.T.n|^2 dS,
    so f(beta*) ~ f(inf) - I/(6 pi beta*) from the no-slip-interface solution alone.
(2) Power balance for unit drop velocity: 6 pi f = D_ext + D_int + D_slip + D_bed, with
        D_ext  = -int_S u.T.n dS - int_{z=0} u.T.e_z dA      (outer liquid; S normal n points into the liquid)
        D_int  =  int_S u_i.T_i.n dS                         (drop interior)
        D_slip = (1/beta*) int_S |P.T.n|^2 dS                (interfacial slip)
        D_bed  =  int_{z=0} u.T.e_z dA                       (absorbed by the bed: Brinkman + Darcy + stress jump)
    D_ext is obtained from its boundary integrals, so the four terms add to 6 pi f by construction; the checks are
    the positivity of every term and the convergence of D_bed with the plane radius (rmax = 20 vs 40).
Writes data/creative.json."""
import json, pathlib, sys, time
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from method1 import Drop
import method2

OUT = HERE.parent / "data" / "creative.json"
DEF = dict(alpha=10.0, eta_t=1.0, sigma=0.3)


def surface(d, m, c, nth=80):
    """traction, velocities on the drop surface (quadrature in the bipolar angle) and the weights."""
    mu_g, w_g = np.polynomial.legendre.leggauss(nth)
    e = 0.5 * np.pi * (mu_g + 1)
    th, dmu = d._theta_map(e)
    w = w_g * 0.5 * np.pi * dmu
    nph = 1 if m == 0 else 2
    phs = [0.0] if m == 0 else [0.0, np.pi / 2]
    tot = {}
    for ph in phs:
        n = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
        Ue, Ge, Pe = d._fields(n, m, 'ext')
        ne = Ue.shape[-1]
        u = Ue @ c[:ne]
        t = d._traction(Ge, Pe, n, 1.0) @ c[:ne]
        Ui, Gi, Pi = d._fields(n, m, 'int')
        ui = Ui @ c[ne:]
        ti = d._traction(Gi, Pi, n, d.kappa) @ c[ne:]
        tn = np.einsum('pi,ip->p', t, n)
        tt = t - tn[:, None] * n.T
        for k, val in (("uTn", np.einsum('pi,pi->p', u, t)), ("uiTin", np.einsum('pi,pi->p', ui, ti)),
                       ("tt2", np.einsum('pi,pi->p', tt, tt))):
            # m = 0: integrand independent of phi -> 2 pi; m = 1: A cos^2 + B sin^2 -> pi (I(0) + I(pi/2))
            fac = 2 * np.pi if m == 0 else np.pi
            tot[k] = tot.get(k, 0.0) + fac * np.sum(w * val)
    return tot


def plane(d, m, c, rmax=40.0, n=48):
    """int_{z=0} u.T.e_z dA, composite Gauss-Legendre in rho on [0,1,4,12,rmax] (n points per panel).
    The Drop must use wavenumber nodes valid down to z = 0 (budget() rebuilds them)."""
    x, wx = np.polynomial.legendre.leggauss(n)
    ed = [0.0, 1.0, 4.0, 12.0, rmax]
    rho = np.concatenate([0.5 * (b - a) * x + 0.5 * (a + b) for a, b in zip(ed[:-1], ed[1:])])
    jac = np.concatenate([0.5 * (b - a) * wx for a, b in zip(ed[:-1], ed[1:])])
    ws = 1.0
    tot = 0.0
    phs = [0.0] if m == 0 else [0.0, np.pi / 2]
    for ph in phs:
        X = np.stack([rho * np.cos(ph), rho * np.sin(ph), -d.h + 0 * rho])
        Ue, Ge, Pe = d._fields(X, m, 'ext')
        ne = Ue.shape[-1]
        ez = np.tile(np.array([0, 0, 1.0])[:, None], (1, rho.size))
        u = Ue @ c[:ne]
        t = d._traction(Ge, Pe, ez, 1.0) @ c[:ne]
        val = np.einsum('pi,pi->p', u, t)
        fac = 2 * np.pi if m == 0 else np.pi
        tot += fac * np.sum(ws * jac * rho * val)
    return tot


def budget(h, kappa, beta, N=32, wall=None, rmax=40.0, **bed):
    d = Drop(h, kappa, beta, N=N, zs=method2.focus(h), pts='mixed', M=2 * N, wall=wall, **bed)
    from method1 import tau_nodes
    d.tq, d.wq = tau_nodes(N, d.zs, 0.0, panel=0.25, nodes=16)   # valid at the plane z = 0 as well
    d.resp = d.plane.response(d.tq)
    out = {}
    for m, U in ((0, (0, 0, 1)), (1, (1, 0, 0))):
        c = d.solve(m, U=U)
        f = 8 * np.pi * c[0] / (6 * np.pi)
        S = surface(d, m, c)
        Dp = 0.0 if wall == 'noslip' else plane(d, m, c, rmax=rmax)
        ib = 0.0 if np.isinf(beta) else 1.0 / beta
        rec = dict(f=f, D_tot=6 * np.pi * f, D_ext=-S["uTn"] - Dp, D_int=S["uiTin"], D_slip=ib * S["tt2"],
                   D_bed=Dp, I_tt=S["tt2"])
        out["normal" if m == 0 else "tangential"] = rec
    return out


CACHE = HERE.parent / "data" / "creative"
EPS = [0.03, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0]
CASES = {"default": dict(beta=10.0, **DEF), "alpha=1": dict(beta=10.0, **dict(DEF, alpha=1.0)),
         "wall": dict(beta=10.0, **dict(DEF, wall='noslip')), "slip": dict(beta=float('inf'), **DEF)}


def one(case, e):
    """one cached entry: data/creative/<case>_<eps>.json"""
    f = CACHE / f"{case}_{e:g}.json"
    if f.exists():
        return json.loads(f.read_text())
    kw = dict(CASES[case]); beta = kw.pop("beta")
    N = 24 if e >= 0.5 else 32 if e >= 0.1 else 40 if e >= 0.05 else 48
    t = time.time()
    r = budget(1 + e, 1.0, beta, N=N, **kw)
    f.write_text(json.dumps(r))
    print(case, e, {k: round(v["D_bed"] / v["D_tot"], 5) for k, v in r.items()}, f"{time.time() - t:.0f}s", flush=True)
    return r


def main(cases=None):
    """python3 creative.py [case ...]: compute the missing entries of the given cases (all by default), then
    assemble data/creative.json when every entry exists."""
    CACHE.mkdir(parents=True, exist_ok=True)
    for case in (cases or list(CASES)):
        for e in EPS:
            one(case, e)
    if all((CACHE / f"{c}_{e:g}.json").exists() for c in CASES for e in EPS):
        res = {"budget": {c: {str(e): one(c, e) for e in EPS} for c in ("default", "alpha=1", "wall")},
               "slip": {str(e): one("slip", e) for e in EPS}}
        OUT.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:] or None)
