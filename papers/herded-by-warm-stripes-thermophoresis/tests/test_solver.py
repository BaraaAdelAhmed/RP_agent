"""Solver tests: the classical limits and published results the paper claims to reproduce (Sec. 4.3)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import thermal  # noqa: E402
import solver  # noqa: E402
from flow import blake, blake_pressure  # noqa: E402
from rp_agent.numbers import close  # noqa: E402

NOSLIP = dict(Ct=0.0, Cm=0.0, Cs=1.0, Ch=0.0)


def brenner(H, nmax=4000):
    """Brenner (1961) normal-approach drag factor, summed in log-safe form."""
    a = np.arccosh(H)
    s = 0.0
    for n in range(1, nmax):
        x = (n + 0.5) * a
        if x > 300:
            break
        num = 2 * np.sinh((2 * n + 1) * a) + (2 * n + 1) * np.sinh(2 * a)
        den = 4 * np.sinh(x) ** 2 - (2 * n + 1) ** 2 * np.sinh(a) ** 2
        s += n * (n + 1) / ((2 * n - 1) * (2 * n + 3)) * (num / den - 1)
    return 4.0 / 3.0 * np.sinh(a) * s


def test_axial_translation_theorem():
    """Exterior harmonic about the image point re-expanded about the centre (Appendix A)."""
    rng = np.random.default_rng(0)
    p = rng.normal(size=(6, 3)); p = 0.9 * p / np.linalg.norm(p, axis=1)[:, None]
    x, y, z = p.T; r = np.linalg.norm(p, axis=1); mu = z / r
    H = 1.3
    for m in (0, 1, 2):
        M = thermal.image_matrix(90, m, H)
        for n in (m, m + 5):
            zi = z + 2 * H; ri = np.sqrt(x**2 + y**2 + zi**2)
            lhs = ri ** (-(n + 1)) * thermal.plm(n, m, zi / ri)[n]
            rhs = np.sum(M[:, n][:, None] / (-(-1.0) ** (n + m)) * thermal.plm(90, m, mu)
                         * r ** np.arange(91)[:, None], axis=0)
            close(np.abs(rhs - lhs).max() / np.abs(lhs).max(), 0.0, atol=1e-12, what=f"translation m={m} n={n}")


def test_imposed_field_expansion():
    rng = np.random.default_rng(1)
    p = rng.normal(size=(5, 3)); p = 0.9 * p / np.linalg.norm(p, axis=1)[:, None]
    x, y, z = p.T; r = np.linalg.norm(p, axis=1); mu = z / r; vp = np.arctan2(y, x)
    ka, H, N = 0.7, 1.8, 40
    s = sum(np.cos(m * vp) * np.sum(thermal.imposed_coefficients(N, m, ka, H)[:, None] * thermal.plm(N, m, mu)
                                    * r ** np.arange(N + 1)[:, None], axis=0) for m in range(N + 1))
    close(np.abs(s - np.exp(ka * (1j * x - z - H))).max(), 0.0, atol=1e-13, what="Laplace expansion")


def test_thermal_boundary_conditions():
    """Temperature jump and flux continuity hold on the sphere (direct summation of multipoles and images)."""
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
    close(np.abs(Tg - Tp - Ct * dTr).max(), 0.0, atol=1e-9, what="temperature jump")
    close(np.abs(kap * dTp - dTr).max(), 0.0, atol=1e-8, what="flux continuity")


def test_blake_tensor():
    """Blake's solution vanishes on the wall and satisfies the Stokes equations with its pressure."""
    rng = np.random.default_rng(2)
    y = np.array([[0.3, -0.2, 1.7]])
    xw = np.c_[rng.uniform(-3, 3, 5), rng.uniform(-3, 3, 5), np.zeros(5)]
    close(np.abs(blake(xw, y)).max(), 0.0, atol=1e-15, what="wall velocity")
    x0, h = np.array([0.9, 0.4, 1.1]), 1e-3
    u = lambda x: blake(np.atleast_2d(x), y)[0, 0]
    E = np.eye(3)
    div = sum((u(x0 + h * E[k])[k] - u(x0 - h * E[k])[k]) / (2 * h) for k in range(3))
    lap = sum((u(x0 + h * E[k]) - 2 * u(x0) + u(x0 - h * E[k])) / h**2 for k in range(3))
    gp = np.array([(blake_pressure(np.atleast_2d(x0 + h * E[k]), y)[0, 0]
                    - blake_pressure(np.atleast_2d(x0 - h * E[k]), y)[0, 0]) / (2 * h) for k in range(3)])
    close(np.abs(div).max(), 0.0, atol=1e-6, what="divergence")
    close(np.abs(lap - gp).max(), 0.0, atol=1e-5, what="Laplacian of u equals grad p")


def test_brenner_normal_drag_and_settling():
    """Normal translation of a no-slip sphere: drag and settling mobility equal Brenner's exact series."""
    for H in (1.05, 1.1111111111, 1.5, 3.0):
        a = solver.auxiliary(H, 0.0)
        close(-a["z"]["F"][2] / (6 * np.pi), brenner(H), rtol=2e-6, what=f"Brenner drag H={H}")
        close(solver.settling_mobility(H, 0.0), 1.0 / brenner(H), rtol=2e-6, what=f"settling mobility H={H}")


