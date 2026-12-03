"""The collocation solver (code/solver.py) against exact results and the paper's tables.

Moderate truncations keep the run short; the tolerances are those of the convergence table at that M.
"""
import sys, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "code"))
from solver import single_drag, normalized_drag, H_coeffs, INF
from limits import brenner
from rp_agent.numbers import close


def test_single_sphere_brenner():
    # no-slip sphere approaching a no-slip wall: Brenner's exact series
    for z, M in [(1.5, 30), (1.1276, 50)]:
        close(single_drag(z, M=M), brenner(z), rtol=2e-6, what=f"single sphere at z0/a = {z}")


def test_free_surface():
    # a perfect-slip wall is a free surface; value of the free-surface table at z0/a = 2
    close(single_drag(2.0, bwa=0.0, M=30), 1.596682, rtol=2e-6, what="free surface at z0/a = 2")


def test_unbounded_pair_lai_keh():
    # two identical slip spheres (beta a/eta = 1), no wall, (a1+a2)/d12 = 0.8: table 1 of Lai and Keh
    H11, H12, H21, H22 = H_coeffs(0.0, 0.8, ba1=1.0, ba2=1.0, M=40, wall=False)
    close(H11, 1.31814, rtol=0, atol=1e-5, what="unbounded slip pair, H11")
    close(-H12, 0.60590, rtol=0, atol=1e-5, what="unbounded slip pair, -H12")


def test_reciprocity():
    # Lorentz reciprocity: the force on 1 due to the motion of 2 equals the force on 2 due to 1,
    # i.e. H12 a2 f2 = H21 a1 f1 (here f = 1); it holds for any wall slip
    for a2, bw in [(2.0, INF), (0.5, 1.0)]:
        H11, H12, H21, H22 = H_coeffs(0.5, 0.8, a2_a1=a2, bwa=bw, M=40)
        close(H12 * a2, H21, rtol=1e-6, what=f"reciprocity a2/a1 = {a2}, beta_w a1 = {bw}")


def test_symmetry_without_wall():
    H = H_coeffs(0.0, 0.8, M=40, wall=False)
    close(H[0], H[3], rtol=1e-9, what="H11 = H22 for identical spheres without wall")


def test_slip_reduces_drag():
    # a slipping wall lowers the drag on both spheres; perfect slip lowest
    F_ns = normalized_drag(0.8, 0.8, M=40)
    F_s1 = normalized_drag(0.8, 0.8, bwa=1.0, M=40)
    F_ps = normalized_drag(0.8, 0.8, bwa=0.0, M=40)
    assert np.all(F_ns > F_s1) and np.all(F_s1 > F_ps)
