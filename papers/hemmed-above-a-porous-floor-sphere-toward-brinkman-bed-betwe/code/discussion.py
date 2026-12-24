"""Bed-alone studies for the discussion figures (Sec. 4.4): the force and resistance behind U*, the viscosity ratio
gamma of the Brinkman bed and the admissibility bound, and maps of U* over the permeability and the conductivity of
the bed. No side walls, so every case is a single image solve (about 2 s).

  forces : thermophoretic force on a held sphere (U = 0) and normal resistance, both normalised by their unbounded
           values, for alpha = 1, 10, 1000; the force with and without bed creep. U* = F*/f*.
  gamma  : (a) U*(delta) for gamma = 0.5, 1, 2, 4 at beta = -0.5; (b) U* at delta = 0.2 against beta / sqrt(gamma).
  maps   : U* at delta = 0.05 and 0.2 on a grid of alpha (1 to 1000) and k_b* (0.1 to 10), with bed creep.

Results are cached in figure_src/data/discussion.json (pass --fresh to recompute; --only forces,gamma,maps).
Run with `python3 scripts/rp.py run <slug> code/discussion.py`.
"""
import json
import sys
from multiprocessing import get_context
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import production as PR                      # noqa: E402
from images import Floor                     # noqa: E402
from solver import Thermophoresis, brock     # noqa: E402

ROOT = HERE.parent
OUT = ROOT / 'figure_src' / 'data' / 'discussion.json'
DELTAS = [0.05, 0.075, 0.1, 0.15, 0.2, 0.3, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 5.0, 7.0, 10.0]
CB = PR.CB_REF


class Held(Thermophoresis):
    """Keeps the loads of the held-sphere column and of the unit-velocity column."""

    def loads(self, C):
        L = super().loads(C)
        self.L = L
        return L


def nfor(d):
    return 14 if d < 0.08 else (12 if d < 0.15 else 10)


def solve(over, delta, Cb=CB):
    p = dict(PR.BASE) | over
    fl = Floor('rigid') if p.get('rigid') else PR.floor_of(p)
    s = Held(fl, 1 + delta, p['kb'], p['kp'], Ct=p['Ct'], Cm=p['Cm'], Cs=p['Cs'], Cb=Cb, Cf=PR.FC * Cb,
             N=nfor(delta), mmax=1)
    U = s.solve(('Uz',))['Uz']
    return dict(U=U, Ustar=-U / brock(p['kp'], p['Cs'], p['Ct'], p['Cm']), F=s.L[1, 0], f=s.L[1, 1])


def job(args):
    tag, over, delta, Cb = args
    return tag, over, delta, Cb, solve(over, delta, Cb)


def jobs(which):
    J = []
    if 'forces' in which:
        for a in (1.0, 10.0, 1000.0):
            for d in DELTAS:
                J += [('forces', dict(alpha=a), d, 0.0), ('forces', dict(alpha=a), d, CB)]
        J += [('forces_inf', {}, 1000.0, 0.0)]
    if 'gamma' in which:
        for g in (0.5, 1.0, 2.0, 4.0):
            for d in DELTAS:
                J.append(('gamma_a', dict(gam=g, beta=-0.5), d, CB))
            for x in (-0.95, -0.9, -0.8, -0.7, -0.6, -0.5, -0.4, -0.25, 0.0, 0.25, 0.5, 1.0):
                J.append(('gamma_b', dict(gam=g, beta=round(x * np.sqrt(g), 6)), 0.2, CB))
    if 'maps' in which:
        for a in np.round(np.logspace(0, 3, 13), 6):
            for kb in np.round(np.logspace(-1, 1, 11), 6):
                for d in (0.05, 0.2):
                    J.append(('maps', dict(alpha=float(a), kb=float(kb)), d, CB))
    return J


def main():
    only = next((a.split('=')[1] for a in sys.argv if a.startswith('--only=')), 'forces,gamma,maps').split(',')
    old = json.loads(OUT.read_text()) if OUT.exists() else {}
    if '--fresh' in sys.argv:
        old = {k: v for k, v in old.items() if k.split('_')[0] not in only}
    todo = [j for j in jobs(only) if j[0].split('_')[0] not in {k.split('_')[0] for k in old}]
    if todo:
        with get_context('fork').Pool(3) as pool:
            for k, (tag, over, d, cb, r) in enumerate(pool.imap_unordered(job, todo)):
                old.setdefault(tag, []).append(dict(over=over, delta=d, Cb=cb) | r)
                if k % 20 == 0:
                    print(f'[{k + 1}/{len(todo)}] {tag}', flush=True)
        OUT.write_text(json.dumps(old, indent=1, default=float))
    print('saved', OUT, {k: len(v) for k, v in old.items()})
    record(old)


