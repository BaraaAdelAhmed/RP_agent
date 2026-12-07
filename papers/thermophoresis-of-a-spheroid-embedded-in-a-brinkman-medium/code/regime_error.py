"""Fig. 11 data: relative error of the O(eps^2) velocity over the (alpha, chi) grid of curves.regime.

The coefficients U*_0, U*_1, U*_2 are taken from central differences of the collocation solution in eps
(coefcurves.coefs), which agree with the perturbation solution (Fig. 10 markers)."""
import os; [os.environ.setdefault(v, "1") for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]  # noqa: E702
import numpy as np

from common import RESULTS, DEFAULT, HOOK, U
from rp_agent.numbers import record


def coefs(al, kw):
    u0 = U(1.0, al, **kw)
    d = {}
    for h in (0.02, 0.04):
        up, um = U(1 + h, al, **kw), U(1 - h, al, **kw)
        d[h] = ((up - um) / (2 * h), (up + um - 2 * u0) / (2 * h * h))
    return u0, (4 * d[0.02][0] - d[0.04][0]) / 3, (4 * d[0.02][1] - d[0.04][1]) / 3


for tag, par in (("default", DEFAULT), ("hook", HOOK)):
    d = np.load(RESULTS / f"regime_{tag}.npz")
    a, c, G = d["alpha"], d["chi"], d["U"]
    C = np.array([coefs(al, par) for al in a])          # (n_alpha, 3)
    e = (c - 1)[:, None]
    P2 = C[None, :, 0] + e * C[None, :, 1] + e ** 2 * C[None, :, 2]
    err = np.abs(P2 - G) / G
    np.savez(RESULTS / f"regime_err_{tag}.npz", alpha=a, chi=c, err=err)
    shape = 100 * (G / d["Usph"][None, :] - 1)
    if tag == "hook":
        j = np.argmin(np.abs(a - 30))
        record("ShapeHookProlateThirty", shape[0, j], fmt="{:.0f}",
               desc="shape effect (%) of the chi=0.6 creep-only particle at alpha=30 (Fig. 11a)")
        record("ShapeHookOblateThirty", shape[-1, j], fmt="{:.0f}",
               desc="shape effect (%) of the chi=1.6 creep-only particle at alpha=30 (Fig. 11a)")
    print(tag, "max err", err.max())
print("done regime_error")
