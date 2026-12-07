"""Fig. 2 data: second-order perturbation (closed form, coeffs.py) against boundary collocation (solver.py).

Panel a: U* vs chi = 1 + eps for alpha in {0.5, 2, 10}; perturbation curves (O(eps), O(eps^2)) and collocation.
Panel b: |error| of the O(eps) and O(eps^2) results vs |eps| at alpha = 2 (oblate and prolate), log-log.
Surface parameters k* = 1/2, Ct* = Cm* = Ch* = 1/10 so that every term of the slip condition is active.
"""
import os; [os.environ.setdefault(v, "1") for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]  # noqa: E702
import numpy as np

from common import write_csv, N_WORK
from coeffs import numeric
from solver import solve
from rp_agent.numbers import record

PAR = ("1/2", "1/10", "1/10", "1/10")
KW = dict(k=0.5, Ct=0.1, Cm=0.1, Ch=-0.1)  # test value; = +0.1 in the 1st-draft sign convention
COEF = {}


def pert(al):
    if al not in COEF:
        COEF[al] = numeric(al, *PAR)
    return COEF[al]


def colloc(chi, al):
    return solve(chi, al, KW["k"], KW["Ct"], KW["Cm"], KW["Ch"], N=N_WORK)


ALPHAS = (0.5, 2.0, 10.0)
chi = np.linspace(0.6, 1.6, 201)
cols = {}
for al in ALPHAS:
    e = chi - 1
    U0, U1, U2 = pert(al)
    cols[f"pert1 alpha={al:g}"] = U0 + e * U1
    cols[f"pert2 alpha={al:g}"] = U0 + e * U1 + e ** 2 * U2
    cols[f"colloc alpha={al:g}"] = np.array([colloc(c, al) for c in chi])
write_csv("fig02", "a", chi, cols, xname="chi")

eps = np.logspace(-2, np.log10(0.4), 200)     # chi = 0.6 ... 1.4, inside the collocation range
al = 2.0
U0, U1, U2 = pert(al)
cols, err1s = {}, {}
for sgn, name in ((1, "oblate"), (-1, "prolate")):
    e = sgn * eps
    ex = np.array([colloc(1 + ei, al) for ei in e])
    if name == "oblate":    # the O(eps) error is even in eps to leading order: the prolate curve coincides
        cols["err1"] = np.abs(U0 + e * U1 - ex)
    err1s[name] = np.abs(U0 + e * U1 - ex)
    cols[f"err2 {name}"] = np.abs(U0 + e * U1 + e ** 2 * U2 - ex)
write_csv("fig02", "b", eps, cols, xscale="log", yscale="log", xname="eps")

# slopes of the error over 0.01 <= |eps| <= 0.05 and the error of the O(eps^2) result at the ends of the range
m = (eps >= 0.01) & (eps <= 0.05)
for name in ("oblate", "prolate"):
    for o in (1, 2):
        y = err1s[name] if o == 1 else cols[f"err2 {name}"]
        s = np.polyfit(np.log(eps[m]), np.log(y[m]), 1)[0]
        record(f"Slope{'One' if o == 1 else 'Two'}{name.capitalize()}", s, fmt="{:.2f}",
               desc=f"log-log slope of the O(eps^{o}) error vs |eps|, alpha=2, {name} (Fig. 2b)")
WORD = {0.8: "PtEight", 1.25: "OnePtTwoFive", 0.6: "PtSix", 1.6: "OnePtSix"}
for c in (0.8, 1.25, 0.6, 1.6):
    e = c - 1
    rel = abs(U0 + e * U1 + e ** 2 * U2 - colloc(c, al)) / colloc(c, al)
    record(f"PertErrChi{WORD[c]}", 100 * rel, fmt="{:.2g}",
           desc=f"relative error (%) of the O(eps^2) velocity at chi={c}, alpha=2 (Fig. 2)")
print("done fig02")
