"""Accuracy of the production U* in the narrowest default channel (h1 = h2 = 2): the production layout and patch
against a finer layout (LAYOUT_FINE) on a patch twice as large (Y = 10W, Z = h + 10W), for delta = 1, 3, 10.
Creep-free part U_a* (C_s^b = 0), alpha = 10. Cached in figure_src/data/accuracy.json; recorded as \\val macros.
Run with `python3 scripts/rp.py run <slug> code/accuracy.py`."""
import json
import sys
from pathlib import Path

import numpy as np

import production as PR
from channel import Channel
from walls import WallLayout
from solver import brock

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figure_src' / 'data' / 'accuracy.json'


def ua_star(delta, lay, big):
    p = dict(PR.BASE, h1=2.0, h2=2.0, delta=delta)
    G = PR.get_table(p)
    h, W = 1.0 + delta, 4.0
    k = 10 if big else 5
    L = WallLayout(h, 2.0, 2.0, floor=True, Y=k * W, Z=h + k * W, dmax=np.inf, **lay)
    ch = Channel(PR.floor_of(p), h, 2.0, 2.0, p['kb'], p['kp'], Ct=p['Ct'], Cm=p['Cm'], Cs=p['Cs'], Cb=0.0, N=10,
                 mmax=4, layout=L, green=G)
    r = ch.solve(('Uz', 'Oy'))
    return -r['Uz'] / brock(p['kp'], p['Cs'], p['Ct'], p['Cm'])


def compute():
    V = {}
    for d in (1.0, 3.0, 10.0):
        V[f"{d:g}"] = dict(prod=ua_star(d, PR.LAYOUT, False), fine=ua_star(d, PR.LAYOUT_FINE, True))
        print(d, V[f"{d:g}"], flush=True)
    return V


def main():
    if OUT.exists() and '--fresh' not in sys.argv:
        V = json.loads(OUT.read_text())
    else:
        V = compute()
        OUT.write_text(json.dumps(V, indent=1))
    from rp_agent.numbers import record
    names = {'1': 'One', '3': 'Three', '10': 'Ten'}
    for k, n in names.items():
        v = V[k]
        record(f"AccProd{n}", v['prod'], fmt="{:.5f}", desc=f"U_a* production, delta = {k}, h1 = h2 = 2")
        record(f"AccFine{n}", v['fine'], fmt="{:.5f}", desc=f"U_a* fine layout, double patch, delta = {k}")
        record(f"AccDiff{n}", abs(v['fine'] - v['prod']), fmt="{:.1e}", desc=f"|difference|, delta = {k}")
    print(json.dumps(V, indent=1))


if __name__ == '__main__':
    main()
