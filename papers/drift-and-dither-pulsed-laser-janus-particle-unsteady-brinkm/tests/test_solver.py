"""Solver tests: classical limits, boundary conditions and independent force/stresslet checks."""
import sys
from pathlib import Path

import numpy as np
from scipy.special import eval_legendre, spherical_jn

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import solver as S  # noqa: E402
from rp_agent.numbers import close  # noqa: E402


def test_cap_flux_coefficients():
    """Corrected closed form of q_n (the proposal's q_2k was twice too large) against quadrature."""
    for n in range(0, 14):
        assert abs(S.q_closed(n) - S.q_coeff(n)) < 1e-12, (n, S.q_closed(n), S.q_coeff(n))
    close(S.q_closed(2), 5 / 16, rtol=1e-14, what="q2")
    close(S.q_closed(4), -3 / 32, rtol=1e-14, what="q4")
    close(S.q_closed(6), 13 / 256, rtol=1e-14, what="q6")


def test_thermal_interface_conditions():
    """Continuity of temperature and the flux jump kappa dTp/dr - dTe/dr = q_n P_n at r = 1 (oscillating)."""
    import mpmath as mp      # independent reference implementation of the spherical Bessel/Hankel functions
    mp.mp.dps = 60          # J + iY cancels to e^{-Im z}: extra digits needed at Omega = 60
    jm = lambda n, z: mp.besselj(n + 0.5, z) * mp.sqrt(mp.pi / (2 * z))
    hm = lambda n, z: mp.hankel1(n + 0.5, z) * mp.sqrt(mp.pi / (2 * z))
    for n in (1, 2, 4):
        for OmT, kap, gam in [(0.7, 2.2, 6.0), (5.0, 0.2, 1.0), (20.0, 50.0, 300.0), (60.0, 2.3, 6.1)]:
            c = S.surface_temp(n, OmT, kap, gam)
            se, sp = S.wavenumbers(OmT, gam)
            A, B = c / jm(n, sp), c / hm(n, se)
            jump = complex(kap * A * sp * mp.diff(lambda x: jm(n, x), sp) - B * se * mp.diff(lambda x: hm(n, x), se))
            close(jump, S.q_closed(n), rtol=1e-8, what=f"flux jump n={n} Om={OmT}")
            h = 1e-6     # field functions continuous across r = 1 and consistent with c_n
            close(S.theta_e(1.0, 0.7, OmT, kap, gam, N=8), S.theta_p(1.0, 0.7, OmT, kap, gam, N=8), rtol=1e-10,
                  what="T continuity (fields)")


def test_thermal_large_frequency_asymptote():
    """Thin thermal layers (Omega >> 1): c_n -> q_n / (-i sig_e (1 + kap sqrt(1/gam))) (plane-wave limit)."""
    for n, kap, gam in [(1, 2.3, 6.1), (2, 20.0, 50.0), (4, 0.2, 1.0)]:
        OmT = 4000.0
        se, sp = S.wavenumbers(OmT, gam)
        close(S.surface_temp(n, OmT, kap, gam), S.q_closed(n) / (-1j * se - 1j * kap * sp), rtol=5e-3,
              what=f"high-frequency n={n}")


def test_low_frequency_thermal_limit():
    for n in (1, 2, 4):
        for kap in (0.2, 2.2, 30.0):
            close(S.surface_temp(n, 1e-4, kap, 5.0), S.surface_temp(n, 0.0, kap, 5.0), rtol=1e-3,
                  what=f"c_{n}(Om->0) kap={kap}")


def _traction_force(G, E, F):
    """Independent F_z by quadrature of the mode-1 traction (pressure from the potential part)."""
    g, dg, d2g = S.g_fun(1, G, 1.0)
    f, df, d2f = E + F * g, -E + F * dg, 2 * E + F * d2g
    th, w = np.polynomial.legendre.leggauss(30)
    mu, s = th, np.sqrt(1 - th ** 2)
    p = -G ** 2 * E * mu                       # p = -G^2 phi, phi = E cos(th)/r^2
    srr = -p + 2 * (-2 * mu) * (df - 2 * f)
    srt = (d2f - 2 * df + 2 * f) * s
    return 2 * np.pi * np.sum(w * (srr * mu - srt * s))


