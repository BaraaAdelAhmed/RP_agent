"""Dissipation budget and interface exchange flow against alpha (lam = 1, beta_s = 0, beta = inf and 1), for the
normal and the parallel translation. Writes results/creative.npz."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import pathlib, sys
import numpy as np
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mfs import Bisected
from sweep import prod_kw
from fields import budget, collar

ALPHAS = np.geomspace(0.1, 10.0, 9)
BETAS = [np.inf, 1.0]
TERMS = ['slip_C', 'slip_P', 'visc_C', 'visc_P', 'darcy', 'jump', 'total']


def job(al):
    kw = prod_kw(al)
    kw['kpanel'] = 1.0                       # Hankel quadrature valid out to rho ~ 8 (volume and interface grids)
    pb = Bisected(lamP=1.0, alphaP=al, beta_s=0.0, **kw)
    out = []
    for b in BETAS:
        row = []
        for case, which, key in (('ax', 't', 'Fz'), ('as', 't', 'Fx')):
            c, _ = pb.solve(case, which, beta=b)
            pb.beta = b
            L, _ = pb.loads(case, c)
            B = budget(pb, case, c, which, beta=b)
            r0, q = collar(pb, case, c)
            row.append([-L[key]] + [B[t] for t in TERMS] + [r0, q])
        out.append(row)
    return out


def main():
    with Pool(os.cpu_count()) as P:
        res = np.array(P.map(job, list(ALPHAS), chunksize=1))       # (alpha, beta, case, 1 + 7 + 2)
    np.savez(HERE.parent / "results" / "creative.npz", alpha=ALPHAS, beta=np.array(BETAS), terms=TERMS, res=res)
    print(res[:, :, :, [0, 7, 8, 9]])


if __name__ == "__main__":
    main()
