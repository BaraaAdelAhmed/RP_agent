"""Solver tests: classical limits and published results the paper claims to reproduce."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from solver import solve, reflection_factor, isolated_velocity, REF  # noqa: E402
from rp_agent.numbers import close  # noqa: E402

BARE = dict(d=0.0)


def test_isolated_limit():
    """a/b -> 0 recovers Brock's isolated velocity, Eq. (9) (App. C)."""
    for ks in (0.1, 10, 1000):
        close(solve(0.02, ks=ks, N=16), 1.0, rtol=1e-5, what=f"U/U0 at a/b=0.02, k*={ks}")


def test_isolated_formula():
    close(isolated_velocity(10, 0.2, 0.1), -0.3125, rtol=1e-12, what="Eq. (9) k*=10, Ct*=0.2")


def test_keh_chang_2006():
    """Isothermal no-slip wall, Keh & Chang (2006) Table 1 (five digits)."""
    cases = [(0, 0, 0.9, 0.38584), (10, 0, 0.99, 0.56758), (100, 0.02, 0.99, 1.54030), (0, 0.02, 0.95, 0.24005)]
    for ks, ct, ab, ref in cases:
        u = solve(ab, ks=ks, Ct=ct, Cm=ct / 2, d=0, Ctw=0, Cmw=0, sigma=0)
        close(u, ref, atol=1.5e-5, what=f"Keh-Chang k*={ks} Ct*={ct} a/b={ab}")


def test_chen_keh_1995():
    """Uncoated wall with slip, jump and creep, Chen & Keh (1995) Table 3 (four digits)."""
    cases = [(10, 0.2, 0.99, 1, 0.2584), (10, 0.2, 0.99, 0, 0.3956), (100, 0.02, 0.99, 0, 1.2465),
             (1000, 0.02, 0.99, 1, 0.0785), (1, 0.2, 0.95, 1, 0.5120)]
    for ks, ct, ab, sg, ref in cases:
        u = solve(ab, ks=ks, Ct=ct, Cm=ct / 2, d=0, Ctw=ct, Cmw=ct / 2, sigma=sg)
        close(u, ref, atol=6e-5, what=f"Chen-Keh k*={ks} Ct*={ct} a/b={ab} sigma={sg}")


def test_case_c_no_wall_slip():
    close(solve(0.99, ks=10, d=0, Ctw=0, Cmw=0, sigma=0), 0.2105, atol=6e-5, what="Chen-Keh case C")


def test_highly_conducting_coating_is_uncoated_wall():
    """Limit (i): k_c* -> infinity gives the uncoated wall."""
    close(solve(0.9, kc=1e6), solve(0.9, d=0), rtol=1e-6, what="kc*=1e6 vs uncoated")


def test_thin_coating_is_added_jump():
    """Eq. (14): a thin coating adds d*/kc* to the wall temperature-jump coefficient."""
    for ab in (0.8, 0.95):
        close(solve(ab, d=1e-3, kc=1e-2, Ctw=0.2), solve(ab, d=0, Ctw=0.3), atol=3e-7,
              what=f"thin coating a/b={ab}")


def test_reflection_factor_bounds_and_limits():
    t = np.logspace(-4, 3, 400)
    for kc, d, ctw in [(0.01, 10, 0), (0.1, 1, 0.2), (100, 0.01, 0.5)]:
        ph = reflection_factor(t, kc, d, ctw)
        assert ph.min() >= -1 and ph.max() < 1
    close(reflection_factor(np.array([2.0]), 1.0, 0.7, 0.0)[0], -np.exp(-2.8), rtol=1e-12, what="limit (iv)")


def test_convergence_reference_case():
    """Table 2: converged value at a/b=0.99 is reached by N=48."""
    close(solve(0.99, N=48), solve(0.99, N=128), atol=5e-5, what="N=48 vs 128")


def test_quadrature_refinement():
    close(solve(0.99, refine=2), solve(0.99), atol=1e-8, what="quadrature halving at a/b=0.99")


def test_linear_in_sigma():
    """Wall creep enters linearly (gamma_m): U is linear in sigma."""
    u0, u1, u2 = (solve(0.9, sigma=s) for s in (0.0, 1.0, 2.0))
    close(u2 - u1, u1 - u0, rtol=1e-8, what="linearity in sigma")


def test_thermally_neutral_particle():
    """k*(1 - Ct*) = 1: zero temperature disturbance (R_1 = 0), so the wall's thermal condition has no effect."""
    for Ct in (0.02, 0.2):
        p = dict(ks=1 / (1 - Ct), Ct=Ct, Cm=Ct / 2)
        ref = solve(0.95, **dict(REF, d=0.0, **p))
        for extra in (dict(), dict(d=10.0, kc=0.01), dict(sigma=2.0, d=0.1, kc=1.0)):
            close(solve(0.95, **dict(REF, **p, **extra)), ref, rtol=1e-10, what=f"neutral particle Ct={Ct} {extra}")


def test_far_field_reflections():
    """Far from the wall the solver agrees with one reflection (code/reflections.py, derived independently) to
    O((a/b)^5): thermal reflection with Phi exact, source-dipole reflection by a slipping wall, wall creep."""
    from reflections import reflections
    for kw in (dict(d=0.0), dict(), dict(ks=0.1), dict(kc=1.5, d=10.0), dict(ks=100.0, Ct=0.02, Cm=0.01)):
        p = dict(REF, **kw)
        for ab in (0.05, 0.1):
            assert abs(solve(ab, **p) - reflections(ab, **p)) < 10 * ab ** 5, (kw, ab)