def test_rigid_sphere_drag_limits():
    """No slip: Stokes -6 pi, steady Brinkman -6 pi (1 + lam + lam^2/9) (Brinkman; Feng et al.), oscillating
    Stokes sphere with Basset and added mass (Landau-Lifshitz; El-Sapa et al. 2026 rigid limit in frequency form)."""
    for lam in (1e-3, 0.5, 3.0, 20.0):
        E, F = S.mode_coeffs(1, complex(lam), 0.0, U=1.0)
        close(_traction_force(complex(lam), E, F), -6 * np.pi * (1 + lam + lam ** 2 / 9), rtol=1e-8,
              what=f"Brinkman drag lam={lam}")
    for M in (0.3, 2.0, 15.0):
        G = S.Gamma(0.0, M, 1.0)
        E, F = S.mode_coeffs(1, G, 0.0, U=1.0)
        delta_inv = M / np.sqrt(2)
        # Landau & Lifshitz, time factor e^{-iwt}: F = -6 pi U (1 + a/delta) + 6 pi i U (a/delta + 2 a^2/(9 delta^2))
        landau = -6 * np.pi * (1 + delta_inv) + 1j * 6 * np.pi * (delta_inv + 2 * delta_inv ** 2 / 9)
        close(_traction_force(G, E, F), -6 * np.pi * (1 + G + G ** 2 / 9), rtol=1e-10, what="closed form")
        close(-6 * np.pi * (1 + G + G ** 2 / 9), landau, rtol=1e-10, what=f"Landau M={M}")


def test_force_with_slip_closed_form():
    for lam, OmT, P in [(1e-3, 0.0, 7.0), (2.0, 0.0, 7.0), (1.0, 1.5, 7.0), (0.0, 3.0, 7.0), (8.0, 0.4, 2.0)]:
        G = S.Gamma(lam, OmT, P) if OmT > 0 else complex(lam)
        for U, c1 in [(0.3, 1.0), (0.0, 1.0), (1.0, 0.0), (0.2 - 0.1j, 0.4 + 0.3j)]:
            E, F = S.mode_coeffs(1, G, c1, U=U)
            close(_traction_force(G, E, F), S.force_closed(G, U, c1), rtol=1e-9, what="slip force")


def test_stokes_drift_anderson():
    """lam = 0, steady: U = -<v_s> (surface average of the slip), Anderson's theorem."""
    for kap in (0.0, 1.0, 2.2, 40.0):
        th, w = np.polynomial.legendre.leggauss(60)
        vth = sum(S.surface_temp(n, 0.0, kap, 1.0) * np.sqrt(1 - th ** 2) * n *
                  (eval_legendre(n - 1, th) - th * eval_legendre(n, th)) / (1 - th ** 2)
                  for n in range(1, 30) if S.q_closed(n) != 0)
        U = 0.5 * np.sum(w * vth * np.sqrt(1 - th ** 2))     # (1/2) int v_theta sin^2 dth = (1/2) int v_theta sin dmu
        close(S.drift(0.0, kap), U, rtol=1e-10, what=f"Anderson kap={kap}")
        close(S.drift(0.0, kap), 1 / (3 * (kap + 2)), rtol=1e-14, what="Stokes value")


def test_squirmer_brinkman_speed():
    """Nganguia & Pak (2018): U = 6(1+lam) B1/(9 + 9 lam + lam^2) with B1 = c1 (tangential squirmer)."""
    for lam in (0.0, 0.5, 3.0, 25.0):
        for kap in (0.2, 2.2):
            B1 = S.surface_temp(1, 0.0, kap, 1.0)
            close(S.drift(lam, kap), 6 * (1 + lam) * B1 / (9 + 9 * lam + lam ** 2), rtol=1e-13, what="NP2018")
            close(S.harmonic_velocity(lam, 0.0, kap, 1.0, 7.0, 2.0).real, S.drift(lam, kap), rtol=1e-12,
                  what="steady harmonic")


def test_low_frequency_dither():
    for lam, kap in [(0.0, 2.2), (2.0, 0.2), (10.0, 20.0)]:
        close(S.harmonic_velocity(lam, 1e-4, kap, 6.0, 7.0, 2.0), S.drift(lam, kap), rtol=2e-3, what="dither Om->0")


