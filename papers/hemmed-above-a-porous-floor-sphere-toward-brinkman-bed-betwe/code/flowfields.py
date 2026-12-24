"""Gas velocity in the symmetry plane y = 0 of the force-free sphere in the channel h1 = h2 = 2 at delta = 0.2, for
four beds that isolate permeability, bed creep and bed conductivity:
  (a) nearly impermeable bed, alpha = 1000, no bed creep;
  (b) default bed, alpha = 10, no bed creep;
  (c) default bed with bed creep C_s^b = 1.17;
  (d) poorly conducting bed k_b* = 0.1 with bed creep C_s^b = 1.17.
The fields come from the production solution (code/channel.py): the disturbance representation evaluated with the
solved coefficients plus the bed-creep flow. Saved to figure_src/data/flowfields.npz for figure_src/fig_flowfields.py.
Run with `python3 scripts/rp.py run <slug> code/flowfields.py` (about ten minutes; cached unless --fresh)."""
import sys
from pathlib import Path

import numpy as np

import production as PR
from channel import Channel
from walls import WallLayout
from solver import brock

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figure_src' / 'data' / 'flowfields.npz'
DELTA, HW = 0.2, 2.0
CASES = (('a', dict(alpha=1000.0), 0.0), ('b', dict(), 0.0), ('c', dict(), PR.CB_REF), ('d', dict(kb=0.1), PR.CB_REF))


def field(over, cb, xs, zs):
    p = dict(PR.BASE, h1=HW, h2=HW, delta=DELTA) | over
    h, W = 1.0 + DELTA, 2 * HW
    L = WallLayout(h, HW, HW, floor=True, Y=5 * W, Z=h + 5 * W, dmax=np.inf, **PR.LAYOUT)
    ch = Channel(PR.floor_of(p), h, HW, HW, p['kb'], p['kp'], Ct=p['Ct'], Cm=p['Cm'], Cs=p['Cs'], Cb=cb, Cf=PR.FC * cb, N=10,
                 mmax=4, layout=L, green=PR.get_table(p))
    r = ch.solve(('Uz', 'Oy'))
    Xg, Zg = np.meshgrid(xs, zs)
    X = np.array([Xg.ravel(), 0 * Xg.ravel(), Zg.ravel()])
    out = np.hypot(X[0], X[2] - h) > 1.0 + 1e-3
    u = np.full((3, X.shape[1]), np.nan)
    u[:, out] = ch.velocity(X[:, out], ch.C)
    if cb:
        uc, _ = ch.creep_flow(X[:, out], grad=False)
        u[:, out] += uc
    U0 = brock(p['kp'], p['Cs'], p['Ct'], p['Cm'])
    return u[0].reshape(Xg.shape), u[2].reshape(Xg.shape), r['Uz'], -r['Uz'] / U0


def main():
    if OUT.exists() and '--fresh' not in sys.argv:
        print('cached', OUT)
        return
    xs = np.linspace(-HW + 0.01, HW - 0.01, 81)
    zs = np.linspace(0.005, 3.2, 65)
    data = dict(xs=xs, zs=zs, h=1.0 + DELTA)
    for tag, over, cb in CASES:
        ux, uz, U, Us = field(over, cb, xs, zs)
        data |= {f'ux_{tag}': ux, f'uz_{tag}': uz, f'U_{tag}': U, f'Ustar_{tag}': Us}
        print(tag, over, cb, 'U* =', Us, flush=True)
    np.savez(OUT, **data)


if __name__ == '__main__':
    main()
