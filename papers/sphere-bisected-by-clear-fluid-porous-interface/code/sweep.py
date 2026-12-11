"""Parameter sweeps of the five resistance coefficients (results/sweep_*.npz).

Each job is one (alpha, lam, beta_s) with a list of slip coefficients beta: the ring fields do not depend on beta, so
all beta values cost one solve. Results are cached in data/cache/ under a hash of the solver source and the job, so
a rebuild recomputes only what the solver change affects. Runs on all cores.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import hashlib, json, pathlib, sys, time
import numpy as np
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from mfs import resistance

CACHE = ROOT / "data" / "cache"
RES = ROOT / "results"
SRC_HASH = hashlib.sha1((HERE / "mfs.py").read_bytes()).hexdigest()[:12]

# Production discretisation (convergence study: code/convergence.py).
PROD = dict(Ms=None, Mf=60, Ncorner=2, dcorner=0.25, grade=2.0, kpanel=2.0, kdecay=30.0)


def nrings(alpha):
    """Rings per hemisphere: more rings where the porous rings must sit close to the surface (alpha > 3)."""
    return 12 if alpha <= 3.0 else 16


def prod_kw(alpha, Nr=None):
    Nr = Nr or nrings(alpha)
    kw = dict(PROD, Nr=Nr)
    kw['Ms'] = 3 * Nr
    return kw


BETAS = [np.inf, 10.0, 1.0, 0.1]
ALPHAS = np.geomspace(0.01, 10.0, 201)


def _key(job):
    al, lam, bs, betas, extra = job
    s = json.dumps([SRC_HASH, al, lam, bs, [str(b) for b in betas], sorted(extra.items()),
                    sorted(prod_kw(al).items())], default=str)
    return hashlib.sha1(s.encode()).hexdigest()[:20]


def _run(job):
    al, lam, bs, betas, extra = job
    f = CACHE / (_key(job) + ".npz")
    if f.exists():
        return dict(np.load(f, allow_pickle=True))
    kw = prod_kw(al)
    kw.update(extra)
    t = time.time()
    o, parts, res = resistance(split=True, betas=betas, lamP=lam, alphaP=al, beta_s=bs, **kw)
    d = {k: v for k, v in o.items()}
    for n, pr in parts.items():
        for sd, v in pr.items():
            d[f"{n}_{sd}"] = v
    for n, v in res.items():
        d[f"res_{n}"] = v
    d['time'] = np.array(time.time() - t)
    CACHE.mkdir(parents=True, exist_ok=True)
    np.savez(f, **d)
    return d


def run_jobs(jobs, procs=None):
    procs = procs or os.cpu_count()
    with Pool(procs) as P:
        return P.map(_run, jobs, chunksize=1)


def stack(outs, names):
    """outs: list over jobs of dicts with arrays over betas -> dict name -> array (Njobs, Nbetas)."""
    return {n: np.array([o[n] for o in outs]) for n in names}


NAMES = ['Knt', 'Knr', 'Kpt', 'Kc', 'Kpr', 'Kc2', 'Knt_C', 'Knt_P', 'Kpt_C', 'Kpt_P', 'Knr_C', 'Knr_P',
         'Kpr_C', 'Kpr_P', 'Kc_C', 'Kc_P', 'res_ax', 'res_sw', 'res_as_t', 'res_as_r']


def main():
    RES.mkdir(exist_ok=True)
    t0 = time.time()
    # A: alpha x lambda (beta_s = 0); B: alpha x beta_s (lambda = 1)
    lams = [0.5, 1.0, 2.0, 5.0]
    bss = [-1.0, -0.5, 0.0, 0.5, 1.0]
    jobsA = [(float(a), lam, 0.0, BETAS, {}) for lam in lams for a in ALPHAS]
    # uniform resolution over alpha for this family: the stress jump with beta_s < 0 converges more slowly, and a
    # switch of Nr at alpha = 3 would leave a visible step of up to ~0.5 %
    jobsB = [(float(a), 1.0, bs, BETAS, {'Nr': 16, 'Ms': 48}) for bs in bss for a in ALPHAS]
    # C: beta sweep at fixed alpha (lambda = 1, beta_s = 0)
    betaC = list(np.geomspace(0.01, 1000.0, 201)) + [np.inf]
    alC = [0.1, 1.0, 3.0, 10.0]
    jobsC = [(a, 1.0, 0.0, betaC, {}) for a in alC]
    outs = run_jobs(jobsA + jobsB + jobsC)
    nA, nB = len(jobsA), len(jobsB)
    A = stack(outs[:nA], NAMES)
    B = stack(outs[nA:nA + nB], NAMES)
    C = stack(outs[nA + nB:], NAMES)
    shp = lambda d, n1: {k: v.reshape(n1, len(ALPHAS), -1) for k, v in d.items()}
    np.savez(RES / "sweep_alpha_lambda.npz", alpha=ALPHAS, lam=lams, beta=np.array(BETAS), **shp(A, len(lams)))
    np.savez(RES / "sweep_alpha_betas.npz", alpha=ALPHAS, beta_s=bss, beta=np.array(BETAS), **shp(B, len(bss)))
    np.savez(RES / "sweep_beta.npz", alpha=alC, beta=np.array(betaC), **C)
    print(f"sweep: {len(outs)} jobs, {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
