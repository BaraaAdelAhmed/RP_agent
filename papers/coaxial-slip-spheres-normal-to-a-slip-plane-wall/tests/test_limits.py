"""Classical limits and closed-form results the paper claims, checked against its tables."""
import math, sys, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "code"))
from limits import (basset_f, brenner, cox_brenner, point_force, fstar, extensional_rate, slip_len,
                    hankel_B, hankel_D, gegenbauer, g_flux)
from rp_agent.numbers import close


def test_isolated_slip_sphere():
    # D2 = -(3/2) a U f from Eq. (app_own_*) with n = 2 only; F = 4 pi eta D2 -> Basset drag
    for ba in (0.0, 1.0, 10.0):
        a, U, f = 1.0, 1.0, basset_f(ba)
        l = 1.0 / ba if ba else np.inf
        # v_r: -(B a^-3 + D a^-1) = U ; tangential: B(-a^-3 - 6/(ba) a^-4) + D a^-1 = -2U  (eta = 1)
        c = 6.0 / ba if ba else 1e300
        A = np.array([[-1.0, -1.0], [-1.0 - c, 1.0]])
        B, D = np.linalg.solve(A, [U, -2 * U]) if ba else (None, -1.0)
        close(D, -1.5 * f, rtol=1e-12, what=f"D2 for beta a = {ba}")


def test_brenner_exact_column():
    for z, v in [(1.002, 502.21513), (1.005, 202.03304), (1.01, 101.89617), (1.05, 21.58582), (1.1276, 9.25339),
                 (1.5431, 3.03599), (2.3524, 1.83748), (3.7622, 1.41287), (10, 1.12619)]:
        close(brenner(z), v, rtol=0, atol=5.01e-6, what=f"Brenner at z0/a={z}")


def test_cox_brenner_column():
    for z, v in [(1.002, 502.214), (1.005, 202.031), (1.01, 101.892), (1.05, 21.570)]:
        close(cox_brenner(z), v, rtol=1e-5, what=f"Cox-Brenner at z0/a={z}")


def test_point_force_table():
    rows = [((0.025, 0.05), {}, 1.00868, 0.99462), ((0.05, 0.1), {}, 1.01736, 0.98924),
            ((0.1, 0.2), {}, 1.03472, 0.97847), ((0.2, 0.3), {}, 1.12780, 0.99923),
            ((0.05, 0.1), dict(beta1a=1.0, beta2a=1.0), 1.01302, 0.99193),
            ((0.05, 0.1), dict(a2_a1=2.0), 1.01660, 1.02517),
            ((0.05, 0.1), dict(wall="free"), 0.98750, 0.96875), ((0.1, 0.2), dict(wall="free"), 0.97500, 0.93750)]
    for (az, sp), kw, F1, F2 in rows:
        if "beta1a" in kw:  # beta_i a_i/eta = 1 on both spheres; with a2 = a1 the same f
            pass
        f1, f2 = point_force(az, sp, **kw)
        close(f1, F1, rtol=1e-5, what=f"point force F1 {az},{sp},{kw}")
        close(f2, F2, rtol=1e-5, what=f"point force F2 {az},{sp},{kw}")


def test_single_sphere_point_force_coefficients():
    # 9/8 (Lorentz) near a no-slip wall and 3/4 near a free surface, times the Basset factor
    a_h = 1e-4
    F, _ = point_force(a_h, 1e-9)
    close((F - 1) / a_h, 9 / 8, rtol=1e-3, what="Lorentz 9/8")
    F, _ = point_force(a_h, 1e-9, wall="free")
    close((F - 1) / a_h, 3 / 4, rtol=1e-3, what="free surface 3/4")


def test_lubrication_regimes():
    close(fstar(1e-3, 0.0, 0.0), 1.0, rtol=1e-9, what="f* no slip")
    close(fstar(1e-2, 0.0, np.inf), 0.25, rtol=1e-9, what="f* free surface")
    close(fstar(1e-7, 0.1, 0.0), 0.25, rtol=1e-3, what="f* one slipping surface, h << l")


def test_table8_theory_columns():
    d = 1e-3
    for ba, v in [(10.0, 0.2912), (1.0, 0.3370), (0.1, 0.3696), (0.0, 0.3750)]:
        close(fstar(d, slip_len(ba), 0.0) / basset_f(ba), v, rtol=2e-4, what=f"Table 8, beta a = {ba}")
    close(fstar(d, 0.0, 1.0), 0.2527, rtol=2e-4, what="Table 8, slip wall, no-slip sphere")
    for ba, ext, rey in [(10.0, 2.3472, 1.9861), (1.0, 0.8889, 0.4444), (0.1, 0.7627, 0.2706), (0.0, 0.7500, 0.2500)]:
        ls, lw, f = slip_len(ba), 1.0, basset_f(ba)
        rate_ext = (extensional_rate(ls, lw) if np.isfinite(ls) else (1 / lw) / 6 + 1 / 3) / f
        close(rate_ext, ext, rtol=2e-4, what=f"Eq. (20) rate, beta a = {ba}")
        # the Reynolds column of Table 8 is the logarithmic limit of Eq. (19): (a/6)(1/ls + 1/lw)/f
        rey_lim = ((1 / ls if np.isfinite(ls) else 0.0) + 1 / lw) / 6 / f
        close(rey_lim, rey, rtol=2e-4, what=f"Reynolds log limit, beta a = {ba}")
        # at the finite gaps of the table the Reynolds equation still stays far below the collocation rate
        d1, d2 = 1.47e-3, 1e-3
        Fr = lambda dd: fstar(dd, ls, lw) / dd / f
        assert (Fr(d2) - Fr(d1)) / math.log(d1 / d2) < 0.9 * ext


def test_hankel_representations():
    for rho, zeta in [(0.7, -1.3), (2.0, -0.5)]:
        r = math.hypot(rho, zeta); mu = zeta / r
        for n in (2, 3, 4, 6):
            close(hankel_B(n, rho, zeta), r ** (1 - n) * gegenbauer(n, mu), rtol=1e-8, what=f"Eq. (11) n={n}")
            close(hankel_D(n, rho, zeta), r ** (3 - n) * gegenbauer(n, mu), rtol=1e-8, what=f"Eq. (12) n={n}")


def test_reciprocity_tables():
    # Tables 9 and 10 (no slip, f = 1): H12 a2 = H21 a1
    t9 = [(0.02944, 0.05889), (0.56571, 1.13141), (1.87422, 3.74844), (0.00859, 0.01719), (1.71317, 3.42634)]
    for h12, h21 in t9:
        close(2 * h12, h21, atol=2e-5, rtol=0, what="Table 9 reciprocity")
    t10 = [(0.10455, 0.05228), (3.85841, 1.92920), (3.75753, 1.87877)]
    for h12, h21 in t10:
        close(0.5 * h12, h21, atol=2e-5, rtol=0, what="Table 10 reciprocity")
