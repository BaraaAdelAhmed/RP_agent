"""Shared parameter sets, grids and a parallel map for the result scripts."""
from __future__ import annotations

import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):  # before numpy: one BLAS thread per process
    os.environ.setdefault(_v, "1")
import os
from multiprocessing import Pool
import numpy as np
from solver import REF, solve

UNCOATED = dict(REF, d=0.0)            # bare wall with the particle's surface coefficients (case A of Chen & Keh)
COATED = dict(REF)                      # reference coating d/a = 1, kc* = 0.1
SEPS = [0.5, 0.7, 0.8, 0.9, 0.95, 0.99]
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "figures", "data")
TABLES = os.path.join(ROOT, "tables")


def ab_grid():
    """a/b from 0.01 to 0.99: 120 points up to 0.9 and 100 points refined toward contact."""
    return np.unique(np.concatenate([np.linspace(0.01, 0.9, 120), 0.99 - 0.09 * (np.linspace(0, 1, 100) ** 1.5)[::-1]]))


def _one(args):
    ab, p = args
    return solve(ab, **p)


def pmap(tasks, procs=4):
    """tasks: list of (a/b, params) -> list of U/U0, computed in parallel."""
    with Pool(procs) as pool:
        return pool.map(_one, tasks, chunksize=4)


def U(ab, base, **kw):
    p = dict(base); p.update(kw)
    return solve(ab, **p)


def write_csv(stem, panel, x, curves, xname, xscale="linear", yscale="linear"):
    os.makedirs(DATA, exist_ok=True)
    labels = list(curves)
    with open(os.path.join(DATA, f"{stem}__{panel}.csv"), "w") as f:
        f.write(f"# xscale={xscale} yscale={yscale}\n")
        f.write(",".join([xname] + labels) + "\n")
        for i, xv in enumerate(x):
            f.write(",".join([f"{xv:.8g}"] + [f"{curves[k][i]:.10g}" for k in labels]) + "\n")


def read_csv(stem, panel):
    path = os.path.join(DATA, f"{stem}__{panel}.csv")
    with open(path) as f:
        head = f.readline(); cols = f.readline().strip().split(",")
    arr = np.loadtxt(path, delimiter=",", skiprows=2)
    return cols, arr, head
