"""Resistance coefficients over gap grids for every parameter set of the results (method II).
Each solve is cached in data/coeffs/<key>.json, so the sweep can be interrupted and resumed.
Run: python3 sweep.py [workers]"""
import os, sys, json, time, pathlib, hashlib
import numpy as np
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "data" / "coeffs"
DEFAULT = dict(kappa=1.0, beta=10.0, alpha=10.0, sigma=0.3, eta=1.0)
INF = float('inf')
EPS_MIN, EPS_MAX = 0.03, 10.0
# wavenumber panel width: 2.0 agrees with 0.5 to 4e-8 (f_n), 5e-7 (rolling) at eps = 0.05, N = 40
# (notes/validation_findings.md); the first 700 cached solves used 0.5
PANEL = 2.0


def gaps(n):
    return list(np.round(np.geomspace(EPS_MIN, EPS_MAX, n), 6))


def trunc(eps):
    """collocation truncation N chosen from the convergence study (notes/validation_findings.md)"""
    return 24 if eps >= 0.5 else 32 if eps >= 0.1 else 40 if eps >= 0.05 else 48


def pset(**kw):
    p = dict(DEFAULT); p.update(kw); return p


def parameter_sets():
    """name -> (parameters, number of gaps)"""
    S = {}
    for a in (1.0, 3.0, 10.0, 30.0, INF):
        S[f"alpha={a}"] = (pset(alpha=a), 22)                      # P1, P5a (drop)
        S[f"solid,alpha={a}"] = (pset(alpha=a, kappa=INF), 22)       # P5a (slip solid)
    for k in (0.0, 0.1, 10.0, INF):
        S[f"kappa={k}"] = (pset(kappa=k), 22)                       # P2
    for s in (-0.9, -0.5, 0.0, 0.5, 0.9):
        S[f"alpha=3,sigma={s}"] = (pset(alpha=3.0, sigma=s), 22)    # P3
    for b in (0.1, 1.0, INF):
        S[f"beta={b}"] = (pset(beta=b), 22)                         # P4a
    for e in (0.25, 0.5, 2.0, 4.0):
        S[f"eta={e}"] = (pset(eta=e), 22)                           # P4b
    for a in (0.3, 1.0, 3.0, 10.0, 30.0, 100.0):                     # P6, P8 map
        for k in (0.0, 0.1, 1.0, 10.0, 100.0, INF):
            S.setdefault(f"map,alpha={a},kappa={k}", (pset(alpha=a, kappa=k), 14))
    return S


MAP_ALPHA = (1.0, 3.0, 10.0, 30.0, 100.0)
MAP_SIGMA = (-0.9, -0.5, 0.0, 0.5, 0.9)
MAP_KAPPA = (0.0, 1.0, INF)
MAP_EPS = 0.05


def rolling_map_jobs():
    """rolling ratio near contact on the (alpha, sigma) plane for the bubble, the drop and the slip solid"""
    return [(pset(alpha=a, sigma=s, kappa=k), MAP_EPS) for k in MAP_KAPPA for a in MAP_ALPHA for s in MAP_SIGMA]


def key(p, eps):
    s = json.dumps(dict(p, eps=float(eps)), sort_keys=True)
    return hashlib.sha1(s.encode()).hexdigest()[:16]


def solve_one(args):
    p, eps = args
    f = OUT / f"{key(p, eps)}.json"
    if f.exists():
        return json.loads(f.read_text())
    sys.path.insert(0, str(HERE))
    import method2
    t = time.time()
    a = p['alpha']
    wall = 'noslip' if np.isinf(a) else None
    kap = 1e-8 if p['kappa'] == 0 else p['kappa']
    o = method2.coefficients(1.0 + eps, kap, p['beta'], alpha=(a if np.isfinite(a) else 10.0),
                             eta_t=1.0 / p['eta'] ** 2, sigma=p['sigma'], wall=wall, N=trunc(eps), panel=PANEL)
    rec = dict(p, eps=float(eps), N=trunc(eps), panel=PANEL, seconds=round(time.time() - t, 1),
               **{k: float(v) for k, v in o.items()})
    f.write_text(json.dumps(rec, default=str))
    return rec


def jobs():
    J = []
    for name, (p, n) in parameter_sets().items():
        for e in gaps(n):
            J.append((p, e))
    J += rolling_map_jobs()
    seen, out = set(), []
    for p, e in J:
        k = key(p, e)
        if k not in seen:
            seen.add(k); out.append((p, e))
    out.sort(key=lambda j: -j[1])          # wide gaps (cheap) first
    return out


def load_one(p, eps):
    f = OUT / f"{key(p, eps)}.json"
    return json.loads(f.read_text()) if f.exists() else None


def load(p, n):
    """coefficient records of set p on its gap grid (cached results only)"""
    recs = []
    for e in gaps(n):
        f = OUT / f"{key(p, e)}.json"
        if f.exists():
            recs.append(json.loads(f.read_text()))
    return recs


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    J = jobs()
    todo = [j for j in J if not (OUT / f"{key(*j)}.json").exists()]
    print(f"{len(J)} solves, {len(todo)} to do", flush=True)
    w = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    with Pool(w, maxtasksperchild=4) as pool:
        for i, r in enumerate(pool.imap_unordered(solve_one, todo), 1):
            if i % 10 == 0 or i == len(todo):
                print(f"{i}/{len(todo)} eps={r['eps']} {r['seconds']}s", flush=True)
