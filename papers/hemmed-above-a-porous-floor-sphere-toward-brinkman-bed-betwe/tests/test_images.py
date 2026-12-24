"""Milestone 1: exact floor images, the sphere generators and the thermophoresis solver without side walls.

Reference values:
- Brenner (1961) exact series (rigid sphere normal to a rigid plane), computed here.
- Independent solver of the skewed-descent project (Lamb/singularity series with Fourier reflection, itself checked
  against a bipolar stream-function solution); slip sphere beta* = 5 at delta = 0.3 above a rigid plane and above
  the stress-jump bed of Faltas et al. (2021) with eta = 0.5, alpha = 10, sigma = 0.1.
- Faltas et al. (2021), Table 2: far field only (delta = 0.2), where the published collocation values are converged;
  closer to the bed they fall below the exact values (documented in the skewed-descent project).
- Keh & Chen (2003), Tables 1 and 2: thermophoresis parallel to one insulated or isothermal plane wall,
  C_t = C_m = 0, k* = 0 and 10.
"""
import sys
import pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "code"))
from images import Harm, Floor, Field, Spec, incident, field_values, direct, nodes
from solver import resistance, Thermophoresis, brock
from rp_agent.numbers import close


def brenner(delta):
    a = np.arccosh(1 / delta)
    s = 0.0
    for n in range(1, int(300 / a) + 2):
        k = n * (n + 1) / ((2 * n - 1) * (2 * n + 3))
        s += k * ((2 * np.sinh((2 * n + 1) * a) + (2 * n + 1) * np.sinh(2 * a))
                  / (4 * np.sinh((n + .5) * a) ** 2 - (2 * n + 1) ** 2 * np.sinh(a) ** 2) - 1)
    return 4 / 3 * np.sinh(a) * s


def test_harmonic_ladder():
    rng = np.random.default_rng(1)
    X = rng.normal(size=(3, 6))
    hm = Harm(X)
    e = 1e-5
    for m, j in [(0, 0), (1, 0), (2, 1), (3, 2)]:
        for k in range(3):
            dX = e * np.eye(3)[k][:, None]
            fd = (Harm(X + dX).H(m, j) - Harm(X - dX).H(m, j)) / (2 * e)
            close(np.max(abs(fd - hm.grad(m, j)[k])), 0.0, atol=1e-7 * np.max(abs(fd)), what=f"dH({m},{j})/dx{k}")
    close(np.max(abs(hm.H(1, 0) + (X[0] + 1j * X[1]) / hm.r ** 3)), 0.0, atol=1e-15, what="H(1,0)")


def test_spectrum_equals_physical_field():
    s = 1.3
    kq, wq = nodes(0.3, 8, rho_max=3)
    K = Floor('none').kern(kq, wq)
    pts = np.array([[0.3, 0.2, 0.5], [1.1, -0.4, 0.9], [-0.7, 0.6, 0.2]]).T
    rho, phi = np.hypot(pts[0], pts[1]), np.arctan2(pts[1], pts[0])
    for kind, m, j in [('pot', 2, 1), ('gz', 0, 0), ('gz', 1, 2), ('gd', 1, 0), ('gd', 3, 0)]:
        u, g, p = field_values(incident(kind, m, j, K, s), K, rho, phi, pts[2])
        ud, gd, pd = direct(kind, m, j, pts - np.array([0, 0, s])[:, None])
        sc = np.max(abs(ud))
        close(np.max(abs(u[..., 0] - ud)) / sc, 0.0, atol=1e-12, what=f"velocity {kind}{m}{j}")
        close(np.max(abs(g[..., 0] - gd)) / sc, 0.0, atol=1e-11, what=f"gradient {kind}{m}{j}")
        close(np.max(abs(p[:, 0] - pd)) / sc, 0.0, atol=1e-11, what=f"pressure {kind}{m}{j}")


