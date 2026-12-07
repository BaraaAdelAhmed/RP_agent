"""Fig. 10 data: shape coefficients U*_1(alpha), U*_2(alpha) of U* = U*_0 + eps U*_1 + eps^2 U*_2.

Curves: central differences of the collocation velocity in eps (h = 0.02 and 0.04, Richardson-extrapolated; the
truncation error is O(h^4) and the rounding error about 1e-8). Markers: the second-order perturbation solution
(coeffs.numeric) at a few alpha. The two agree to the plotting accuracy, which checks both.
"""
import os; [os.environ.setdefault(v, "1") for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]  # noqa: E702
import numpy as np

from common import write_csv, U
from coeffs import numeric
from rp_agent.numbers import record

SETS = {"creep only": dict(k=0.0, Ct=0.0, Cm=0.0, Ch=0.0),
        "k=0.1": dict(k=0.1, Ct=0.1, Cm=0.05, Ch=0.0), "k=1": dict(k=1.0, Ct=0.1, Cm=0.05, Ch=0.0),
        "k=10": dict(k=10.0, Ct=0.1, Cm=0.05, Ch=0.0), "k=100": dict(k=100.0, Ct=0.1, Cm=0.05, Ch=0.0)}
RAT = {0.0: "0", 0.1: "1/10", 0.05: "1/20", 1.0: "1", 10.0: "10", 100.0: "100"}


def coefs(al, kw):
    u0 = U(1.0, al, **kw)
    d = {}
    for h in (0.02, 0.04):
        up, um = U(1 + h, al, **kw), U(1 - h, al, **kw)
        d[h] = ((up - um) / (2 * h), (up + um - 2 * u0) / (2 * h * h))
    u1 = (4 * d[0.02][0] - d[0.04][0]) / 3
    u2 = (4 * d[0.02][1] - d[0.04][1]) / 3
    return u0, u1, u2


a = np.logspace(-2, np.log10(30), 220)
c0, c1, c2 = {}, {}, {}
for lab, kw in SETS.items():
    v = np.array([coefs(al, kw) for al in a])
    c0[lab], c1[lab], c2[lab] = v[:, 0], v[:, 1], v[:, 2]
write_csv("fig10", "a", a, c1, xscale="log", xname="alpha")
write_csv("fig10", "b", a, c2, xscale="log", xname="alpha")

# perturbation markers
am = np.array([0.1, 1.0, 10.0])
mk1, mk2, dev = {}, {}, 0.0
rows = []
for lab in ("creep only", "k=10"):
    kw = SETS[lab]
    vals = np.array([numeric(al, RAT[kw["k"]], RAT[kw["Ct"]], RAT[kw["Cm"]], RAT[kw["Ch"]]) for al in am])
    mk1[lab], mk2[lab] = vals[:, 1], vals[:, 2]
    name = r"$\ks=0$, creep only" if lab == "creep only" else r"$\ks=10$, $\Cts=0.1$, $\Cms=0.05$"
    for al, v in zip(am, vals):
        rows.append(f"{name} & {al:g} & {v[0]:.8f} & {v[1]:.8f} & {v[2]:.8f} \\\\")
    fd = np.array([coefs(al, kw) for al in am])
    dev = max(dev, np.max(np.abs(fd[:, 1:] - vals[:, 1:])))
from common import ROOT
(ROOT / "tables").mkdir(exist_ok=True)
(ROOT / "tables" / "coefficients.tex").write_text("\n".join(rows) + "\n")
np.savez(ROOT / "results" / "fig10_markers.npz", alpha=am, **{f"u1 {k}": v for k, v in mk1.items()},
         **{f"u2 {k}": v for k, v in mk2.items()})
record("CoefDev", dev, fmt="{:.0e}", desc="max |difference| of U1*, U2* between perturbation and collocation (Fig. 10)")
i = np.argmin(c1["creep only"])
record("UoneMin", c1["creep only"][i], fmt="{:.3f}", desc="minimum of U1* for the creep-only particle (Fig. 10a)")
record("UoneMinAlpha", a[i], fmt="{:.1f}", desc="alpha at the minimum of U1*, creep-only particle (Fig. 10a)")
print("done fig10")
