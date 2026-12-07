"""Shared parameters and helpers for the result scripts."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
from pathlib import Path

import numpy as np

from solver import solve

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "figures" / "data"
RESULTS = ROOT / "results"
DATA.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(exist_ok=True)

N_WORK = 40                 # collocation truncation used for every result (converged to 1e-5, tests/)
ALPHA_MAX = 30.0            # largest alpha for which the collocation is converged over 0.6 <= chi <= 1.6
CHI_RANGE = (0.6, 1.6)

# default surface parameters (Sec. 5.1): air at Kn = 0.05, particle much more conducting than the medium
DEFAULT = dict(k=10.0, Ct=0.1, Cm=0.05, Ch=0.0)
HOOK = dict(k=0.0, Ct=0.0, Cm=0.0, Ch=0.0)      # insulating particle, thermal creep only
CHIS = (0.6, 0.8, 1.0, 1.25, 1.6)              # aspect ratios for curve families (prolate ... oblate)


def U(chi, alpha, **kw):
    p = dict(DEFAULT); p.update(kw)
    return solve(chi, alpha, p["k"], p["Ct"], p["Cm"], p["Ch"], N=N_WORK)


def write_csv(stem, panel, x, cols, xscale="linear", yscale="linear", xname="x"):
    """figures/data/<stem>__<panel>.csv with a scale header line, x column and one column per curve."""
    path = DATA / f"{stem}__{panel}.csv"
    names = list(cols)
    with open(path, "w") as f:
        f.write(f"# xscale={xscale} yscale={yscale}\n")
        f.write(",".join([xname] + names) + "\n")
        for i, xi in enumerate(x):
            f.write(",".join([f"{xi:.10g}"] + [f"{cols[n][i]:.10g}" for n in names]) + "\n")
    return path


def read_csv(stem, panel):
    path = DATA / f"{stem}__{panel}.csv"
    lines = path.read_text().splitlines()
    head = lines[1].split(",")
    arr = np.array([[float(v) for v in ln.split(",")] for ln in lines[2:]])
    return arr[:, 0], {h: arr[:, j + 1] for j, h in enumerate(head[1:])}
