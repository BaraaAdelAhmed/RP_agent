"""Validation against exact limits and an independent solver (Table: limits). Writes results/validation.npz and records
the table entries and the agreement figures quoted in the text."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import pathlib, sys
import numpy as np
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "tests"))
from mfs import resistance
from sweep import prod_kw
from test_mfs import basset, brinkman
from rp_agent.numbers import record

OTHER = ROOT.parent / "skewed-descent-of-a-slip-sphere-toward-a-stress-jump-porous" / "code"


def task(name):
    if name == 'basset_noslip':
        o = resistance(lamP=1.0, alphaP=0.0, beta_s=0.0, **prod_kw(0.0))
        Kt, Kr = basset(np.inf)
    elif name == 'basset_slip':
        o = resistance(beta=1.0, lamP=1.0, alphaP=0.0, beta_s=0.0, **prod_kw(0.0))
        Kt, Kr = basset(1.0)
    elif name == 'brinkman_noslip':
        o = resistance(lamP=1.0, alphaP=2.0, lamC=1.0, alphaC=2.0, beta_s=0.0, **prod_kw(2.0))
        Kt, Kr = brinkman(1.0, 2.0, np.inf)
    elif name == 'brinkman_slip':
        o = resistance(beta=5.0, lamP=2.0, alphaP=4.0, lamC=2.0, alphaC=4.0, beta_s=0.0, **prod_kw(4.0))
        Kt, Kr = brinkman(2.0, 4.0, 5.0)
    elif name.startswith('dual'):
        lam = 2.0 if name == 'dual_a' else 0.5
        o = resistance(lamP=lam, alphaP=0.0, beta_s=0.0, **prod_kw(0.0, Nr=20))
        return o
    elif name == 'above':
        o = resistance(lamP=1.5, alphaP=2.0, beta_s=0.3, zc=-1.5, Nr=12, kpanel=2.0, kdecay=30.0)
        return o
    return dict(o=o, Kt=Kt, Kr=Kr)


def main():
    names = ['basset_noslip', 'basset_slip', 'brinkman_noslip', 'brinkman_slip', 'dual_a', 'dual_b', 'above']
    with Pool(os.cpu_count()) as P:
        res = dict(zip(names, P.map(task, names, chunksize=1)))
    # Exact limits: table entries and the largest relative error
    err = 0.0
    tags = {'basset_noslip': 'BasN', 'basset_slip': 'BasS', 'brinkman_noslip': 'BriN', 'brinkman_slip': 'BriS'}
    for n, t in tags.items():
        r = res[n]
        o = r['o']
        for k, ex in (('Knt', r['Kt']), ('Kpt', r['Kt']), ('Knr', r['Kr']), ('Kpr', r['Kr'])):
            err = max(err, abs(o[k] / ex - 1))
        record(f"Val{t}ExT", r['Kt'], fmt="{:.6f}", desc=f"{n}: exact translation coefficient")
        record(f"Val{t}ExR", r['Kr'], fmt="{:.6f}", desc=f"{n}: exact rotation coefficient")
        for k, lab in (('Knt', 'Knt'), ('Kpt', 'Kpt'), ('Knr', 'Knr'), ('Kpr', 'Kpr')):
            record(f"Val{t}{lab}", o[k], fmt="{:.6f}", desc=f"{n}: computed {k}")
        record(f"Val{t}Kc", abs(o['Kc']), fmt="{:.1e}", desc=f"{n}: |Kc| (exact 0)")
    record("ValLimitErr", err, fmt="{:.0e}", desc="largest relative error against the exact limits")
    # Duality K(lam) = lam K(1/lam), Kc(lam) = -lam Kc(1/lam) at alpha = 0
    a, b = res['dual_a'], res['dual_b']
    dual = max(abs(a[k] / (2.0 * b[k]) - 1) for k in ('Knt', 'Knr', 'Kpt', 'Kpr'))
    dualc = abs(a['Kc'] / (-2.0 * b['Kc']) - 1)
    record("ValDual", 100 * dual, fmt="{:.2f}", desc="duality defect (%) of the four diagonal coefficients, lam=2 vs 1/2")
    record("ValDualC", 100 * dualc, fmt="{:.2f}", desc="duality defect (%) of the coupling, lam=2 vs 1/2")
    for k in ('Knt', 'Knr', 'Kpt', 'Kpr', 'Kc'):
        record(f"ValDuA{k}", a[k], fmt="{:.4f}", desc=f"lam=2, alpha=0: {k}")
        record(f"ValDuB{k}", b[k], fmt="{:.4f}", desc=f"lam=1/2, alpha=0: {k}")
    # Sphere wholly in the clear liquid at h = 1.5 above the porous half-space, against the Lamb-Fourier solver
    sys.path.insert(0, str(OTHER))
    from method1 import coefficients
    r = coefficients(1.5, np.inf, np.inf, 2.0, 1.5, 0.3, N=28)
    o = res['above']
    pairs = [('Knt', 6 * np.pi * r['f_n']), ('Kpt', 6 * np.pi * r['f_tt']), ('Kpr', 8 * np.pi * r['g_rr']),
             ('Kc', -8 * np.pi * r['g_rt'])]
    dev = max(abs(o[k] / v - 1) for k, v in pairs)
    for k, v in pairs:
        record(f"ValAbove{k}", o[k], fmt="{:.6f}", desc=f"sphere at h=1.5 above the bed: MFS {k}")
        record(f"ValAboveRef{k}", v, fmt="{:.6f}", desc=f"sphere at h=1.5 above the bed: Lamb-Fourier {k}")
    record("ValAboveErr", dev, fmt="{:.0e}", desc="largest relative difference MFS vs Lamb-Fourier solver")
    np.savez(ROOT / "results" / "validation.npz", err=err, dual=dual, dualc=dualc, dev=dev)
    print(f"limits {err:.1e}  duality {dual:.2e}/{dualc:.2e}  above {dev:.1e}")


if __name__ == "__main__":
    main()
