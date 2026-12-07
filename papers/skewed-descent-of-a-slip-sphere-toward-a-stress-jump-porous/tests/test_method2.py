"""Method II (focus-centred bipolar representation): identity and agreement with the exact bipolar solution."""
import sys, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "code"))
from method2 import coefficients, bipolar_harmonic, bipolar_harmonic_hankel
from bipolar_wall import solve as bipolar_wall
from rp_agent.numbers import close


def test_laguerre_identity():
    for c in (0.5, 2.0):
        for m in (0, 1):
            for n in (m, m + 4):
                for rho, z in ((2.0 * c, -0.5 * c),):
                    close(bipolar_harmonic_hankel(n, m, rho, z, c), bipolar_harmonic(n, m, rho, z, c),
                          rtol=1e-9, what=f"Laguerre-Hankel identity n={n} m={m} c={c}")


def test_method2_slip_sphere_wall():
    d = 0.6
    o = coefficients(1 / d, np.inf, 5.0, wall='noslip', N=24)
    close(o['f_n'] / 0.875, bipolar_wall(d, 5.0)[0], rtol=1e-9, what="method II vs exact bipolar, delta=0.6")
