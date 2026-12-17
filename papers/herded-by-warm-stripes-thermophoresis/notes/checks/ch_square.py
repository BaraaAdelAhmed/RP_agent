"""Referee checks: (i) sensitivity of the Brock factor to C_h; (ii) trap height of a point particle above a
square-wave heater (odd harmonics, wall amplitude 4A/(pi n)) against the sinusoidal heater."""
import json
import numpy as np
from scipy.optimize import brentq
import solver
out = {}
for Kn in (0.01, 0.03, 0.1):
    for Ch in (0.0, 1.5, 3.0, 4.5):
        F = lambda k: solver.brock_factor(k, Kn, Ch=Ch)
        try:
            k0 = brentq(F, 0.1, 1e5)
        except ValueError:
            k0 = None
        out[f"kappa_F0_Kn{Kn}_Ch{Ch}"] = k0
        out[f"F_PSL_Kn{Kn}_Ch{Ch}"] = F(5.7)
        out[f"F_silica_Kn{Kn}_Ch{Ch}"] = F(53.0)
# square-wave part: see code/square_wave.py (closed form Z = (1 - F) tanh(Z + D), checked against the harmonic sum)
print(json.dumps(out, indent=1))
json.dump(out, open("../notes/checks/ch_square_out.json", "w"), indent=1)