def test_stresslet_stokes_far_field():
    """lam -> 0: surface (Batchelor) stresslet equals the far-field one, S = 8 pi c2 = (8 pi/3) B2."""
    for kap in (0.2, 2.2, 20.0):
        c2 = S.surface_temp(2, 0.0, kap, 1.0)
        close(S.stresslet_closed(1e-4, 0.0, kap, 1.0, 7.0).real, 8 * np.pi * c2, rtol=2e-4, what=f"S Stokes kap={kap}")


def test_stokes_branch_velocity_continuity():
    """The exact Stokes basis (Gamma = 0) and the Brinkman basis at small Gamma give the same surface-adjacent flow."""
    r, th = np.array([1.0, 1.5, 3.0]), np.array([0.4, 1.2, 2.5])
    v0 = S.velocity_field(r, th, 0.0, 0.0, 2.2, 6.0, 7.0, 2.0, N=12)
    v1 = S.velocity_field(r, th, 1e-4, 0.0, 2.2, 6.0, 7.0, 2.0, N=12)
    for a, b in zip(v0, v1):
        assert np.max(np.abs(a - b)) < 2e-3 * np.max(np.abs(a)), (a, b)


def test_boundary_conditions_of_flow():
    """At r = 1: v_r = U cos(th), v_th = -U sin(th) - dTheta/dth (lab frame, slip), harmonic case."""
    lam, OmT, kap, gam, P, me = 2.0, 1.3, 2.2, 6.0, 7.0, 2.0
    N = 14
    U = S.harmonic_velocity(lam, OmT, kap, gam, P, me)
    th = np.array([0.3, 1.0, 1.9, 2.8])
    vr, vt = S.velocity_field(np.ones_like(th), th, lam, OmT, kap, gam, P, me, N=N, U=U)
    for k in range(len(th)):
        close(vr[k], U * np.cos(th[k]), rtol=1e-10, what="no penetration")
    h = 1e-6
    T = lambda t: S.theta_e(1.0, t, OmT, kap, gam, N=N)
    dT = (T(th + h) - T(th - h)) / (2 * h)
    for k in range(len(th)):
        close(vt[k], -U * np.sin(th[k]) - dT[k], rtol=1e-6, what="slip")


def test_stresslet_closed_form_vs_quadrature():
    """Closed form S = (8 pi/3) c2 (G^2+3G+3)/(1+G) against the Batchelor surface integral evaluated by quadrature."""
    for lam, OmT in [(0.5, 0.0), (1.0, 2.0), (0.0, 5.0), (3.0, 10.0), (20.0, 30.0)]:
        G = S.Gamma(lam, OmT, 1 / 7) if OmT > 0 else complex(lam)
        c2 = S.surface_temp(2, OmT, 2.3, 6.1)
        close(S.stresslet_from_c2(G, c2), S.stresslet_quadrature(G, c2), rtol=1e-11, what=f"S lam={lam} Om={OmT}")


def test_high_frequency_asymptotes():
    """M >> lambda: U_w -> 3i/(sqrt(P) Om^2 (1+2 m*eps)(1+kap/sqrt(gam))) (90 deg lag, Omega^-2) and
    S_w/S_s -> sqrt(P)(2kap+3)(1+lam)/((lam^2+3lam+3)(1+kap/sqrt(gam))) (Sec. III C)."""
    P, me, om = 1 / 7, 2.1, 2.0e4
    for k, g, l in [(2.3, 6.1, 0.0), (300.0, 850.0, 0.0), (20.0, 50.0, 1.0), (0.2, 1.0, 3.0)]:
        Upred = 3j / (np.sqrt(P) * om ** 2 * (1 + 2 * me) * (1 + k / np.sqrt(g)))
        close(S.harmonic_velocity(l, om, k, g, P, me), Upred, rtol=2e-3, what=f"U asymptote kap={k}")
        Spred = np.sqrt(P) * (2 * k + 3) * (1 + l) / ((l * l + 3 * l + 3) * (1 + k / np.sqrt(g)))
        r = S.stresslet_closed(l, om, k, g, P) / S.stresslet_closed(l, 0.0, k, g, P)
        close(r, Spred, rtol=5e-3, what=f"S asymptote kap={k} lam={l}")
