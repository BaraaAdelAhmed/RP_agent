"""2nd-draft referee checks. Reads only saved data (figures/data); reruns nothing.
1. Order of the second-order error: fit err2 = c3|eps|^3 + c4 eps^4 to both branches.
2. Shape effect at realistic permeability parameters (alpha <= 1) from the saved collocation curves
   and from the creep-only closed forms U0, U1."""
import csv, json
import numpy as np
from pathlib import Path
D = Path(__file__).resolve().parents[2] / "figures" / "data"

def load(name):
    r = list(csv.reader(open(D / name)))
    return r[1], np.array([[float(x) for x in row] for row in r[2:]])

out = {}
h, d = load("fig02__b.csv"); e = d[:, 0]; m = e <= 0.05
for j, n in ((2, "oblate"), (3, "prolate")):
    A = np.c_[e[m]**3, e[m]**4]; c = np.linalg.lstsq(A, d[m, j], rcond=None)[0]
    out[f"err2_{n}_c3"], out[f"err2_{n}_c4"] = c
    out[f"err2_{n}_misfit"] = float(np.max(abs(A @ c - d[m, j]) / d[m, j]))

h, d = load("fig04__a.csv"); a = d[:, 0]
for al in (0.1, 0.3, 1.0, 3.0):
    sph = np.interp(al, a, d[:, h.index("chi=1")])
    for chi in ("0.6", "1.6"):
        out[f"hook_ratio_chi{chi}_alpha{al}"] = float(np.interp(al, a, d[:, h.index(f"chi={chi}")]) / sph)
U0 = lambda al: 9*(1+al)/(al**2+9*al+9)
U1 = lambda al: -36*al**2*(2*al+3)/(5*(al**2+9*al+9)**2)
for al in (0.1, 0.3, 1.0, 3.0):
    out[f"hook_U1overU0_alpha{al}"] = U1(al)/U0(al)
h, d = load("fig10__a.csv")
for al in (0.0, 0.3, 1.0):
    for col in h[1:]:
        out[f"fig10a_{col}_alpha{al}"] = float(np.interp(al, d[:, 0], d[:, h.index(col)]))
print(json.dumps(out, indent=1))
json.dump(out, open(Path(__file__).with_suffix(".json"), "w"), indent=1)

# 3. Exact location of the minimum of U1 (creep only), eq:U1hook
import sympy as sp
a = sp.symbols("alpha", positive=True)
U1s = -36*a**2*(2*a+3)/(5*(a**2+9*a+9)**2)
num = sp.factor(sp.numer(sp.together(sp.diff(U1s, a))))
roots = [r for r in sp.Poly(sp.factor(num/(a)), a).nroots() if abs(sp.im(r)) < 1e-12 and sp.re(r) > 0]
print("dU1/dalpha numerator:", num, " positive root(s):", roots, " U1min =", [U1s.subs(a, r).evalf() for r in roots])
