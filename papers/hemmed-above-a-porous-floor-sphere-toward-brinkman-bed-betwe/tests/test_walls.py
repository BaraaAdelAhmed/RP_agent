"""Milestone 2: wall sources, the rigid-plane (Blake) image, the tabulated Brinkman remainder and the slit limit.

References: Blake (1971) closed-form image system, checked against the exact Fourier reflection of images.Floor;
direct quadrature of the Brinkman reflection for the tables; Keh & Chen (2003), Table 3 (sphere on the median
plane of a slit, gradient parallel to the walls, C_t = C_m = 0, k* = 0, insulated walls, a/b = 0.4).
"""
import sys
import pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "code"))
from images import Floor, incident, field_values, nodes
from walls import blake_reflected, WallLayout
from greens import GreenTable
from channel import Channel
from solver import brock
from rp_agent.numbers import close

S = np.array([[0., 0., 0.3], [0., 0., 2.0]]).T
X = np.array([[0.7, 0.4, 0.5], [3., -1., 0.0], [10., 5., 1.], [0.2, 0.1, 3.]]).T
FORCES = [('gd', 1, 're'), ('gd', 1, 'im'), ('gz', 0, 're')]


def exact_reflection(fl, s, kind, m, part):
    rho, phi = np.hypot(X[0], X[1]), np.arctan2(X[1], X[0])
    kq, wq = nodes(s + X[2].min(), 2, rho_max=rho.max(), per_panel=16, tail=60)
    K = fl.kern(kq, wq)
    R, _ = fl.respond(incident(kind, m, 0, K, s), K)
    u, g, _ = field_values(R, K, rho, phi, X[2])
    f = (lambda a: a.real) if part == 're' else (lambda a: a.imag)
    return f(u[..., 0]), f(g[..., 0])


def test_blake_equals_fourier_rigid_reflection():
    u, g = blake_reflected(X, S, 1.0)
    for k in range(2):
        for j, (kind, m, part) in enumerate(FORCES):
            ue, ge = exact_reflection(Floor('rigid'), S[2, k], kind, m, part)
            close(np.abs(u[:, :, k, j] - ue).max(), 0.0, atol=1e-13, what="Blake velocity")
            close(np.abs(g[:, :, :, k, j] - ge).max(), 0.0, atol=1e-13, what="Blake gradient")


def test_green_table_brinkman():
    fl = Floor('brinkman', gam=1.0, ad=100., S=5.0)
    G = GreenTable(fl, t_min=0.2, R_max=20., per_decade=24, nu=40)
    ub, gb = blake_reflected(X, S, 1.0)
    ut, gt = G.reflected(X, S, 1.0)
    for k in range(2):
        for j, (kind, m, part) in enumerate(FORCES):
            ue, ge = exact_reflection(fl, S[2, k], kind, m, part)
            close(np.abs(ub[:, :, k, j] + ut[:, :, k, j] - ue).max() / np.abs(ue).max(), 0.0, atol=3e-6,
                  what="table velocity")
            close(np.abs(gb[:, :, :, k, j] + gt[:, :, :, k, j] - ge).max() / np.abs(ge).max(), 0.0, atol=1e-5,
                  what="table gradient")


def test_keh_chen_2003_slit():
    b = 2.5
    L = WallLayout(0.0, b, b, floor=False, Y=20 * b, Z=20 * b, d0=0.3, grow=0.35, dmax=np.inf)
    ch = Channel(Floor('none'), 0.0, b, b, 1.0, 0.0, N=10, mmax=4, wall_thermal='insulated', layout=L)
    r = ch.solve(('Uz',))
    close(-r['Uz'] / brock(0.0), 0.98597, rtol=5e-4, what="Keh-Chen Table 3, insulated, k*=0, a/b=0.4")


def test_green_table_heat_sources():
    """Tabulated bed-creep flow of a unit point heat source (surface creep 'heat', fibre creep 'heatf') against
    direct quadrature of images.Floor."""
    from images import Spec, Field
    fl = Floor('brinkman', gam=1.0, ad=100., S=5.0)
    RT = (1 - 2.0) / (1 + 2.0)
    G = GreenTable(fl, t_min=0.2, R_max=20., per_decade=24, nu=40, Cb=1.0, RT=RT)
    rho, phi = np.hypot(X[0], X[1]), np.arctan2(X[1], X[0])
    for src, var in (('heat', fl.variant(1.0, 0.0)), ('heatf', fl.variant(0.0, 1.0))):
        ut, gt = G.heat_creep(X, S, src=src)
        for k in range(2):
            s = S[2, k]
            kq, wq = nodes(s + X[2].min(), 2, rho_max=rho.max(), per_panel=16, tail=60)
            K = var.kern(kq, wq)
            cl = 1j * K.k * (1 + RT) * np.exp(-K.k * s) / (2 * np.pi * K.k)
            R, _ = var.respond(Field(Spec(), Spec(), Spec(), Spec()), K, creep=Spec({(0, '+k'): (cl, 0 * cl)}))
            ue, ge, _ = field_values(R, K, rho, phi, X[2])
            close(np.abs(ut[:, :, k] - ue[..., 0].real).max() / np.abs(ue).max(), 0.0, atol=3e-6,
                  what=f"{src} table velocity")
            close(np.abs(gt[:, :, :, k] - ge[..., 0].real).max() / np.abs(ge).max(), 0.0, atol=1e-5,
                  what=f"{src} table gradient")
    # the summed table used when both creeps act equals the sum of the two flows
    uc, gc = G.heat_creep(X, S, src=G.combined(1 / 3))
    u1, g1 = G.heat_creep(X, S, src='heat')
    u2, g2 = G.heat_creep(X, S, src='heatf')
    close(np.abs(uc - u1 - u2 / 3).max() / np.abs(uc).max(), 0.0, atol=1e-12, what="combined table velocity")
    close(np.abs(gc - g1 - g2 / 3).max() / np.abs(gc).max(), 0.0, atol=1e-12, what="combined table gradient")
