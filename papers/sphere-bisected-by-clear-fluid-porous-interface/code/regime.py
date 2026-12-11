"""Regime map in the (lambda, alpha) plane for a no-slip sphere with beta_s = 0.

Two boundaries are located by root finding on the full solution (production discretisation of sweep.py):
  alpha_c(lambda): the coupling K^c changes sign, so a torque-free sphere pushed along the interface stops rolling
                   along the clear liquid and starts rolling along the porous medium (exists for lambda < 1);
  alpha_d(lambda): the porous hemisphere carries 90% of the normal translation force (Darcy-dominated loading).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import pathlib, sys, json, hashlib
import numpy as np
from multiprocessing import Pool
from scipy.optimize import brentq

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mfs import resistance
from sweep import prod_kw, SRC_HASH

ROOT = HERE.parent
RES = ROOT / "results"
CACHE = ROOT / "data" / "cache" / "regime"
LAMS = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 2.0, 5.0]
GRID = np.geomspace(0.01, 10.0, 13)
SHARE = 0.9


def solve(al, lam):
    key = hashlib.sha1(json.dumps([SRC_HASH, al, lam, sorted(prod_kw(al).items())], default=str).encode()).hexdigest()[:20]
    f = CACHE / (key + ".json")
    if f.exists():
        return json.loads(f.read_text())
    o, parts, _ = resistance(split=True, betas=[np.inf], lamP=lam, alphaP=al, beta_s=0.0, **prod_kw(al))
    r = dict(Kc=float(o['Kc'][0]), Kpt=float(o['Kpt'][0]), Knt=float(o['Knt'][0]), Knt_P=float(parts['Knt']['P'][0]))
    CACHE.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(r))
    return r


def one(lam):
    rows = [solve(a, lam) for a in GRID]
    c = np.array([r['Kc'] / r['Kpt'] for r in rows])
    s = np.array([r['Knt_P'] / r['Knt'] for r in rows])
    ac = np.nan
    i = np.where(np.sign(c[:-1]) * np.sign(c[1:]) < 0)[0]
    if len(i) and lam < 1.0:
        lo, hi = np.log(GRID[i[0]]), np.log(GRID[i[0] + 1])
        ac = float(np.exp(brentq(lambda x: solve(float(np.exp(x)), lam)['Kc'], lo, hi, xtol=1e-4)))
    ad = np.nan
    j = np.where((s[:-1] - SHARE) * (s[1:] - SHARE) < 0)[0]
    if len(j):
        g = lambda x: (lambda r: r['Knt_P'] / r['Knt'] - SHARE)(solve(float(np.exp(x)), lam))
        ad = float(np.exp(brentq(g, np.log(GRID[j[0]]), np.log(GRID[j[0] + 1]), xtol=1e-3)))
    return dict(lam=lam, alpha_c=ac, alpha_d=ad, c=c.tolist(), share=s.tolist())


if __name__ == "__main__":
    from rp_agent.numbers import record
    with Pool(4) as p:
        out = p.map(one, LAMS)
    for o in out:
        print(f"lam={o['lam']}: alpha_c={o['alpha_c']:.4g}  alpha_d={o['alpha_d']:.4g}")
    np.savez(RES / "regime.npz", lam=np.array(LAMS), grid=GRID,
             alpha_c=np.array([o['alpha_c'] for o in out]), alpha_d=np.array([o['alpha_d'] for o in out]),
             c=np.array([o['c'] for o in out]), share=np.array([o['share'] for o in out]))
    get = {o['lam']: o for o in out}
    record("RegimeAcHalf", get[0.5]['alpha_c'], fmt="{:.2f}", desc="alpha_c at lambda=0.5 from root finding")
    record("RegimeAcPointThree", get[0.3]['alpha_c'], fmt="{:.2f}", desc="alpha_c at lambda=0.3")
    record("RegimeAcPointNine", get[0.9]['alpha_c'], fmt="{:.2f}", desc="alpha_c at lambda=0.9")
    slope = np.mean([get[l]['alpha_c'] / (1 - l) for l in (0.8, 0.9)])
    record("RegimeSlope", slope, fmt="{:.1f}", desc="alpha_c/(1 - lambda) near lambda = 1 (mean over 0.8, 0.9)")
    record("RegimeAdTwo", get[2.0]['alpha_d'], fmt="{:.1f}", desc="alpha where porous share of normal force = 0.9, lambda=2")
    record("RegimeAdFive", get[5.0]['alpha_d'], fmt="{:.1f}", desc="alpha where porous share = 0.9, lambda=5")
