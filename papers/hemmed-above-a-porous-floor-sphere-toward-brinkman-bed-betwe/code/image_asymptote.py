"""Far-field thermal image: U*(k_b*) - U*(k_b* = 1) above the bed alone (no creep, no walls) against the leading
image term A R / (4 h^3), for k_b* = 0.1 and 10, over 1.5 <= h <= 12. Cached in figure_src/data/image_asymptote.json;
the observed exponent of the error (exact - asymptote) is recorded. Run with
`python3 scripts/rp.py run <slug> code/image_asymptote.py`."""
import json
import sys
from pathlib import Path

import numpy as np

import production as PR
from solver import Thermophoresis, brock

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figure_src' / 'data' / 'image_asymptote.json'
HS = list(np.round(np.geomspace(1.5, 12.0, 14), 6))


def compute():
    p = PR.BASE
    fl = PR.floor_of(p)
    U0 = brock(p['kp'], p['Cs'], p['Ct'], p['Cm'])
    V = {}
    for kb in (0.1, 1.0, 10.0):
        V[str(kb)] = []
        for h in HS:
            s = Thermophoresis(fl, h, kb, p['kp'], Ct=p['Ct'], Cm=p['Cm'], Cs=p['Cs'], Cb=0.0, N=12, mmax=1)
            V[str(kb)].append(-s.solve(('Uz',))['Uz'] / U0)
        print(kb, V[str(kb)], flush=True)
    return dict(h=HS, U=V)


def main():
    if OUT.exists() and '--fresh' not in sys.argv:
        V = json.loads(OUT.read_text())
    else:
        V = compute()
        OUT.write_text(json.dumps(V, indent=1))
    p = PR.BASE
    c = p['Ct']
    A = (1 / p['kp'] - 1 + c) / (1 + 2 * c + 2 / p['kp'])
    h = np.array(V['h'])
    from rp_agent.numbers import record
    for kb, n in ((0.1, 'Low'), (10.0, 'High')):
        R = (1 - kb) / (1 + kb)
        num = np.array(V['U'][str(kb)]) - np.array(V['U']['1.0'])
        err = np.abs(num / (A * R / (4 * h ** 3)) - 1)
        far = h >= 4
        slope = np.polyfit(np.log(h[far]), np.log(err[far]), 1)[0]
        record(f"ImageErrSlope{n}", slope, fmt="{:.1f}", desc=f"exponent of the relative error of A R/(4h^3), k_b*={kb}")
        record(f"ImageErrMax{n}", err[h >= 4].max(), fmt="{:.3f}", desc=f"largest relative error for h >= 4, k_b*={kb}")
    print(json.dumps(V, indent=1))


if __name__ == '__main__':
    main()
