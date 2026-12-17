"""Pipeline step 5: the errors achieved in the solver tests (Sec. 4.3 and Appendix B), recorded as numbers.

tests/test_solver.py asserts tolerances; this script evaluates the same comparisons and records the largest error
actually found in each, so that the text quotes measured values and not the test thresholds.
"""
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    __import__("os").environ.setdefault(_v, "1")
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "tests"))
import numpy as np
import thermal
import solver
import direct
from test_solver import brenner, NOSLIP
from rp_agent.numbers import record

E = "{:.0e}"


def up(x):
    """Round an error up to one significant figure, so the quoted bound is never smaller than the error."""
    if x <= 0:
        return 1e-16
    p = np.floor(np.log10(x))
    return np.ceil(x / 10 ** p - 1e-9) * 10 ** p


# temperature: jump and flux conditions on the sphere
ka, H, kap, Ct = 0.8, 1.4, 5.0, 0.1
th = np.linspace(0.2, 3.0, 5); ph = 0.7
def T(rr):
    P = np.c_[rr * np.sin(th) * np.cos(ph), rr * np.sin(th) * np.sin(ph), rr * np.cos(th)]
    return thermal.gas_temperature(P, ka, H, kap, Ct, N=60, mmax=12, phi=0.4)
h = 1e-5
Tg, dTr = T(1.0), (T(1 + h) - T(1 - h)) / (2 * h)
Tp = dTp = 0.0
for m in range(13):
    al, b = thermal.solve_mode(m, ka, H, kap, Ct, 60)
    a = thermal.particle_coefficients(al, b, kap); a[0] = al[0] + b[0] + Ct * b[0]
    P = thermal.plm(60, m, np.cos(th))
    Tp = Tp + np.cos(m * ph) * np.sum(a[:, None] * P, axis=0)
    dTp = dTp + np.cos(m * ph) * np.sum((np.arange(61) * a)[:, None] * P, axis=0)
Tp, dTp = np.imag(np.exp(0.4j) * Tp), np.imag(np.exp(0.4j) * dTp)
errT = max(np.abs(Tg - Tp - Ct * dTr).max(), np.abs(kap * dTp - dTr).max())
record("ChkThermal", up(errT), fmt=E, desc="largest residual of the temperature jump and flux conditions")

# Brenner (1961): normal drag and settling mobility of a no-slip sphere
errB = 0.0
for Hb in (1.05, 1.1111111111, 1.5, 3.0):
    a = solver.auxiliary(Hb, 0.0)
    B = brenner(Hb)
    errB = max(errB, abs(-a["z"]["F"][2] / (6 * np.pi) / B - 1), abs(solver.settling_mobility(Hb, 0.0) * B - 1))
record("ChkBrenner", up(errB), fmt=E, desc="largest relative error against Brenner's series, H = 1.05 to 3")
a = solver.auxiliary(1.1111111111, 0.0)
record("ChkBrennerEleven", up(abs(-a["z"]["F"][2] / (6 * np.pi) / brenner(1.1111111111) - 1)), fmt=E,
       desc="relative drag error against Brenner's series at H = 1.11, production rule")

# Faxen's series for parallel translation, H = 5
a = solver.auxiliary(5.0, 0.0)
fax = 1 / (1 - 9 / 16 / 5 + 1 / 8 / 5**3 - 45 / 256 / 5**4 - 1 / 16 / 5**5)
record("ChkFaxen", up(abs(-a["x"]["F"][0] / (6 * np.pi) / fax - 1)), fmt=E,
       desc="relative error of the parallel drag against Faxen's series at H = 5")

# symmetry of the resistance matrix
errR = max(abs(solver.auxiliary(Hr, solver.COEF["Cm"] * 0.03)["x"]["L"][1]
               / solver.auxiliary(Hr, solver.COEF["Cm"] * 0.03)["o"]["F"][0] - 1) for Hr in (1.05, 1.5))
record("ChkRecip", up(errR), fmt=E, desc="relative asymmetry of the resistance matrix, H = 1.05 and 1.5")

# traction integrates to the force
errF = 0.0
for Ht in (1.05, 1.1111111111, 2.0):
    a = solver.auxiliary(Ht, 0.0)
    t, tt, w = a["z"]["t"], a["theta"], a["w"]
    Fz = 2 * np.pi * np.sum(w * (t["r"] * np.cos(tt) - t["t"] * np.sin(tt)))
    errF = max(errF, abs(Fz / a["z"]["F"][2] - 1))
record("ChkTraction", up(errF), fmt=E, desc="relative error of the traction integral against the ring forces")

# Keh and Chang (2006) and the Hankel-transform solver, ka -> 0
errK = 0.0
for ks, ct, ab, ref in [(0, 0, 0.9, 0.38584), (0, 0.02, 0.95, 0.24005),
                        (0.5, 0.05, 0.8, 0.6703954279445763), (5.7, 0.065, 0.6, 0.9231229669478421)]:
    co = dict(Ct=ct, Cm=ct / 2, Cs=1.0, Ch=0.0)
    U = solver.motion(1e-6, 1 / ab, ks, 1.0, beta=0.0, **co)[1].real / np.exp(-1e-6 / ab)
    errK = max(errK, abs(U / (solver.brock_factor(ks, 1.0, **co) * 1e-6) - ref))
record("ChkKeh", up(errK), fmt=E, desc="largest difference from Keh and Chang (2006) and the Hankel solver")

# creep cell with Faxen's correction
kac, Hc = 0.05, 30.0
Ux, Uz, _ = solver.motion(kac, Hc, 1.0, 0.0, beta=1.0, thermal_on=False, **NOSLIP)
kh = kac * Hc; e = np.exp(-kh)
errC = max(abs(Ux.imag / kac / (e * ((1 - kh) + kac**2 / 3)) - 1), abs(Uz.real / kac / (e * (kh - kac**2 / 3)) - 1))
record("ChkCreep", up(errC), fmt=E, desc="relative error against Faxen's law for the creep cell")

# linearity in beta
f = [solver.mobility(0.3, 1.5, 53.0, 0.03, beta=b)["fx"] for b in (0.0, 1.0, 2.0)]
record("ChkLinear", up(abs((f[2] - f[1]) / (f[1] - f[0]) - 1)), fmt=E, desc="relative departure from linearity in beta")

# direct collocation against the reciprocal theorem
errD = 0.0
for Hd in (1.5, 3.0):
    r = solver.mobility(0.5, Hd, 5.7, 0.05)
    d = direct.mobility(0.5, Hd, 5.7, 0.05)
    errD = max(errD, max(abs(r[k] - d[k]) for k in ("fx", "fz", "fO")))
record("ChkDirect", up(errD), fmt=E, desc="largest difference between direct collocation and the reciprocal theorem")

# refinement of the auxiliary problems at the smallest gap of the rule (48, 64, 0.8)
Hs = 1.11
base = solver.auxiliary(Hs, 0.0, cache=False)
fine = solver.auxiliary(Hs, 0.0, Nr=64, K=96, cache=False)
record("ChkRefineRes", up(max(fine[q]["residual"] for q in "zxo")), fmt=E,
       desc="collocation residual with 64 rings of 96 points at H = 1.11")
dF = max(np.abs(np.r_[fine[q]["F"], fine[q]["L"]] - np.r_[base[q]["F"], base[q]["L"]]).max()
         / np.abs(np.r_[base[q]["F"], base[q]["L"]]).max() for q in "zxo")
record("ChkRefineForce", up(dF), fmt=E, desc="relative change of force and torque on refining to 64 rings of 96 points")
print("solver checks recorded")