def record(D):
    from rp_agent.numbers import record as rec
    if 'forces' in D:
        F0 = D['forces_inf'][0]
        for a, n in ((1.0, 'One'), (1000.0, 'Rigid'), (10.0, 'Ten')):
            r = [q for q in D['forces'] if q['over']['alpha'] == a and q['delta'] == 0.05 and q['Cb'] == CB][0]
            r0 = [q for q in D['forces'] if q['over']['alpha'] == a and q['delta'] == 0.05 and q['Cb'] == 0.0][0]
            rec(f'Dforce{n}', r['F'] / F0['F'], fmt='{:.3f}', desc=f'F_T/F_T,inf at delta=0.05, alpha={a:g}, bed creep')
            rec(f'DforceNoCreep{n}', r0['F'] / F0['F'], fmt='{:.3f}', desc=f'F_T/F_T,inf, delta=0.05, alpha={a:g}, Cb=0')
            rec(f'Dres{n}', r['f'] / F0['f'], fmt='{:.2f}', desc=f'f/f_inf at delta=0.05, alpha={a:g}')
            r = [q for q in D['forces'] if q['over']['alpha'] == a and q['delta'] == 0.2 and q['Cb'] == CB][0]
            r0 = [q for q in D['forces'] if q['over']['alpha'] == a and q['delta'] == 0.2 and q['Cb'] == 0.0][0]
            rec(f'Dforce{n}Pt', r['F'] / F0['F'], fmt='{:.3f}', desc=f'F_T/F_T,inf at delta=0.2, alpha={a:g}, bed creep')
            rec(f'DforceNoCreep{n}Pt', r0['F'] / F0['F'], fmt='{:.3f}', desc=f'F_T/F_T,inf, delta=0.2, alpha={a:g}, Cb=0')
            rec(f'Dres{n}Pt', r['f'] / F0['f'], fmt='{:.2f}', desc=f'f/f_inf at delta=0.2, alpha={a:g}')
    if 'gamma_b' in D:
        edge = [min((q for q in D['gamma_b'] if q['over']['gam'] == g), key=lambda q: q['over']['beta'])['Ustar']
                for g in (0.5, 1.0, 2.0, 4.0)]
        rec('DgamEdgeMin', min(edge), fmt='{:.2f}', desc='smallest U* at delta=0.2, beta=-0.95 sqrt(gamma), over gamma')
        rec('DgamEdgeMax', max(edge), fmt='{:.2f}', desc='largest U* at delta=0.2, beta=-0.95 sqrt(gamma), over gamma')
        rows = [q for q in D['gamma_a'] if q['delta'] == 0.05]
        u = {q['over']['gam']: q['Ustar'] for q in rows}
        rec('DgamSpreadContact', max(u.values()) - min(u.values()), fmt='{:.2f}',
            desc='spread of U* over gamma = 0.5-4 at delta=0.05, beta=-0.5')
        rec('DgamHalfContact', u[0.5], fmt='{:.3f}', desc='U*, delta=0.05, beta=-0.5, gamma=0.5')
        rec('DgamFourContact', u[4.0], fmt='{:.3f}', desc='U*, delta=0.05, beta=-0.5, gamma=4')
    if 'maps' in D:
        for d, n in ((0.05, 'Contact'), (0.2, 'Close')):
            rows = [q for q in D['maps'] if q['delta'] == d]
            u = np.array([q['Ustar'] for q in rows])
            rec(f'DmapMin{n}', u.min(), fmt='{:.2f}', desc=f'smallest U* on the alpha-kb map, delta={d}')
            rec(f'DmapMax{n}', u.max(), fmt='{:.2f}', desc=f'largest U* on the alpha-kb map, delta={d}')
            gas = np.array([q['Ustar'] for q in rows if q['over']['kb'] >= 1 - 1e-9])
            rec(f'DmapMinGas{n}', gas.min(), fmt='{:.2f}', desc=f'smallest U* on the map for k_b* >= 1, delta={d}')
            neg = [q['over']['kb'] for q in rows if q['Ustar'] < 0]
            if neg:
                rec(f'DmapNegKb{n}', max(neg), fmt='{:.2f}', desc=f'largest k_b* with U* < 0 on the map, delta={d}')
    print('recorded')


if __name__ == '__main__':
    main()
