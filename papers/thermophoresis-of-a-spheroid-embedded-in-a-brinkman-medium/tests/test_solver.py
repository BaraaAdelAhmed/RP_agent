"""Solver tests: classical limits and internal consistency checks claimed in the paper."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from solver import solve, direct_force  # noqa: E402
from rp_agent.numbers import close  # noqa: E402


def brock(k, Ct, Cm):
    """Isolated sphere in a clear gas (alpha = 0): Brock's thermophoretic force divided by the slip-sphere drag."""
    return 2 * (1 + k * Ct) / ((1 + 2 * Cm) * (2 + k + 2 * k * Ct))


def test_brock_sphere():
    for k, Ct, Cm in [(0, 0, 0), (0.1, 0.1, 0.1), (10, 0.2, 0.1), (1, 0, 0.3), (100, 0.02, 0.01)]:
        close(solve(1.0, 0.0, k, Ct, Cm, N=6), brock(k, Ct, Cm), rtol=1e-10, what=f"Brock k={k} Ct={Ct} Cm={Cm}")


def test_brinkman_sphere_insulating_creep():
    """Insulating sphere, pure thermal creep: U* = 9(1+alpha)/(alpha^2 + 9 alpha + 9) (Sec. 3.3)."""
    for al in (0.1, 1.0, 3.0, 20.0):
        close(solve(1.0, al, N=6), 9 * (1 + al) / (al ** 2 + 9 * al + 9), rtol=1e-10, what=f"alpha={al}")


def test_shape_invariance_clear_gas():
    """alpha = 0, k = 0, Ct = Cm = 0: U* = 1 for every shape (Morrison-type invariance)."""
    for chi in (0.7, 0.85, 1.2, 1.4):
        close(solve(chi, 0.0, N=16), 1.0, rtol=1e-6, what=f"invariance chi={chi}")


def test_shape_invariance_broken_in_brinkman():
    """The same particle in a Brinkman medium: U* depends on chi (the paper's main result)."""
    u = [solve(chi, 2.0, N=16) for chi in (0.8, 1.0, 1.25)]
    assert u[0] > u[1] + 0.02 and u[1] > u[2] + 0.02, u


def test_force_formula_direct_integration():
    """F = alpha^2 (U V_p + 2 pi A_2) agrees with the integrated traction on the exact spheroid."""
    for chi, al, kw in [(0.7, 2.0, {}), (1.4, 5.0, dict(k=0.5, Ct=0.1, Cm=0.2)), (1.3, 0.5, dict(k=2, Cm=0.1))]:
        N = 16
        d = solve(chi, al, N=N, full=True, **kw)
        F = direct_force(chi, al, d["coef"], N)
        close(F / abs(d["FU"]), 0.0, atol=2e-6, what=f"net force chi={chi} alpha={al}")


def test_collocation_convergence():
    """Working truncation N = 32 is converged to 1e-5 over the plotted range 0.6 <= chi <= 1.6."""
    for chi in (0.6, 1.6):
        a, b = solve(chi, 2.0, k=0.5, Ct=0.1, Cm=0.1, Ch=0.1, N=32), solve(chi, 2.0, k=0.5, Ct=0.1, Cm=0.1, Ch=0.1, N=40)
        close(a, b, rtol=1e-5, what=f"N=32 vs 40, chi={chi}")


def lamb_added_mass(chi):
    """Added mass (in units of rho b^3) of a spheroid, polar semi-axis 1, equatorial chi, moving along its axis."""
    from solver import volume
    if abs(chi - 1) < 1e-12:
        a0 = 2 / 3
    elif chi < 1:
        e = np.sqrt(1 - chi ** 2)
        a0 = 2 * (1 - e ** 2) / e ** 3 * (0.5 * np.log((1 + e) / (1 - e)) - e)
    else:
        e = np.sqrt(1 - 1 / chi ** 2)
        a0 = 2 / e ** 2 * (1 - np.sqrt(1 - e ** 2) / e * np.arcsin(e))
    return a0 / (2 - a0) * volume(chi)


def test_added_mass_law():
    """Insulating creep-only particle: U* = 1 + alpha^2 M / F_U with M Lamb's added mass (Sec. 3.3)."""
    for chi in (0.6, 0.8, 1.0, 1.25, 1.6):
        for al in (0.5, 2.0, 10.0):
            d = solve(chi, al, N=40, full=True)
            close(d["U"], 1 + al ** 2 * lamb_added_mass(chi) / d["FU"], rtol=2e-6, what=f"added mass chi={chi} a={al}")


def test_first_order_closed_form():
    """U*_1 = -36 alpha^2 (2 alpha + 3) / (5 (alpha^2 + 9 alpha + 9)^2) for the creep-only particle (Eq. U1hook)."""
    for al in (0.5, 2.0, 10.0):
        h = 0.01
        fd = (solve(1 + h, al, N=24) - solve(1 - h, al, N=24)) / (2 * h)
        close(fd, -36 * al ** 2 * (2 * al + 3) / (5 * (al ** 2 + 9 * al + 9) ** 2), rtol=2e-4, what=f"U1 a={al}")