def test_traction_integrates_to_force():
    """The auxiliary traction at the quadrature nodes integrates to the force of the ring forces."""
    for H in (1.05, 2.0):
        a = solver.auxiliary(H, 0.0)
        t, th, w = a["z"]["t"], a["theta"], a["w"]
        Fz = 2 * np.pi * np.sum(w * (t["r"] * np.cos(th) - t["t"] * np.sin(th)))
        close(Fz, a["z"]["F"][2], rtol=1e-6, what=f"traction integral H={H}")


def test_parallel_far_field_and_reciprocity():
    """Parallel translation and rotation: Faxen's series far away, and the symmetry of the resistance matrix."""
    a = solver.auxiliary(5.0, 0.0)
    fax = 1 / (1 - 9 / 16 / 5 + 1 / 8 / 5**3 - 45 / 256 / 5**4 - 1 / 16 / 5**5)
    close(-a["x"]["F"][0] / (6 * np.pi), fax, rtol=3e-5, what="Faxen parallel drag H=5")
    for H in (1.05, 1.5):
        a = solver.auxiliary(H, solver.COEF["Cm"] * 0.03)
        close(a["x"]["L"][1], a["o"]["F"][0], rtol=1e-4, what=f"reciprocity L(U) = F(Omega) H={H}")


def test_isolated_sphere_brock_with_thermal_stress_slip():
    """Far from the wall the particle follows the local gradient with Brock's factor, for any ka (Sec. 3.1)."""
    for kap, Kn in ((5.7, 0.05), (53.0, 0.03), (1000.0, 0.1)):
        F = solver.brock_factor(kap, Kn)
        ka, H = 0.02, 40.0
        r = solver.mobility(ka, H, kap, Kn, beta=0.0)
        e = np.exp(-ka * H)
        close(r["fx"], -F * e, atol=2e-4 * abs(F) + 1e-6, what=f"isolated f_x kappa={kap}")
        close(r["fz"], F * e, atol=2e-4 * abs(F) + 1e-6, what=f"isolated f_z kappa={kap}")


def test_keh_chang_2006_and_coated_wall_solver():
    """ka -> 0: thermophoresis normal to an isothermal no-slip wall in a uniform gradient. Published values of
    Keh and Chang (2006) and values of the independent Hankel-transform solver of the coated-wall paper."""
    ka = 1e-6
    cases = [(0, 0, 0.9, 0.38584), (0, 0.02, 0.95, 0.24005),
             (0.5, 0.05, 0.8, 0.6703954279445763), (5.7, 0.065, 0.6, 0.9231229669478421)]
    for ks, ct, ab, ref in cases:
        co = dict(Ct=ct, Cm=ct / 2, Cs=1.0, Ch=0.0)
        H = 1 / ab
        U = solver.motion(ka, H, ks, 1.0, beta=0.0, **co)[1].real / np.exp(-ka * H)
        U0 = solver.brock_factor(ks, 1.0, **co) * ka
        close(U / U0, ref, atol=2e-5, what=f"normal thermophoresis k*={ks} Ct*={ct} a/b={ab}")


def test_phase_structure():
    """U_x and Omega_y are proportional to cos(phi), U_z to sin(phi) (mirror symmetry, Sec. 2.3)."""
    for H in (1.25, 3.0):
        r = solver.mobility(0.5, H, 5.7, 0.03)
        close(r["sym"], 0.0, atol=1e-12, what=f"phase structure H={H}")


def test_creep_cell_faxen():
    """C_s -> 0 for the particle: a no-slip sphere far from the wall moves with the creep cell plus the Faxen
    correction a^2/6 lap(u) (Sec. 3.1)."""
    ka, H, beta = 0.05, 30.0, 1.0
    Ux, Uz, Om = solver.motion(ka, H, 1.0, 0.0, beta=beta, thermal_on=False, **NOSLIP)
    kh = ka * H; e = np.exp(-kh); Uw = beta * ka
    close(Ux.imag / Uw, e * ((1 - kh) + ka**2 / 3), rtol=2e-4, what="Faxen x")
    close(Uz.real / Uw, e * (kh - ka**2 / 3), rtol=2e-4, what="Faxen z")


def test_direct_collocation_agrees():
    """The reciprocal-theorem solver and the direct collocation of the full problem agree at moderate gaps."""
    import direct
    r = solver.mobility(0.5, 2.0, 5.7, 0.05)
    d = direct.mobility(0.5, 2.0, 5.7, 0.05)
    for k in ("fx", "fz", "fO"):
        close(r[k], d[k], atol=2e-6, what=f"direct vs reciprocal {k}")


def test_linearity_in_beta():
    """The wall creep enters linearly."""
    f = [solver.mobility(0.3, 1.5, 53.0, 0.03, beta=b)["fx"] for b in (0.0, 1.0, 2.0)]
    close(f[2] - f[1], f[1] - f[0], rtol=1e-9, what="linearity in beta")
