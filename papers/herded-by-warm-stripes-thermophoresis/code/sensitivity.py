"""Sensitivity checks of the point model. (i) Trap height above a heater whose temperature is a square wave of period 2 pi/k imposed a depth
delta below the gas-side surface of a substrate much more conducting than the gas.  The wall harmonic n (odd) has
amplitude 4A e^{-n k delta}/(pi n); every harmonic drives a creep cell and a thermophoretic drift of the same form as
the fundamental, so that above the line kx = 0 the lateral velocity of a point particle is
    (4/pi) sum_n e^{-n(Z+D)} [beta(1 - nZ) - F],   D = k delta,
and its zero Z_c obeys  Z_c = (1 - F/beta) tanh(Z_c + D),  which tends to the sinusoidal value 1 - F/beta as D grows
and to the wall as D -> 0.  (ii) Sensitivity of the Brock factor F to the thermal stress coefficient C_h."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import brentq
import solver
from rp_agent.numbers import record

KN = 0.03
DS = {"Fifth": 0.2, "Half": 0.5, "One": 1.0}


def z_trap(F, D, beta=1.0):
    c = 1.0 - F / beta
    return brentq(lambda Z: Z - c * np.tanh(Z + D), 1e-9, 10.0)


def series_check(F, D, Z, nmax=20001):
    n = np.arange(1, nmax, 2)
    return (4 / np.pi) * np.sum(np.exp(-n * (Z + D)) * ((1 - n * Z) - F))


for name, kap in (("Low", 0.5), ("PSL", 5.7), ("Silica", 53.0)):
    F = solver.brock_factor(kap, KN)
    for tag, D in DS.items():
        Z = z_trap(F, D)
        assert abs(series_check(F, D, Z)) < 1e-10           # closed form against the harmonic sum
        record(f"Sq{name}{tag}", Z, fmt="{:.2f}", desc=f"square-wave trap height kh, kappa={kap}, k delta={D}")
        record(f"SqRatio{name}{tag}", Z / (1 - F), fmt="{:.2f}", desc=f"square-wave / sine trap height, kappa={kap}, k delta={D}")
    record(f"SqSine{name}", 1 - F, fmt="{:.2f}", desc=f"sinusoidal point trap height, kappa={kap}")
for tag, D in DS.items():
    record(f"SqD{tag}", D, fmt="{:.1f}", desc="k delta of the buried square wave")

# ---------------------------------------------------------------- sensitivity of F to the thermal stress coefficient
from scipy.optimize import brentq as _bq
for tag, Ch in (("Zero", 0.0), ("Half", 1.5), ("High", 4.5)):
    record(f"FPSLCh{tag}", solver.brock_factor(5.7, KN, Ch=Ch), fmt="{:.2f}", desc=f"F, PSL, Kn = 0.03, C_h = {Ch}")
    record(f"FSilicaCh{tag}", solver.brock_factor(53.0, KN, Ch=Ch), fmt="{:.3f}", desc=f"F, silica, Kn = 0.03, C_h = {Ch}")
    record(f"ChVal{tag}", Ch, fmt="{:.1f}", desc="thermal stress coefficient of the sensitivity check")
record("KappaFzero", _bq(lambda k: solver.brock_factor(k, KN), 1.0, 1e5), fmt="{:.0f}", desc="kappa with F = 0, C_h = 3, Kn = 0.03")
record("KappaFzeroChHigh", _bq(lambda k: solver.brock_factor(k, KN, Ch=4.5), 1.0, 1e5), fmt="{:.0f}", desc="kappa with F = 0, C_h = 4.5, Kn = 0.03")
