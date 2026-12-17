"""Exact locations of the changes of behaviour discussed in the text (Stage 4b of the second draft), by root
finding on the spline-interpolated mobility tables (cubic splines in ln(H - 1)) and on the saved figure data."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figure_src"))
import numpy as np
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from common import rows, mobility as table_mobility
from params import KA_DESIGN, KAPPA_SET
from rp_agent.numbers import record

out = {}
# (1) sign reversal of f_Omega near contact, ka = 0.3 (table B, Fig. P3)
for kap, tag in ((0.5, "Low"), (2.0, "Two")):
    par, val = rows("B", ka=0.3, kappa=kap, Kn=0.03, Ch=3.0)
    o = np.argsort(par[:, 1]); H = par[o, 1]; fO = val[o, 2]
    sp = CubicSpline(np.log(H - 1), fO)
    g = np.log(np.geomspace(H[0] - 1, H[-1] - 1, 4000))
    s = np.where(np.diff(np.sign(sp(g))))[0]
    roots = [np.exp(brentq(sp, g[i], g[i + 1])) for i in s]
    out[f"fO_zero_gap_{tag}"] = roots
    if roots:
        record(f"RotRevGap{tag}", roots[0], fmt="{:.3f}", desc=f"gap (h-a)/a where f_Omega changes sign, kappa={kap}, ka=0.3")
# (2) trap height H* of the benchmark particle (PSL, ka = 0.2), which Table 3 brackets between H = 3 and 5
M = table_mobility(0.2, 5.7, 0.03, tag="A")
Zs = M.centre()
record("BenchTrapH", Zs / 0.2, fmt="{:.2f}", desc="H of the zero of f_x, PSL, ka = 0.2, Kn = 0.03")
out["bench_trapH"] = Zs / 0.2
# (3) extrema of the focus-rate ratio against ka (Fig. P6), from the saved data
import csv
rowsP6 = [r for r in csv.reader(open(os.path.join(os.path.dirname(__file__), "..", "figure_src", "data", "p6_focus_rate__a.csv"))) if not r[0].startswith("#")]
head, data = rowsP6[0], np.array(rowsP6[1:], float)
ka = data[:, 0]
for j, name in enumerate(head[1:], start=1):
    y = data[:, j]
    ok = np.isfinite(y)
    i = int(np.nanargmin(y))
    out[f"P6_min_{name}"] = (float(ka[i]), float(y[i]))
    # refine the minimum by a parabola through the three neighbouring samples (log ka)
    if 0 < i < len(ka) - 1 and ok[i - 1] and ok[i + 1]:
        x3 = np.log(ka[i - 1:i + 2]); c = np.polyfit(x3, y[i - 1:i + 2], 2)
        out[f"P6_min_{name}"] = (float(np.exp(-c[1] / (2 * c[0]))), float(np.polyval(c, -c[1] / (2 * c[0]))))
# gap at the trap where the focus contracts fastest, from the trap heights of Fig. P5
L = [r for r in csv.reader(open(os.path.join(os.path.dirname(__file__), "..", "figure_src", "data", "p5_trap_height__a.csv"))) if not r[0].startswith("#")]
h5, d5 = L[0], np.array([[float(x) if x not in ("", "nan") else np.nan for x in r] for r in L[1:]])
for name, tag in (("kappa=0.5", "Low"), ("kappa=2", "Two"), ("kappa=5.7", "PSL"), ("kappa=53", "Silica")):
    kam, ymin = out[f"P6_min_{name}"]
    Z = np.interp(np.log(kam), np.log(d5[:, 0]), d5[:, h5.index(name)])
    out[f"P6_min_gap_{name}"] = Z / kam - 1
    record(f"FocMinKa{tag}", kam, fmt="{:.2f}", desc=f"ka of the fastest focus contraction (Fig. P6), {name}")
    record(f"FocMinGap{tag}", Z / kam - 1, fmt="{:.2f}", desc=f"gap (h*-a)/a at the fastest focus contraction, {name}")
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "notes", "checks", "behaviour_out.json"), "w"), indent=1)
