"""Validation and convergence data for Tables 2-5 (both methods), cached in data/validation/<key>.json.
Run: python3 validation.py [workers]"""
import sys, json, time, pathlib, hashlib
import numpy as np
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "data" / "validation"
INF = float('inf')


def key(job):
    return hashlib.sha1(json.dumps(job, sort_keys=True, default=str).encode()).hexdigest()[:16]


def jobs():
    import benchmarks as b
    J = []
    # Table 2: rigid sphere, rigid wall, both methods, tangential block + normal
    for h in (1.0453, 1.1276, 1.5431, 2.3524, 3.7622):
        for meth, N in (("I", 36), ("II", 40)):
            if meth == "I" and h < 1.1:
                continue
            J.append(dict(table=2, method=meth, h=h, kappa=INF, beta=INF, wall='noslip', N=N, alpha=10.0,
                          eta=1.0, sigma=0.0))
    # Table 3: Faltas et al. 2021, Tables 2 and 1 (slip solid, normal mode only)
    for (eta, a), row in b.FALTAS2021_TABLE2.items():
        for d in row:
            for meth, N in (("I", 32), ("II", 40)):
                J.append(dict(table=3, src="T2", method=meth, h=1 / d, kappa=INF, beta=5.0, N=N, mode=0,
                              wall=('noslip' if a is None else None), alpha=(10.0 if a is None else a), eta=eta,
                              sigma=0.1))
    # dense delta sweep (method II) for the lines of Fig. 2, families drawn there
    for eta, a in ((0.5, 1.0), (0.5, 10.0), (0.5, 100.0), (0.5, None), (0.9, 10.0)):
        for d in np.round(np.linspace(0.1, 0.9, 33), 4):
            J.append(dict(table="fig2", method="II", h=float(1 / d), kappa=INF, beta=5.0, N=40, mode=0,
                          wall=('noslip' if a is None else None), alpha=(10.0 if a is None else a), eta=eta,
                          sigma=0.1, delta=float(d)))
    for a, row in b.FALTAS2021_TABLE1.items():
        for d in row:
            if d > 0.9:
                continue
            for meth, N in (("I", 32), ("II", 40)):
                J.append(dict(table=3, src="T1", method=meth, h=1 / d, kappa=INF, beta=5.0, N=N, mode=0,
                              wall=None, alpha=a, eta=0.4, sigma=0.3))
    # Table 4: drops and bubbles near a rigid wall
    for k in (0.0, 1.0, 10.0):
        for h in (1.5, 2.0, 3.0, 5.0):
            for meth, N in (("I", 28), ("II", 32)):
                J.append(dict(table=4, method=meth, h=h, kappa=k, beta=INF, wall='noslip', N=N, alpha=10.0,
                              eta=1.0, sigma=0.0))
    # Table 5: agreement and convergence at the default bed
    for k, b_ in ((0.0, 10.0), (1.0, 10.0), (INF, 10.0)):
        for eps in (0.03, 0.1, 1.0, 3.0):
            for meth, Ns in (("I", (24, 32)), ("II", (32, 40, 48))):
                if meth == "I" and eps < 0.1:
                    continue
                for N in Ns:
                    J.append(dict(table=5, method=meth, h=1 + eps, kappa=k, beta=b_, wall=None, N=N, alpha=10.0,
                                  eta=1.0, sigma=0.3))
    # Fig. 3: truncation ladder, method II, default solid particle over the default bed
    for k in (0.0, INF):
        for eps in (0.03, 0.1, 1.0):
            for N in (16, 24, 32, 40, 48, 56):
                J.append(dict(table="conv", method="II", h=1 + eps, kappa=k, beta=10.0, wall=None, N=N,
                              alpha=10.0, eta=1.0, sigma=0.3))
    # error floor at eps = 0.03 (bubble, normal mode): collocation set and wavenumber quadrature
    for M, panel, nodes in ((80, 0.5, 16), (120, 0.5, 16), (80, 0.25, 24)):
        J.append(dict(table="floor", method="II", h=1.03, kappa=0.0, beta=10.0, wall=None, N=40, mode=0, M=M,
                      panel=panel, nodes=nodes, alpha=10.0, eta=1.0, sigma=0.3))
    # rotation reversal of a drop at a rigid wall: independent check with both solutions
    for meth, N in (("I", 36), ("II", 40)):
        for b in (10.0, INF):
            J.append(dict(table="roll", method=meth, h=1.1, kappa=1.0, beta=b, wall='noslip', N=N, alpha=10.0,
                          eta=1.0, sigma=0.3))
    return J


def run(job):
    f = OUT / f"{key(job)}.json"
    if f.exists():
        return json.loads(f.read_text())
    sys.path.insert(0, str(HERE))
    import method1, method2
    mod = method1 if job['method'] == "I" else method2
    kap = 1e-8 if job['kappa'] == 0 else job['kappa']
    t = time.time()
    kw = dict(alpha=job['alpha'], eta_t=1 / job['eta'] ** 2, sigma=job['sigma'], wall=job['wall'], N=job['N'])
    kw.update({k: job[k] for k in ('panel', 'nodes') if k in job})
    if job.get('mode') == 0:
        d = (method1.Drop(job['h'], kap, job['beta'], **kw) if job['method'] == "I" else
             method1.Drop(job['h'], kap, job['beta'], zs=method2.focus(job['h']), pts='mixed',
                          M=job.get('M', 2 * job['N']), **kw))
        c = d.solve(0, U=(0, 0, 1))
        o = dict(f_n=8 * np.pi * c[0] / (6 * np.pi), resid_n=d._last['resid'])
    else:
        o = mod.coefficients(job['h'], kap, job['beta'], **kw)
    rec = dict(job, seconds=round(time.time() - t, 1), **{k: float(v) for k, v in o.items()})
    f.write_text(json.dumps(rec, default=str))
    return rec


def results(**match):
    """all cached records whose fields equal the given values"""
    out = []
    for f in OUT.glob("*.json"):
        r = json.loads(f.read_text())
        if all(r.get(k) == v for k, v in match.items()):
            out.append(r)
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(HERE))
    J = [j for j in jobs() if not (OUT / f"{key(j)}.json").exists()]
    print(len(J), "to do", flush=True)
    w = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    with Pool(w, maxtasksperchild=4) as pool:
        for i, r in enumerate(pool.imap_unordered(run, J), 1):
            if i % 10 == 0 or i == len(J):
                print(f"{i}/{len(J)}", flush=True)
