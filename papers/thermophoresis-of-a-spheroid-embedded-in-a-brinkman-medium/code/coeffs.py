"""O(eps^2) perturbation coefficients U*_0(alpha), U*_1(alpha), U*_2(alpha) for fixed surface parameters.

The physical parameters (k*, Ct*, Cm*, Ch*) are substituted as exact rationals before the algebra; the Brinkman
radial derivatives D_n^(j) (functions of alpha) are kept as symbols, so each coefficient is an exact rational
function of them, evaluated afterwards for any alpha. Results are cached in results/coeffs_<tag>.pkl.

Usage: python3 coeffs.py k Ct Cm Ch     (rationals such as 1/10 are accepted)
"""
from __future__ import annotations

import pickle
import random
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
import sympy as sp

import perturbation as P

RESULTS = Path(__file__).resolve().parents[1] / "results"


def tag(k, Ct, Cm, Ch):
    return "_".join(str(sp.Rational(x)).replace("/", "o") for x in (k, Ct, Cm, Ch))


def derive(k, Ct, Cm, Ch):
    P.ORDER = 2
    P.PARAMS = {P.k: sp.Rational(k), P.Ct: sp.Rational(Ct), P.Cm: sp.Rational(Cm), P.Ch: sp.Rational(Ch)}
    rnd = random.Random(1)
    probe = {sp.Symbol(f"D{n}_{j}"): sp.Rational(rnd.randint(-50, 50), rnd.randint(7, 31))
             for n in P.FMODES for j in range(1, P.NDER + 1)}
    P.SIMP = sp.cancel
    P.RESID_NONZERO = lambda q: sp.sympify(q).subs(probe) != 0
    tsol, Tm, inv = P.thermal()
    fsol = P.flow(Tm, inv)
    U = [sp.cancel(-fsol[P.Us[o]]) for o in range(3)]
    RESULTS.mkdir(exist_ok=True)
    out = RESULTS / f"coeffs_{tag(k, Ct, Cm, Ch)}.pkl"
    out.write_bytes(pickle.dumps([sp.srepr(u) for u in U]))
    return U


def brinkman_D_numeric(alpha):
    """Numerical values of D_n^(j)(alpha) from the closed forms of perturbation.brinkman_derivs."""
    return {s: f(alpha) for s, f in _D_funcs().items()}


@lru_cache(maxsize=1)
def _D_funcs():
    out = {}
    for n in P.FMODES:
        for s, expr in P.brinkman_derivs(n).items():
            out[s] = sp.lambdify(P.al, expr, "numpy")
    return out


def numeric(alpha, k, Ct, Cm, Ch, prec=30):
    """U*_0, U*_1, U*_2 at one alpha > 0: the same order-by-order equations as derive(), with the Brinkman
    factors D_n^(j)(alpha) substituted as 30-digit numbers (exact rationals for the surface parameters)."""
    P.ORDER = 2
    par = {P.k: sp.Rational(k), P.Ct: sp.Rational(Ct), P.Cm: sp.Rational(Cm), P.Ch: sp.Rational(Ch)}
    par.update({s: sp.Float(float(v), prec) for s, v in brinkman_D_numeric(float(alpha)).items()})
    P.PARAMS = par
    P.SIMP = lambda x: sp.N(x, prec)
    P.RESID_NONZERO = lambda q: abs(complex(sp.N(q))) > 1e-15
    tsol, Tm, inv = P.thermal()
    fsol = P.flow(Tm, inv)
    return [float(-fsol[P.Us[o]]) for o in range(3)]


@lru_cache(maxsize=None)
def functions(k, Ct, Cm, Ch):
    """Vectorised U*_j(alpha), j = 0, 1, 2, for the given surface parameters (derived on first use)."""
    f = RESULTS / f"coeffs_{tag(k, Ct, Cm, Ch)}.pkl"
    if f.exists():
        U = [eval(s, {**sp.__dict__}) for s in pickle.loads(f.read_bytes())]
    else:
        U = derive(k, Ct, Cm, Ch)
    syms = sorted(_D_funcs(), key=str)
    lam = [sp.lambdify(syms, u, "numpy") for u in U]
    Df = [_D_funcs()[s] for s in syms]

    def make(j):
        def g(alpha):
            alpha = np.asarray(alpha, dtype=float)
            return lam[j](*[d(alpha) for d in Df]) * np.ones_like(alpha)
        return g
    return tuple(make(j) for j in range(3))


if __name__ == "__main__":
    import time
    args = sys.argv[1:] or ["0", "0", "0", "0"]
    t0 = time.time()
    U = derive(*args)
    print(f"{args}: derived in {time.time() - t0:.0f}s")
    f0, f1, f2 = functions(*args)
    for a in (0.5, 2.0, 10.0):
        print(a, f0(a), f1(a), f2(a))
