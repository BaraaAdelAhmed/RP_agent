"""Every number quoted in the text of Secs. 3-6 that is not recorded by another script."""
import os; [os.environ.setdefault(v, "1") for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]  # noqa: E702
import numpy as np

from common import U, HOOK, DEFAULT
from solver import solve, volume
from rp_agent.numbers import record


def usph_hook(a):
    return 9 * (1 + a) / (a * a + 9 * a + 9)


def lamb(chi):
    if abs(chi - 1) < 1e-12:
        a0 = 2 / 3
    elif chi < 1:
        e = np.sqrt(1 - chi ** 2); a0 = 2 * (1 - e ** 2) / e ** 3 * (0.5 * np.log((1 + e) / (1 - e)) - e)
    else:
        e = np.sqrt(1 - 1 / chi ** 2); a0 = 2 / e ** 2 * (1 - np.sqrt(1 - e ** 2) / e * np.arcsin(e))
    return a0 / (2 - a0) * volume(chi)


W = {0.6: "PtSix", 1.0: "One", 1.6: "OnePtSix"}
# creep-only particle (Fig. 4)
for chi in (0.6, 1.0, 1.6):
    for al, an in ((2.0, "Two"), (30.0, "Thirty")):
        record(f"UHook{W[chi]}{an}", U(chi, al, **HOOK), fmt="{:.3f}",
               desc=f"U* creep-only, chi={chi}, alpha={al} (Fig. 4)")
for chi in (0.6, 1.6):
    u = U(chi, 30.0, **HOOK)
    record(f"RatioSameB{W[chi]}", u / usph_hook(30.0), fmt="{:.2f}",
           desc=f"U*/U*_sphere (same b), creep-only, chi={chi}, alpha=30 (Fig. 4b)")
    record(f"RatioEqVol{W[chi]}", u / usph_hook(30.0 * chi ** (2 / 3)), fmt="{:.2f}",
           desc=f"U*/U*_sphere of equal volume, creep-only, chi={chi}, alpha=30")
record("UHookPtSixSmall", U(0.6, 0.01, **HOOK), fmt="{:.5f}", desc="U* creep-only, chi=0.6, alpha=0.01")
record("MassRatio", lamb(1.6) / lamb(0.6), fmt="{:.0f}", desc="added mass ratio chi=1.6 / chi=0.6 at fixed b")
record("MassPtSix", lamb(0.6), fmt="{:.3f}", desc="added mass chi=0.6"); record("MassOnePtSix", lamb(1.6), fmt="{:.2f}", desc="added mass chi=1.6")
dev = 0.0
for chi in (0.6, 0.8, 1.0, 1.25, 1.6):
    for al in (0.5, 2.0, 10.0):
        d = solve(chi, al, N=40, full=True)
        dev = max(dev, abs(d["U"] - (1 + al ** 2 * lamb(chi) / d["FU"])) / d["U"])
record("AddedMassDev", dev, fmt="{:.0e}", desc="max relative deviation of the added-mass law from collocation")

# default parameters (Figs. 5-9)
for chi in (0.6, 1.0, 1.6):
    for al, an in ((0.0, "Zero"), (20.0, "Twenty")):
        record(f"UDef{W[chi]}{an}", U(chi, al), fmt="{:.3f}", desc=f"U* default, chi={chi}, alpha={al} (Fig. 5)")
r0 = U(0.6, 0.0) / U(1.6, 0.0); r20 = U(0.6, 20.0) / U(1.6, 20.0)
record("DefSpreadZero", r0, fmt="{:.1f}", desc="U*(0.6)/U*(1.6), default, alpha=0 (Fig. 5)")
record("DefSpreadTwenty", r20, fmt="{:.1f}", desc="U*(0.6)/U*(1.6), default, alpha=20 (Fig. 5)")
record("KinfSphere", U(1.0, 0.5, k=1e3), fmt="{:.3f}", desc="U* sphere, alpha=0.5, k*=1000 (Fig. 6a)")
record("KinfClear", 2 * 0.1 / ((1 + 2 * 0.05) * (1 + 2 * 0.1)), fmt="{:.3f}",
       desc="clear-gas sphere limit k* -> infinity, 2Ct/((1+2Cm)(1+2Ct))")
for al, an in ((0.5, "Half"), (5.0, "Five")):
    record(f"KzeroRatio{an}", U(0.6, al, k=0.01) / U(1.6, al, k=0.01), fmt="{:.2f}",
           desc=f"U*(0.6)/U*(1.6) at k*=0.01, alpha={al} (Fig. 6)")
    record(f"KinfRatio{an}", U(0.6, al, k=1e3) / U(1.6, al, k=1e3), fmt="{:.2f}",
           desc=f"U*(0.6)/U*(1.6) at k*=1000, alpha={al} (Fig. 6)")
for chi in (0.6, 1.6):
    record(f"CtGain{W[chi]}", U(chi, 1.0, Ct=0.5) / U(chi, 1.0, Ct=0.0), fmt="{:.1f}",
           desc=f"U*(Ct=0.5)/U*(Ct=0), chi={chi}, alpha=1 (Fig. 7)")
for al, an in ((0.5, "Half"), (5.0, "Five")):
    record(f"CmLoss{an}", 100 * (1 - U(1.0, al, Cm=0.5) / U(1.0, al, Cm=0.0)), fmt="{:.0f}",
           desc=f"relative reduction (%) of U* from Cm=0 to 0.5, sphere, alpha={al} (Fig. 8)")
for kk, kn in ((0.1, "Low"), (10.0, "High")):
    s = (U(1.6, 0.0, k=kk, Ch=0.3) - U(1.6, 0.0, k=kk, Ch=0.0)) / 0.3
    record(f"ChSlope{kn}", s, fmt="{:.2f}", desc=f"dU*/dCh*, chi=1.6, alpha=0, k*={kk} (Fig. 9)")
# linearity in Ch
lin = abs(U(1.6, 2.0, k=0.1, Ch=0.15) - 0.5 * (U(1.6, 2.0, k=0.1, Ch=0.0) + U(1.6, 2.0, k=0.1, Ch=0.3)))
record("ChNonlin", lin, fmt="{:.0e}", desc="deviation of U* from linearity in Ch* (Fig. 9)")
print("done quoted")
