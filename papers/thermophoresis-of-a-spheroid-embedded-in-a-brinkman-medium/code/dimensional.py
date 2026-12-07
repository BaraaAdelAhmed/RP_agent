"""Fig. 12 data: dimensional thermophoretic velocity of aerosol spheroids in a fibrous filter (air, 300 K).

Air: nu = 1.6e-5 m^2/s, mean free path l = 0.068 um; slip coefficients C_s = 1.17, C_t = 2.18, C_m = 1.14
(Brock-type values used by Keh and co-workers), C_h = 0. Gradient E = 1e4 K/m (10 K/mm), T0 = 300 K.
High-porosity filter: mu_tilde = mu; sqrt(K) = 5 um (panel a) and 1 um (panel b). Particle k* = 10.
Polar semi-axis b from 0.7 um (Kn <= 0.1, slip-flow limit) to 10 um.
"""
import os; [os.environ.setdefault(v, "1") for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]  # noqa: E702
import numpy as np

from common import write_csv, U, CHIS
from rp_agent.numbers import record

NU, ELL, CS, CT, CM = 1.6e-5, 0.068e-6, 1.17, 2.18, 1.14
E, T0, KSTAR = 1.0e4, 300.0, 10.0
UC = CS * NU * E / T0                       # m/s
b = np.logspace(np.log10(0.7e-6), np.log10(10e-6), 200)
SHAPES = (0.6, 1.0, 1.6)
res = {}
for panel, sqK in (("a", 5e-6), ("b", 1e-6)):
    cols = {}
    for chi in SHAPES:
        cols[f"chi={chi:g}"] = np.array([UC * 1e6 * U(chi, bb / sqK, k=KSTAR, Ct=CT * ELL / bb, Cm=CM * ELL / bb, Ch=0.0)
                                         for bb in b])
    if panel == "b":      # in panel a (alpha <= 2) the clear-gas curve lies on the sphere curve
        cols["clear gas chi=1"] = np.array([UC * 1e6 * U(1.0, 0.0, k=KSTAR, Ct=CT * ELL / bb, Cm=CM * ELL / bb, Ch=0.0)
                                            for bb in b])
    write_csv("fig12", panel, b * 1e6, cols, xscale="log", xname="b_um")
    res[panel] = cols
record("UcMmPerS", UC * 1e3, fmt="{:.2f}", desc="creep velocity scale C_s nu E/T0 in mm/s (Fig. 12)")
i = -1
r = res["b"]["chi=0.6"][i] / res["b"]["chi=1.6"][i]
record("DimRatioLarge", r, fmt="{:.2f}", desc="U(chi=0.6)/U(chi=1.6) at b = 10 um, sqrt(K) = 1 um (Fig. 12b)")
r = res["b"]["chi=0.6"][0] / res["b"]["chi=1.6"][0]
record("DimRatioSmall", r, fmt="{:.1f}", desc="U(chi=0.6)/U(chi=1.6) at b = 0.7 um, sqrt(K) = 1 um (Fig. 12b)")
record("DimSphereClearLarge", res["b"]["clear gas chi=1"][-1] / res["b"]["chi=1"][-1], fmt="{:.1f}",
       desc="clear-gas over filter velocity of a sphere, b = 10 um, sqrt(K) = 1 um (Fig. 12b)")
print("done fig12")