def test_floor_conditions_with_creep():
    s = 1.4
    fl = Floor('brinkman', gam=1.7, ad=60., gs=1.3, gn=2.1, S=3.2)
    K = fl.kern(*nodes(s, 10, rho_max=3))
    pts = np.array([[0.3, 0.2], [1.1, -0.4], [-0.7, 0.6], [2., 1.]]).T
    rho, phi, z0 = np.hypot(*pts), np.arctan2(pts[1], pts[0]), np.zeros(4)
    for kind, m, j in [('gz', 0, 0), ('pot', 1, 2), ('gd', 3, 2), ('gz', 2, 1)]:
        cl = np.exp(-K.k * s) * K.k ** (m + 1) * (0.3 + 0.1j) / (1 + K.k)
        creep = Spec({(m, '+k'): (cl, 0 * cl)})
        inc = incident(kind, m, j, K, s)
        R, T = fl.respond(inc, K, creep)
        ui, gi, pi_ = field_values(inc, K, rho, phi, z0)
        ur, gr, pr = field_values(R, K, rho, phi, z0)
        ub, gb, pb = field_values(T, K, rho, phi, z0)
        c, _, _ = field_values(Field(creep, Spec(), Spec(), Spec()), K, rho, phi, z0, grad=False)
        u1, g1, p1 = ui + ur, gi + gr, pi_ + pr
        t1 = np.array([g1[0, 2] + g1[2, 0], g1[1, 2] + g1[2, 1], -p1 + 2 * g1[2, 2]])
        t2 = np.array([fl.gs * (gb[0, 2] + gb[2, 0]), fl.gs * (gb[1, 2] + gb[2, 1]), -pb + 2 * fl.gn * gb[2, 2]])
        su, st = np.max(abs(u1)), np.max(abs(t1))
        close(np.max(abs(u1 - ub)) / su, 0.0, atol=1e-12, what="velocity continuity")
        close(np.max(abs(t1[2] - t2[2])) / st, 0.0, atol=1e-12, what="normal stress")
        close(np.max(abs(t1[:2] - t2[:2] - fl.S * (u1[:2] - c[:2]))) / st, 0.0, atol=1e-12, what="stress jump")


def test_unbounded_slip_sphere():
    for beta in (5.0, 1.0):
        Fx, Fz, Ty, _ = resistance(Floor('none'), 5.0, 3, 1, slip=1 / beta, U=(0, 0, 1))
        close(-Fz, 6 * np.pi * (beta + 2) / (beta + 3), rtol=1e-12, what="Basset drag")


def test_brenner_rigid_plane():
    for d in (0.2, 0.6, 0.9):
        Fx, Fz, Ty, _ = resistance(Floor('rigid'), 1 / d, 28, 0, U=(0, 0, 1))
        close(-Fz / (6 * np.pi), brenner(d), rtol=1e-5 if d > 0.8 else 1e-10, what=f"Brenner delta={d}")


def test_independent_solver_m0_m1():
    """delta = 0.3, beta* = 5: f_n, f_tt, g_rt from the skewed-descent project's independent solver."""
    h = 1 / 0.3
    ref = {'rigid': (1.231429005206811, 1.0251231529002922, -0.0002567080037453331),
           'brink': (1.227072250632855, 1.023777194870353, -0.0002763256200616927)}
    for key, fl in (('rigid', Floor('rigid')), ('brink', Floor.faltas2021(0.5, 10, 0.1))):
        fn = -resistance(fl, h, 14, 0, slip=0.2, U=(0, 0, 1))[1] / (6 * np.pi)
        Fx, Fz, Ty, _ = resistance(fl, h, 12, 2, slip=0.2, U=(1, 0, 0))
        close(fn, ref[key][0], rtol=1e-10, what=f"f_n {key}")
        close(-Fx / (6 * np.pi), ref[key][1], rtol=1e-9, what=f"f_tt {key}")
        close(-Ty / (8 * np.pi), ref[key][2], rtol=1e-6, what=f"g_rt {key}")


def test_faltas2021_far_field():
    Fz = resistance(Floor.faltas2021(0.5, 10, 0.1), 5.0, 14, 0, slip=0.2, U=(0, 0, 1))[1]
    close(-Fz / (6 * np.pi * 7 / 8), 1.240411, rtol=2e-6, what="present value")
    close(-Fz / (6 * np.pi * 7 / 8), 1.238774, rtol=2e-3, what="Faltas et al. 2021 Table 2, delta = 0.2")


