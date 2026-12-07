"""Method I (Lamb + Fourier reflection + collocation) and the bipolar wall check: limits, symmetry, consistency."""
import sys, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "code"))
from method1 import coefficients, Drop
from bipolar_wall import solve as bipolar_wall
from rp_agent.numbers import close


def brenner(delta):
    """Brenner (1961) exact series, rigid sphere normal to a rigid wall; delta = a/h."""
    a = np.arccosh(1 / delta)
    s = 0.0
    for n in range(1, int(300 / a) + 2):
        k = n * (n + 1) / ((2 * n - 1) * (2 * n + 3))
        s += k * ((2 * np.sinh((2 * n + 1) * a) + (2 * n + 1) * np.sinh(2 * a))
                  / (4 * np.sinh((n + .5) * a) ** 2 - (2 * n + 1) ** 2 * np.sinh(a) ** 2) - 1)
    return 4 / 3 * np.sinh(a) * s


def test_unbounded_limits():
    # far plane: Basset slip sphere, Hadamard-Rybczynski drop, bubble -> ratio to own unbounded drag = 1
    far = dict(alpha=1e-8, eta_t=1.0, sigma=0.0, N=6)
    o = coefficients(200.0, np.inf, 5.0, **far)
    close(o['f_n'], 0.875, rtol=1e-4, what="Basset drag, beta*=5")
    o = coefficients(200.0, 1.0, np.inf, **far)
    close(o['f_n'], 5 / 6, rtol=1e-4, what="Hadamard-Rybczynski, kappa=1")
    o = coefficients(200.0, 1e-8, np.inf, **far)
    close(o['f_n'], 2 / 3, rtol=1e-4, what="bubble")


def test_brenner_normal_rigid_wall():
    for d in (0.2, 0.4, 0.6):
        o = coefficients(1 / d, np.inf, np.inf, wall='noslip', N=28)
        close(o['f_n'], brenner(d), rtol=1e-7, what=f"Brenner, delta={d}")


def test_bipolar_reproduces_brenner():
    for d in (0.2, 0.6, 0.9):
        close(bipolar_wall(d, np.inf)[0], brenner(d), rtol=1e-10, what=f"bipolar no-slip, delta={d}")


def test_slip_sphere_normal_wall_two_methods():
    # slip sphere beta*=5 near a rigid wall: method I vs independent bipolar solution
    for d in (0.2, 0.4, 0.6):
        f1 = coefficients(1 / d, np.inf, 5.0, wall='noslip', N=28)['f_n']
        close(f1, bipolar_wall(d, 5.0)[0] * 0.875, rtol=1e-6, what=f"slip sphere two methods, delta={d}")


def test_faxen_parallel_far_field_and_reciprocity():
    h = 10.0
    o = coefficients(h, np.inf, np.inf, wall='noslip', N=20)
    d = 1 / h
    close(o['f_tt'], 1 / (1 - 9 / 16 * d + d**3 / 8 - 45 / 256 * d**4 - d**5 / 16), rtol=2e-6, what="Faxen f_tt")
    close(o['g_rr'], 1 / (1 - 5 / 16 * d**3 + 15 / 256 * d**6), rtol=2e-6, what="far-field g_rr")
    close(o['f_tr'], 4 / 3 * o['g_rt'], rtol=1e-8, what="reciprocity f_tr = (4/3) g_rt")


def test_reciprocity_brinkman_slip():
    o = coefficients(3.0, np.inf, 10.0, alpha=10.0, eta_t=1.0, sigma=0.3, N=20)
    close(o['f_tr'], 4 / 3 * o['g_rt'], rtol=1e-7, what="reciprocity, Brinkman + slip")


def test_drop_is_torque_free():
    o = coefficients(2.0, 1.0, 10.0, alpha=10.0, eta_t=1.0, sigma=0.3, N=16)
    close(o['torque'], 0.0, atol=1e-10, what="torque on a fluid drop")


def test_small_slip_reciprocal_theorem():
    # d f / d(1/beta*) at beta*->inf equals -int |t_t|^2 dS / (6 pi) (Lorentz reciprocal theorem)
    h = 5.0
    d = Drop(h, np.inf, np.inf, wall='noslip', N=24)
    c = d.solve(0, U=(0, 0, 1))
    mu_g, w_g = np.polynomial.legendre.leggauss(60)
    th = np.arccos(mu_g)
    n = np.stack([np.sin(th), 0 * th, np.cos(th)])
    et = np.stack([np.cos(th), 0 * th, -np.sin(th)])
    Ue, Ge, Pe = d._fields(n, 0, 'ext')
    tt = np.einsum('pi,ip->p', d._traction(Ge, Pe, n, 1.0) @ c, et)
    pred = -2 * np.pi * np.sum(w_g * tt**2) / (6 * np.pi)
    f0 = -d.loads(0, c)[0][2] / (6 * np.pi)
    lam = 1e-4
    d2 = Drop(h, np.inf, 1 / lam, wall='noslip', N=24)
    f = -d2.loads(0, d2.solve(0, U=(0, 0, 1)))[0][2] / (6 * np.pi)
    close((f - f0) / lam, pred, rtol=2e-3, what="small-slip derivative")


def test_loads_from_coefficients_equal_quadrature():
    for kap in (1.0, np.inf):
        a = coefficients(1.4, kap, 10.0, alpha=10.0, eta_t=1.0, sigma=0.3, N=16)
        b = coefficients(1.4, kap, 10.0, alpha=10.0, eta_t=1.0, sigma=0.3, N=16, quadrature=True, nth=60)
        for k in ('f_n', 'f_t', 'rolling'):
            close(a[k], b[k], rtol=1e-8, what=f"{k} coefficient identity vs quadrature, kappa={kap}")


def test_unbounded_slip_drop_closed_form():
    # f_inf = (2 b + 3 k b + 6 k) / (3 (b + k b + 3 k)), Eq. (finf)
    for k, b in ((1.0, 10.0), (0.1, 1.0), (10.0, 0.1), (3.0, 1e12)):
        o = coefficients(5.0, k, b, wall='none', N=8)
        f = (2 * b + 3 * k * b + 6 * k) / (3 * (b + k * b + 3 * k))
        close(o['f_n'], f, rtol=1e-10, what=f"unbounded slip drop f_n, kappa={k}, beta*={b}")
        close(o['f_t'], f, rtol=1e-10, what=f"unbounded slip drop f_t, kappa={k}, beta*={b}")
