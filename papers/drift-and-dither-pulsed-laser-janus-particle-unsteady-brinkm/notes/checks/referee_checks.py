"""Referee checks for the 2nd draft (independent of the figure scripts; nothing already plotted is recomputed).

Run: python3 notes/checks/referee_checks.py > notes/checks/referee_checks.out
1. Validity of the unsteady Brinkman model: omega K / nu = eps M^2 / (eta lambda^2) must be << 1.
2. Exact locations (root finding) of the changes of behaviour quoted in the text.
3. Puller-pusher regime in a liquid (lambda = 0), where the model is valid at every frequency.
4. High-frequency asymptotes (Eqs. Uwhigh, Sinf) against the closed forms: error and its rate.
5. Passivity: the rigid-sphere impedance has a positive real part (the medium only dissipates).
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize_scalar

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
import solver as S  # noqa: E402

P = 1 / 7.0
KAP, GAM, ME = 2.3, 6.1, 2.1


def Ur(lam, om, kap=KAP, gam=GAM, me=ME):
    return S.harmonic_velocity(lam, om, kap, gam, P, me) / S.drift(lam, kap)


def Sr(lam, om, kap=KAP, gam=GAM):
    return S.stresslet_closed(lam, om, kap, gam, P) / S.stresslet_closed(lam, 0.0, kap, gam, P)


print("== 1. Brinkman validity: omega K/nu = eps M^2/lambda^2 (eta = 1); M = sqrt(Pi) Om_T")
for lam in (1.0, 3.0, 6.0, 10.0, 30.0):
    om_star = lam / np.sqrt(P)          # M = lambda
    om_01 = np.sqrt(0.1) * lam / np.sqrt(P)  # omega K/nu = 0.1
    print(f"lambda={lam:5.1f}: M = lambda at Om_T = {om_star:6.2f};  omega K/nu = 0.1 at Om_T = {om_01:6.2f}")
d = np.load(ROOT / "figures" / "data" / "map.npz")
om, kap = d["om"], d["kap"]
reg = d["S1"] > 1.1                      # lambda = 3 panel
OO, KK = np.meshgrid(om, kap)
if reg.any():
    print(f"map lambda=3: amplified region spans Om_T in [{OO[reg].min():.2f}, {OO[reg].max():.2f}], "
          f"kappa >= {KK[reg].min():.1f}; M/lambda there >= {np.sqrt(P) * OO[reg].min() / 3:.2f}")

print("\n== 2. Exact locations")
for lam in (0.0, 30.0):
    r = brentq(lambda o: abs(Ur(lam, o)) - 0.5, 0.5, 30)
    print(f"dither half point lambda={lam:g}: Om_T = {r:.3f}  (M/lambda = {np.sqrt(P) * r / max(lam, 1e-9):.2f})")
f = lambda k: np.sqrt(P) * (2 * k + 3) - 3 * (1 + k / np.sqrt(2.6 * k))
print(f"KapAsym (sqrt(Pi)(2k+3) = 3(1+k/sqrt(2.6k))): kappa = {brentq(f, 1, 100):.2f}")


def smax(lam, k, omax=30.0):
    res = minimize_scalar(lambda lo: -abs(Sr(lam, 10 ** lo, k, 2.6 * k)), bounds=(-1, np.log10(omax)),
                          method="bounded", options={"xatol": 1e-6})
    grid = np.logspace(-1, np.log10(omax), 600)
    return max(-res.fun, max(abs(Sr(lam, o, k, 2.6 * k)) for o in grid))


for lam, omax in ((0.0, 30.0), (3.0, 30.0), (3.0, 3.0 / np.sqrt(P))):
    if smax(lam, 1000.0, omax) < 1.1:
        print(f"lambda={lam:g}, Om_T <= {omax:.1f} (M <= lambda): no amplification above 1.1 for kappa <= 1000 "
              f"(max at kappa=1000: {smax(lam, 1000.0, omax):.3f})")
        continue
    kc = brentq(lambda k: smax(lam, k, omax) - 1.1, 1.0, 1000.0, xtol=1e-3)
    print(f"kappa_crit(|S_w|/S_s = 1.1 for some Om_T <= {omax:.1f}), lambda={lam:g}, gam=2.6k: {kc:.2f}")

print("\n== 3. Liquid (lambda = 0) puller-pusher regime, Om_T <= 30")
grid = np.logspace(-1, np.log10(30), 2000)
for k, g in ((20.0, 50.0), (300.0, 850.0)):
    s = np.abs([Sr(0.0, o, k, g) for o in grid])
    on = brentq(lambda o: abs(Sr(0.0, o, k, g)) - 1.1, 0.1, grid[np.argmax(s > 1.1)]) if (s > 1.1).any() else np.nan
    print(f"kappa={k:g}, gamma={g:g}: max |S_w|/S_s = {s.max():.3f} at Om_T = {grid[s.argmax()]:.2f}; onset(1.1) "
          f"Om_T = {on:.2f}; min depth = {1 / s.max():.3f}; pusher fraction (beta=1) = "
          f"{np.arccos(min(1, 1 / s.max())) / np.pi:.3f}; phase at max = {np.degrees(np.angle(Sr(0.0, grid[s.argmax()], k, g))):.1f} deg")
    sinf = np.sqrt(P) * (2 * k + 3) / (3 * (1 + k / np.sqrt(g)))
    print(f"   high-frequency limit (Sinf) = {sinf:.3f}; at Om_T = 1e3 closed form = {abs(Sr(0.0, 1e3, k, g)):.3f}")
s = np.abs([Sr(1.0, o, 300.0, 850.0) for o in grid])
print(f"lambda=1, kappa=300: |S_w|/S_s at M = lambda (Om_T = {1 / np.sqrt(P):.2f}) = {abs(Sr(1.0, 1 / np.sqrt(P), 300, 850)):.3f}")

print("\n== 4. High-frequency asymptotes (silica)")
for lam in (0.0, 3.0):
    for o in (1e2, 1e3, 1e4):
        Uh = 3j / (np.sqrt(P) * o ** 2 * (1 + 2 * ME) * (1 + KAP / np.sqrt(GAM)))
        Ue = S.harmonic_velocity(lam, o, KAP, GAM, P, ME)
        Sh = np.sqrt(P) * (2 * KAP + 3) * (1 + lam) / ((lam ** 2 + 3 * lam + 3) * (1 + KAP / np.sqrt(GAM)))
        print(f"lambda={lam:g} Om_T={o:7.0f}: |U_exact/U_asym - 1| = {abs(Ue / Uh - 1):.2e};  "
              f"|S_exact/S_asym - 1| = {abs(Sr(lam, o) / Sh - 1):.2e}")

print("\n== 5. Passivity: min Re[6 pi (1 + Gamma + Gamma^2/9)] over lambda in [0,30], Om_T in [0.01, 1e3]")
mn = min((6 * np.pi * (1 + G + G ** 2 / 9)).real for l in np.linspace(0, 30, 61) for o in np.logspace(-2, 3, 200)
         for G in [S.Gamma(l, o, P)])
print(f"min = {mn:.3f} (> 0: positive dissipation)")
print(f"Re Gamma > 0 everywhere: {all(S.Gamma(l, o, P).real > 0 for l in (0, 1, 30) for o in (0.01, 1, 1e3))}")
print(f"Pi with eps = 0.95 (Table I) instead of 1: {1 / (0.95 * 7):.4f} vs 1/7 = {1 / 7:.4f}")
