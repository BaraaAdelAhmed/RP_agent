"""Sensitivity of the wall-creep share U_w* to the smoothing length ell of the wall creep at the wall feet
(Eq. eq:wall), for ell = 0.05, 0.1 (production) and 0.2, on the axis of the channel W = 4 above the default bed,
at delta = 0.2, 1 and 3. Cached in figure_src/data/ell_sensitivity.json; recorded as \\val macros.
Run with `python3 scripts/rp.py run <slug> code/ell_sensitivity.py`."""
import json
import sys
from pathlib import Path

import numpy as np

import production as PR
from background import Background
from channel import Channel
from walls import WallLayout
from solver import brock

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figure_src' / 'data' / 'ell_sensitivity.json'
ELLS = (0.05, 0.1, 0.2)
DELTAS = (0.2, 1.0, 3.0)


def compute():
    p = dict(PR.BASE, h1=2.0, h2=2.0)
    G = PR.get_table(p)
    U0 = brock(p['kp'], p['Cs'], p['Ct'], p['Cm'])
    B = {ell: Background(PR.floor_of(p), 2.0, 2.0, ell=ell) for ell in ELLS}
    V = {}
    for d in DELTAS:
        h = 1.0 + d
        L = WallLayout(h, 2.0, 2.0, floor=True, Y=20.0, Z=h + 20.0, dmax=np.inf, **PR.LAYOUT)
        ch = Channel(PR.floor_of(p), h, 2.0, 2.0, p['kb'], p['kp'], Ct=p['Ct'], Cm=p['Cm'], Cs=p['Cs'], Cb=0.0,
                     N=12 if d < 0.15 else 10, mmax=4, layout=L, green=G)
        ra = ch.solve(('Uz', 'Oy'))
        V[f"{d:g}"] = {}
        for ell in ELLS:
            rw = ch.solve(('Uz', 'Oy'), rhs_extra=ch.background_rhs(PR.Shifted(B[ell], 0.0), 1.0))
            V[f"{d:g}"][f"{ell:g}"] = -(rw['Uz'] - ra['Uz']) / U0
        print(d, V[f"{d:g}"], flush=True)
    return V


def main():
    if OUT.exists() and '--fresh' not in sys.argv:
        V = json.loads(OUT.read_text())
    else:
        V = compute()
        OUT.write_text(json.dumps(V, indent=1))
    from rp_agent.numbers import record
    spread = max((max(v.values()) - min(v.values())) / abs(v['0.1']) for v in V.values())
    record("EllSpread", 100 * spread, fmt="{:.1f}", desc="largest relative spread of U_w* over ell = 0.05-0.2 (per cent)")
    for k, n in (('0.2', 'Close'), ('1', 'One'), ('3', 'Three')):
        record(f"EllUw{n}", V[k]['0.1'], fmt="{:.3f}", desc=f"U_w* on the axis of W = 4, delta = {k}, ell = 0.1")
    print(json.dumps(V, indent=1))


if __name__ == '__main__':
    main()
