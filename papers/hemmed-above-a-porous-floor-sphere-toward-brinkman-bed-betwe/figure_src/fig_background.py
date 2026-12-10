"""Background flow driven by wall creep (unit C_s^w) in the channel above the default bed: streamlines (panel a)
and vertical-velocity profiles across the channel at several heights (panel b). Uses the background solutions
pickled by code/production.py (built on first use if absent)."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt                     # noqa: E402
import numpy as np                                  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'code'))
sys.path.insert(0, str(ROOT / 'figure_src'))
import production as PR                             # noqa: E402
from figures import COLS, STYLES, ONE, TWO, save_csv, finish   # noqa: E402,F401


def main():
    W = 4.0
    p = dict(PR.BASE, h1=W / 2, h2=W / 2)
    B, _ = PR.background(p)
    # ---- panel a: streamlines on a grid (centred coordinates, x in [-W/2, W/2])
    nx, nz = 81, 161
    xs = np.linspace(-W / 2 + 1e-3, W / 2 - 1e-3, nx)
    zs = np.linspace(1e-3, 2.0 * W, nz)
    Xg, Zg = np.meshgrid(xs, zs)
    u, _ = B.velocity(np.array([Xg.ravel(), Zg.ravel()]), grad=False)
    ux, uz = u[0].reshape(Xg.shape), u[1].reshape(Xg.shape)
    sp = np.hypot(ux, uz)
    fig, ax = plt.subplots(1, 2, figsize=(TWO, 3.3), gridspec_kw=dict(width_ratios=[1, 1.35], wspace=0.5))
    a = ax[0]
    cf = a.contourf(Xg, Zg, sp, levels=20, cmap='Blues')
    a.streamplot(xs, zs, ux, uz, color='k', density=1.1, linewidth=0.6, arrowsize=0.7)
    a.axhline(0, color='0.3', lw=1.5)
    a.set_xlim(-W / 2, W / 2)
    a.set_ylim(0, 2 * W)
    a.set_aspect('equal')
    a.set_xlabel(r'$x/a$ (from the channel centre)')
    a.set_ylabel(r'$z/a$')
    cb = fig.colorbar(cf, ax=a, shrink=0.85)
    cb.set_label(r'$|\mathbf{v}^w|/C_s^w$')
    a.text(0.06, 0.98, '(a)', transform=a.transAxes, va='top', fontweight='bold', bbox=dict(fc='white', ec='none', pad=1))
    # ---- panel b: v_z across the channel at several heights
    b = ax[1]
    curves = []
    xx = np.linspace(-W / 2, W / 2, 201)
    for i, z in enumerate((0.25, 0.5, 1.0, 2.0, 4.0)):
        uu, _ = B.velocity(np.array([xx, z + 0 * xx]), grad=False)
        b.plot(xx, uu[1], color=COLS[i], ls=STYLES[i], label=rf'$z/a={z:g}$')
        curves.append((rf'z={z:g}', xx, uu[1]))
    xi = (xx + W / 2) / W
    fd = 1 - 6 * xi * (1 - xi)
    b.plot(xx, fd, color='0.5', lw=0.8, ls=':', label='fully developed')
    curves.append(('fully developed', xx, fd))
    b.axhline(0, color='0.7', lw=0.5)
    b.set_xlabel(r'$x/a$ (from the channel centre)')
    b.set_ylabel(r'$v^w_z/C_s^w$')
    b.set_xlim(-W / 2, W / 2)
    b.legend(frameon=False, loc='upper center', bbox_to_anchor=(0.56, 1.0), ncol=2)
    b.text(0.02, 0.98, '(b)', transform=b.transAxes, va='top', fontweight='bold')
    save_csv('background_flow', 'b', 'x', curves, xscale='linear')
    finish(fig, 'background_flow')


if __name__ == '__main__':
    main()
