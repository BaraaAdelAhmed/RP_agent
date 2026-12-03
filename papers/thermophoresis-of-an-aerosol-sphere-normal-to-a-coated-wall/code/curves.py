"""Data of the parametric figures (Figs. 2-17) -> figures/data/figNN__{a,b}.csv."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):  # before numpy: one BLAS thread per process
    os.environ.setdefault(_v, "1")

import numpy as np
from common import UNCOATED, COATED, SEPS, ab_grid, pmap, write_csv

AB = ab_grid()
specs = []   # (stem, panel, xname, xscale, x, {label: (param-dict, xkey)})


def vs_ab(stem, panel, curves):
    specs.append((stem, panel, "a/b", "linear", AB, {k: (p, "ab") for k, p in curves.items()}))


def vs_par(stem, panel, xname, xscale, x, key, base, seps=SEPS):
    specs.append((stem, panel, xname, xscale, x, {f"a/b={s:g}": (dict(base, _ab=s), key) for s in seps}))


lg = lambda a, b, n=200: np.logspace(a, b, n)
for pan, base in (("a", UNCOATED), ("b", COATED)):
    vs_ab("fig02", pan, {f"k*={k:g}": dict(base, ks=k) for k in (0.1, 1, 10, 100)})
    vs_par("fig03", pan, "k*", "log", lg(-2, 3, 220), "ks", base)
    vs_ab("fig04", pan, {f"Ct*={c:g}": dict(base, Ct=c, Cm=c / 2) for c in (0, 0.02, 0.1, 0.2)})
    vs_par("fig05", pan, "Ct*", "linear", np.linspace(0, 0.5, 201), "Ct", base)
    vs_ab("fig11", pan, {f"sigma={s:g}": dict(base, sigma=s) for s in (0, 0.5, 1, 1.5, 2)})
    vs_ab("fig13", pan, {f"Cmw*={c:g}": dict(base, Cmw=c, Ctw=0.2) for c in (0, 0.05, 0.1, 0.2)})
    vs_par("fig14", pan, "Cmw*", "linear", np.concatenate([np.linspace(0, 0.02, 41), np.linspace(0.02, 0.25, 180)[1:]]), "Cmw", base)
    vs_par("fig16", pan, "Ctw*", "linear", np.linspace(0, 0.5, 201), "Ctw", dict(base, Cmw=0.1))
for pan, ks in (("a", 0.1), ("b", 10.0)):
    vs_ab("fig06", pan, {f"d/a={d:g}": dict(COATED, ks=ks, d=d) for d in (0, 0.01, 0.1, 0.3, 1)})
    vs_par("fig07", pan, "d/a", "log", lg(-3, 1, 200), "d", dict(COATED, ks=ks))
    vs_par("fig09", pan, "kc*", "log", lg(-2, 2, 200), "kc", dict(COATED, ks=ks))
for pan, sg in (("a", 0.0), ("b", 1.0)):
    c = {"uncoated": dict(UNCOATED, sigma=sg)}
    c.update({f"kc*={k:g}": dict(COATED, d=10.0, kc=k, sigma=sg) for k in (10, 1, 0.1, 0.01)})
    vs_ab("fig08", pan, c)
vs_ab("fig15", "a", {f"Ctw*={c:g}": dict(UNCOATED, Ctw=c, Cmw=0.1) for c in (0, 0.1, 0.2, 0.4)})
vs_ab("fig15", "b", {f"Ctw*={c:g}": dict(COATED, d=0.01, Ctw=c, Cmw=0.1) for c in (0, 0.1, 0.2, 0.4)})
for pan, ks in (("a", 10.0), ("b", 0.1)):
    vs_ab("fig17", pan, {"uncoated sigma=0": dict(UNCOATED, ks=ks, sigma=0), "uncoated sigma=1": dict(UNCOATED, ks=ks, sigma=1),
                         "coated sigma=0": dict(COATED, ks=ks, sigma=0), "coated sigma=1": dict(COATED, ks=ks, sigma=1)})

# One task per curve; each finished curve is cached (key: solver/common source + parameters), so an interrupted run
# resumes where it stopped and a rerun with unchanged code costs nothing.
import hashlib, json, os, sys, time
from multiprocessing import Pool
from common import DATA
from solver import solve
CACHE = os.path.join(DATA, "cache"); os.makedirs(CACHE, exist_ok=True)
SRC = hashlib.sha1(b"".join(open(f, "rb").read() for f in ("solver.py", "common.py"))).hexdigest()[:12]


def curve_tasks(p, key, x):
    out = []
    for xv in x:
        q = dict(p); ab = q.pop("_ab", None)
        if key == "ab":
            ab = xv
        else:
            q[key] = xv
            if key == "Ct":
                q["Cm"] = xv / 2
        out.append((float(ab), q))
    return out


def cache_file(tasks):
    h = hashlib.sha1((SRC + json.dumps(tasks, sort_keys=True)).encode()).hexdigest()[:20]
    return os.path.join(CACHE, h + ".npy")


def run_curve(tasks):
    f = cache_file(tasks)
    if os.path.exists(f):
        return np.load(f)
    y = np.array([solve(ab, **q) for ab, q in tasks])
    np.save(f, y)
    return y


jobs = []
for si, (stem, pan, xname, xs, x, curves) in enumerate(specs):
    for lab, (p, key) in curves.items():
        jobs.append((si, lab, curve_tasks(p, key, x)))
todo = sum(not os.path.exists(cache_file(t)) for _, _, t in jobs)
print(f"{len(jobs)} curves, {todo} to compute", flush=True)
out, t0 = {}, time.time()
with Pool(4) as pool:
    # longest curves (near-contact points) first, for load balance
    order = sorted(range(len(jobs)), key=lambda i: -sum(ab for ab, _ in jobs[i][2] if ab > 0.9))
    for n, (i, y) in enumerate(zip(order, pool.imap(run_curve, [jobs[i][2] for i in order]))):
        si, lab, _ = jobs[i]
        out.setdefault(si, {})[lab] = y
        print(f"[{n + 1}/{len(jobs)}] {specs[si][0]}{specs[si][1]} {lab} ({time.time() - t0:.0f}s)", flush=True)
for si, (stem, pan, xname, xs, x, curves) in enumerate(specs):
    write_csv(stem, pan, x, {k: out[si][k] for k in curves}, xname, xscale=xs)

# Fig. 12: U is linear in sigma (creep enters only through gamma_m), so two solves per curve give the exact line.
sig = np.linspace(0, 2, 201)
for pan, base in (("a", UNCOATED), ("b", COATED)):
    r = pmap([(s, dict(base, sigma=v)) for s in SEPS for v in (0.0, 1.0)])
    write_csv("fig12", pan, sig, {f"a/b={s:g}": r[2 * i] + (r[2 * i + 1] - r[2 * i]) * sig for i, s in enumerate(SEPS)}, "sigma")

# Fig. 10: velocity change due to the coating over (kc*, d/a) at a/b = 0.8
kc = np.logspace(-2, 2, 61); dd = np.logspace(-2, 1, 61)
for pan, ks in (("a", 0.1), ("b", 10.0)):
    u0 = pmap([(0.8, dict(UNCOATED, ks=ks))])[0]
    r = np.array(pmap([(0.8, dict(COATED, ks=ks, kc=k, d=d)) for d in dd for k in kc])).reshape(len(dd), len(kc))
    np.savez(f"../figures/data/fig10_{pan}.npz", kc=kc, d=dd, dU=100 * (r - u0) / u0)
print("done")
