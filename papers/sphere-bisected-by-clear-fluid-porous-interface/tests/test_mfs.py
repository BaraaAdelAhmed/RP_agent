"""Method of fundamental solutions with the exact two-medium Green's function: classical limits, an independent
solver, the viscosity-ratio duality, reciprocity and positive dissipation."""
import sys, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "code"))
from mfs import resistance, Bisected, Medium, point_green
from rp_agent.numbers import close

FAST = dict(Nr=10, kpanel=2.0, kdecay=30.0)


def basset(beta):
    """Unbounded Basset slip sphere: translation and rotation resistance (units mu a U, mu a^2 Omega)."""
    if np.isinf(beta):
        return 6 * np.pi, 8 * np.pi
    return 6 * np.pi * (beta + 2) / (beta + 3), 8 * np.pi * beta / (beta + 3)


def brinkman(lam, alpha, beta):
    """Unbounded slip sphere in a Brinkman medium (surface-traction force; Faltas et al. 2021, Eq. (41), summed
    over both halves). beta is scaled by the clear-fluid viscosity, so beta/lam enters their formula."""
    b = beta / lam
    if np.isinf(b):
        Kt = 6 * np.pi * lam * (1 + alpha + alpha ** 2 / 9)
        Kr = 8 * np.pi * lam * (alpha ** 2 + 3 * alpha + 3) / (3 * (1 + alpha))
        return Kt, Kr
    Kt = 2 * np.pi * lam * (-2 * alpha ** 2 / 3 + ((6 + 6 * alpha + 3 * alpha ** 2 + alpha ** 3)
                                                   + b * (alpha ** 2 + 3 * alpha + 3)) / (3 + alpha + b))
    Kr = lam * 8 * np.pi / 3 * b * (alpha ** 2 + 3 * (alpha + 1)) / (alpha ** 2 + (3 + b) * (alpha + 1))
    return Kt, Kr


def test_identical_stokes_media_give_basset():
    betas = [np.inf, 2.0, 0.5]
    o = resistance(betas=betas, lamP=1.0, alphaP=0.0, beta_s=0.0, **FAST)
    for i, b in enumerate(betas):
        Kt, Kr = basset(b)
        for name, ref in (('Knt', Kt), ('Kpt', Kt), ('Knr', Kr), ('Kpr', Kr)):
            close(o[name][i], ref, rtol=1e-6, what=f"{name}, Basset beta={b}")
        assert abs(o['Kc'][i]) < 1e-5 * Kt and abs(o['Kc2'][i]) < 1e-5 * Kt


def test_identical_brinkman_media_give_unbounded_brinkman_sphere():
    for lam, al, b in ((1.5, 2.0, 5.0), (1.0, 0.5, np.inf), (2.0, 4.0, 1.0)):
        o = resistance(beta=b, lamP=lam, alphaP=al, lamC=lam, alphaC=al, beta_s=0.0, **FAST)
        Kt, Kr = brinkman(lam, al, b)
        for name, ref in (('Knt', Kt), ('Kpt', Kt), ('Knr', Kr), ('Kpr', Kr)):
            close(o[name], ref, rtol=1e-6, what=f"{name}, Brinkman sphere lam={lam} alpha={al} beta={b}")


def test_ring_green_function_matches_hankel_transmission():
    """Identical media on both sides of z = 0: the transmitted Hankel field of a ring equals its free-space field."""
    for lam, al in ((1.3, 1.7), (1.0, 0.0), (2.0, 0.05)):
        pb = Bisected(lamP=lam, alphaP=al, lamC=lam, alphaC=al, beta_s=0.0, Nr=6, kpanel=1.0)
        rho = np.array([0.4, 0.9, 1.3]) + 0j
        z = np.array([0.15, 0.4, 0.8]) + 0j
        for case, comps in (('ax', 'rz'), ('sw', 'p'), ('as', 'rpz')):
            for comp in comps:
                co = pb.modal_coeffs(case, comp, 'C', 0.7, -0.3)
                bas = pb.point_basis(case, 'P', rho, z)
                U = {}
                for q in ('Ur', 'Up', 'Uz'):
                    acc = 0
                    if 'pol' in co:
                        acc = acc + sum(bas['pol'][i][q] @ co['pol']['t'][i] for i in range(2))
                    if 'tor' in co:
                        acc = acc + bas['tor'][q] @ co['tor']['t']
                    U[q] = np.real(acc)
                u0, _ = pb.free_field(case, comp, 'C', 0.7, -0.3, rho, z, 0.0)
                ref = {'sw': {'Up': u0[1]}}.get(case, {'Ur': u0[0], 'Uz': u0[2]})
                for q, v in ref.items():
                    err = np.max(np.abs(U[q] - np.real(v))) / np.max(np.abs(np.real(v)))
                    assert err < 1e-8, (lam, al, case, comp, q, err)


def test_sphere_above_half_space_matches_independent_solver():
    """Sphere wholly in the clear fluid above the porous half-space: against the Lamb-Fourier solver of the
    companion skewed-descent study (method1, mirror image z -> -z flips the coupling sign)."""
    other = HERE.parent / "skewed-descent-of-a-slip-sphere-toward-a-stress-jump-porous" / "code"
    sys.path.insert(0, str(other))
    from method1 import coefficients
    h, beta, alpha, lam, bs = 1.5, np.inf, 2.0, 1.5, 0.3
    o = resistance(beta=beta, lamP=lam, alphaP=alpha, beta_s=bs, zc=-h, Nr=12, kpanel=2.0, kdecay=30.0)
    r = coefficients(h, np.inf, beta, alpha, lam, bs, N=28)
    close(o['Knt'], 6 * np.pi * r['f_n'], rtol=1e-6, what="normal translation")
    close(o['Kpt'], 6 * np.pi * r['f_tt'], rtol=1e-6, what="parallel translation")
    close(o['Kpr'], 8 * np.pi * r['g_rr'], rtol=1e-6, what="in-plane rotation")
    close(o['Kc'], -8 * np.pi * r['g_rt'], rtol=1e-5, what="coupling (torque)")


def test_viscosity_ratio_duality_two_stokes_fluids():
    """alpha = 0: swapping the two media and rescaling by lam maps the problem onto itself:
    K(lam) = lam K(1/lam) and Kc(lam) = -lam Kc(1/lam) (no-slip, so beta does not rescale)."""
    a = resistance(lamP=2.0, alphaP=0.0, beta_s=0.0, **FAST)
    b = resistance(lamP=0.5, alphaP=0.0, beta_s=0.0, **FAST)
    for name in ('Knt', 'Knr', 'Kpt', 'Kpr'):
        close(a[name], 2.0 * b[name], rtol=2e-3, what=f"duality {name}")
    close(a['Kc'], -2.0 * b['Kc'], rtol=2e-2, what="duality Kc")


def test_reciprocity_and_positive_dissipation():
    for kw in (dict(lamP=1.0, alphaP=2.0, beta_s=0.0), dict(lamP=1.0, alphaP=1.0, beta_s=-0.5, beta=3.0)):
        o = resistance(**kw, **FAST)
        # the two coupling coefficients come from different problems; their difference is a discretisation
        # error, measured against the parallel translation coefficient
        close(o['Kc'], o['Kc2'], rtol=0.0, atol=1e-4 * o['Kpt'], what=f"reciprocity {kw}")
        assert min(o['Knt'], o['Knr'], o['Kpt'], o['Kpr']) > 0
        assert o['Kpt'] * o['Kpr'] - o['Kc'] ** 2 > 0
