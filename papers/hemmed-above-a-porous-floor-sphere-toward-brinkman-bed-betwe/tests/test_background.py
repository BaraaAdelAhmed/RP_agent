"""Milestone 4: the 2D wall-creep background flow.

- The Fourier reflection of a 2D Stokeslet by a rigid floor cancels the direct field on z = 0 (to round-off), and
  its gradient matches finite differences.
- The stress-jump Brinkman reflection tends to the rigid one as the permeability goes to zero (error ~ sqrt(K)).
- Background flow above a rigid floor: wall creep reproduced, zero net flux at every height, and the fully developed
  zero-flux profile w = 1 - 6 xi (1 - xi) far above the floor.
"""
import sys
import pathlib
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'code'))
from images import Floor                       # noqa: E402
from background import Bed2D, Background, stokeslet2d   # noqa: E402

S = np.array([[0.3, -1.0], [0.5, 0.06]])


def _direct(X):
    u = np.zeros((2, X.shape[1], S.shape[1], 2))
    for c, f in enumerate(((1., 0.), (0., 1.))):
        R = (X[:, :, None] - S[:, None, :]).reshape(2, -1)
        uu, _ = stokeslet2d(R, f)
        u[..., c] = uu.reshape(2, X.shape[1], S.shape[1])
    return u


def test_rigid_reflection_and_gradient():
    B = Bed2D(Floor('rigid'), S, t_min=0.03, dx_max=10)
    X = np.array([np.linspace(-4, 4, 9), np.zeros(9)])
    ur, _ = B.field(X)
    assert np.abs(ur + _direct(X)).max() < 1e-12
    Y = np.array([[0.7], [0.4]])
    _, g0 = B.field(Y)
    e = 1e-5
    for k in range(2):
        d = np.zeros((2, 1))
        d[k] = e
        fd = (B.field(Y + d, grad=False)[0] - B.field(Y - d, grad=False)[0]) / (2 * e)
        assert np.abs(fd - g0[k]).max() < 1e-8


def test_brinkman_tends_to_rigid():
    X = np.array([[0., 2., -3., 0.1], [0., 0.3, 0.02, 1.5]])
    ur, _ = Bed2D(Floor('rigid'), S, 0.03, 10).field(X, grad=False)
    errs = []
    for ad in (1e2, 1e4, 1e6):
        fl = Floor('brinkman', gam=1.0, ad=ad, S=0.5 * np.sqrt(ad))
        u, _ = Bed2D(fl, S, 0.03, 10).field(X, grad=False)
        errs.append(np.abs(u - ur).max())
    assert errs[0] > errs[1] > errs[2]
    assert errs[2] < 1e-3
    assert 5 < errs[1] / errs[2] < 20                    # ~ sqrt(K) ~ ad^(-1/2)


def test_rigid_background_flow():
    h1, h2 = 2.0, 3.0
    B = Background(Floor('rigid'), h1, h2, dc=0.03, Xs=2.0)
    zz = np.linspace(0.3, 20, 400)
    uw, _ = B.velocity(np.array([np.full(400, -h1), zz]), grad=False)
    assert np.abs(uw[0]).max() < 2e-2 and np.abs(uw[1] - (1 - np.exp(-zz / B.ell))).max() < 2e-2
    xs = np.linspace(-h1, h2, 801)
    for z in (0.5, 3.0, 12.0):
        w = B.velocity(np.array([xs, np.full(801, z)]), grad=False)[0][1]
        assert abs(np.trapezoid(w, xs)) < 5e-3
    xi = (xs + h1) / (h1 + h2)
    w = B.velocity(np.array([xs, np.full(801, 20.0)]), grad=False)[0][1]
    assert np.abs(w - (1 - 6 * xi * (1 - xi))).max() < 5e-3