def test_brock_unbounded():
    for kp, Ct, Cm in [(0, 0, 0), (10, 0.1, 0.05), (3, 0.2, 0.0)]:
        s = Thermophoresis(Floor('none'), 5.0, 1.0, kp, Ct=Ct, Cm=Cm, N=3, mmax=1)
        close(s.solve(('Uz',))['Uz'], -brock(kp, 1.17, Ct, Cm), rtol=1e-12, what="Brock normal")


def test_keh_chen_2003_single_wall():
    """Gradient parallel to one wall; columns a/b = 0.2, 0.6, 0.8 of Tables 1 (insulated) and 2 (isothermal)."""
    T1 = {0: [0.99953, 0.99172, 0.98853], 10: [0.99828, 0.95251, 0.86845]}
    T2 = {0: [0.99853, 0.95922, 0.88358], 10: [0.99978, 0.99907, 1.00890]}
    for kb, T in ((0.0, T1), (np.inf, T2)):
        for kp in (0, 10):
            for d, ref in zip((0.2, 0.6, 0.8), T[kp]):
                s = Thermophoresis(Floor('rigid'), 1 / d, kb, kp, N=14 if d < 0.7 else 18, mmax=4, d=(1, 0, 0))
                r = s.solve(('Ux', 'Oy'))
                close(-r["Ux"] / brock(kp), ref, rtol=0.0, atol=5.01e-6, what=f"Keh-Chen (5 printed digits) kb={kb} k*={kp} a/b={d}")


def test_floor_conditions_with_fibre_creep():
    """Creep along the fibres (fc) enters the normal stress through the modified bed pressure p~ = p - ad fc T;
    surface creep (surf) enters the jump. Both are checked against the floor conditions on the floor."""
    s = 1.4
    fl = Floor('brinkman', gam=1.7, ad=60., gs=1.3, gn=2.1, S=3.2, surf=0.7, fc=0.45)
    K = fl.kern(*nodes(s, 10, rho_max=3))
    pts = np.array([[0.3, 0.2], [1.1, -0.4], [-0.7, 0.6], [2., 1.]]).T
    rho, phi, z0 = np.hypot(*pts), np.arctan2(pts[1], pts[0]), np.zeros(4)
    for kind, m, j in [('gz', 0, 0), ('pot', 1, 2), ('gd', 3, 2)]:
        cl = np.exp(-K.k * s) * K.k ** (m + 1) * (0.3 + 0.1j) / (1 + K.k)
        creep = Spec({(m, '+k'): (cl, 0 * cl)})
        R, T = fl.respond(incident(kind, m, j, K, s), K, creep)
        inc = incident(kind, m, j, K, s)
        ui, gi, pi_ = field_values(inc, K, rho, phi, z0)
        ur, gr, pr = field_values(R, K, rho, phi, z0)
        ub, gb, pb = field_values(T, K, rho, phi, z0)
        c, _, _ = field_values(Field(creep, Spec(), Spec(), Spec()), K, rho, phi, z0, grad=False)
        th = Spec({(m, '+k'): (cl / (1j * K.k), 0 * cl)})                 # the floor temperature, cl = i k T
        _, _, T0 = field_values(Field(Spec(), Spec(), Spec(), th), K, rho, phi, z0, grad=False)
        u1, g1, p1 = ui + ur, gi + gr, pi_ + pr
        t1 = np.array([g1[0, 2] + g1[2, 0], g1[1, 2] + g1[2, 1], -p1 + 2 * g1[2, 2]])
        t2 = np.array([fl.gs * (gb[0, 2] + gb[2, 0]), fl.gs * (gb[1, 2] + gb[2, 1]),
                       -(pb + fl.ad * fl.fc * T0) + 2 * fl.gn * gb[2, 2]])
        su, st = np.max(abs(u1)), np.max(abs(t1))
        close(np.max(abs(u1 - ub)) / su, 0.0, atol=1e-12, what="velocity continuity")
        close(np.max(abs(t1[2] - t2[2])) / st, 0.0, atol=1e-12, what="normal stress with fibre creep")
        close(np.max(abs(t1[:2] - t2[:2] - fl.S * (u1[:2] - fl.surf * c[:2]))) / st, 0.0, atol=1e-12,
              what="stress jump with surface creep")
