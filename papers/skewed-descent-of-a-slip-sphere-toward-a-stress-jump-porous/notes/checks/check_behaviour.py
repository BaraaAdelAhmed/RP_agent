"""Direct solves (method II) that bracket the changes of behaviour located on the sweep splines
(notes/behaviour_changes.md): the sign change of the rolling ratio of the drop at the wall and of the bubble over
the reference bed, and the f_t maximum at sigma = -0.9, each at two truncations."""
import sys, pathlib, json
import numpy as np
from multiprocessing import Pool
HERE = pathlib.Path(__file__).resolve().parents[2] / "code"
sys.path.insert(0, str(HERE))
import sweep, method2

CASES = [("drop, wall", dict(alpha=np.inf), (0.165, 0.175)),
         ("bubble, reference bed", dict(kappa=0.0), (1.15, 1.19)),
         ("drop, alpha=3, sigma=-0.9", dict(alpha=3.0, sigma=-0.9), (0.70, 0.76, 0.82))]


def solve(arg):
    name, kw, eps, N = arg
    p = sweep.pset(**kw); a = p['alpha']
    o = method2.coefficients(1.0 + eps, 1e-8 if p['kappa'] == 0 else p['kappa'], p['beta'],
                             alpha=(a if np.isfinite(a) else 10.0), eta_t=1.0 / p['eta'] ** 2, sigma=p['sigma'],
                             wall=('noslip' if np.isinf(a) else None), N=N, panel=sweep.PANEL)
    return name, eps, N, float(o['f_t']), float(o['rolling'])


if __name__ == "__main__":
    args = [(n, kw, e, N) for n, kw, es in CASES for e in es for N in (32, 40)]
    with Pool(4) as pool:
        for r in pool.imap(solve, args):
            print("%-28s eps=%.3f N=%d  f_t=%.8f  chi=%+.6f" % r, flush=True)
