"""Production runs for the parametric figures P1-P8 (milestone M5).

Every case is a parameter set; its result is stored as JSON in figure_src/data/cache/<key>.json and reused when the
script runs again (delete the file, or pass --fresh, to recompute). Green-function tables are stored in
figure_src/data/tables/ (not committed; they are rebuilt on demand, about 8 minutes each).

The velocity is linear in the creep coefficients, so each case is solved for the particle alone, for unit creep on
the bed surface, for unit creep along the fibres inside the bed and (channel cases) for the wall-creep background
flow per unit C_s^w, all with the same flow matrix:
    U = U_a + C_s^b U_bs + C_f U_f + C_s^w U_w,   C_f = FC C_s^b (isotropic fibres, FC = 1/3).
Stored: Ua, Ubs, Uf, Uw and Ub = Ubs + FC Uf, the whole bed creep per unit C_s^b.
Reported: U* = -U_z / U0 (positive toward the bed), with U0 the unbounded (Brock) velocity.

Usage: python3 production.py [--workers 3] [--only P1,P4] [--fresh]
"""
import argparse
import hashlib
import json
import os
import pickle
import sys
import time
from multiprocessing import get_context

# one BLAS thread per worker process: several multithreaded workers on a few cores run several times slower
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from images import Floor                    # noqa: E402
from solver import Thermophoresis, brock    # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'figure_src' / 'data'
CACHE = DATA / 'cache'
TABLES = DATA / 'tables'

BASE = dict(alpha=10.0, gam=1.0, beta=0.5, kb=2.0, kp=10.0, Ct=0.1, Cm=0.05, Cs=1.17)
CB_REF = 1.17
FC = 1.0 / 3.0                 # fibre creep C_f = FC C_s^b: creep along randomly oriented fibres, averaged
DELTAS = [0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 5.0, 7.0, 10.0]
LAYOUT = dict(d0=0.3, grow=0.35, dc=0.05, gy=0.1, zb=1.0)
LAYOUT_FINE = dict(d0=0.22, grow=0.3, dc=0.04, gy=0.08, zb=1.0)
T_MIN = 0.03


def r_max(p):
    """Table range: the largest source-point distance of the cases that use this bed. Only the default bed is used
    with wide channels (P3, h1 = h2 = 5); every other bed only with W <= 6 and delta <= 10."""
    default = all(p[k] == BASE[k] for k in ('alpha', 'gam', 'beta', 'kb'))
    return 170.0 if default else 90.0


def floor_of(p):
    """Stress-jump Brinkman bed: gamma lap v - alpha^2 v = grad p, jump coefficient S = beta alpha (beta mu / sqrt K
    in dimensional form). All production cases have gamma = 1."""
    a, g, b = p['alpha'], p['gam'], p['beta']
    return Floor('brinkman', gam=g, ad=a * a, S=b * a)


def key_of(d):
    return hashlib.sha1(json.dumps(d, sort_keys=True).encode()).hexdigest()[:16]


def table_key(p):
    return key_of({k: p[k] for k in ('alpha', 'gam', 'beta', 'kb')} | dict(t_min=T_MIN, R_max=r_max(p), v=1))


def get_table(p):
    from greens import GreenTable
    TABLES.mkdir(parents=True, exist_ok=True)
    f = TABLES / f"T_{table_key(p)}.pkl"
    if f.exists():
        with open(f, 'rb') as fh:
            G = pickle.load(fh)
        if 'heatf' not in G.tab:                    # tables built before the fibre creep was added
            G.floor = floor_of(p)
            G.ensure_fibre()
            tmp = f.with_suffix(f'.{os.getpid()}.tmp')
            with open(tmp, 'wb') as fh:
                pickle.dump(G, fh)
            os.replace(tmp, f)
        return G
    kb = p['kb']
    G = GreenTable(floor_of(p), t_min=T_MIN, R_max=r_max(p), Cb=1.0, RT=(1 - kb) / (1 + kb))
    tmp = f.with_suffix('.tmp')
    with open(tmp, 'wb') as fh:
        pickle.dump(G, fh)
    os.replace(tmp, f)
    return G


# ------------------------------------------------------------------------------------------------ the cases
def case(fig, **kw):
    p = dict(BASE)
    p.update(kw)
    p['fig'] = fig
    return p


def all_cases():
    C = []
    for a in (1.0, 3.0, 10.0, 30.0, 1000.0):                          # P1 permeability (and P7 from alpha = 10)
        C += [case('P1', alpha=a, delta=d, h1=2.0, h2=2.0) for d in DELTAS]
        C += [case('P1', alpha=a, delta=d, h1=None, h2=None) for d in DELTAS]          # bed only (no walls)
    for kb in (0.1, 0.5, 1.0, 10.0):                                  # P2 bed conductivity
        C += [case('P2', kb=kb, delta=d, h1=2.0, h2=2.0) for d in DELTAS]
    for w in (1.5, 3.0, 5.0):                                         # P3 channel half-width (2 is in P1)
        C += [case('P3', delta=d, h1=w, h2=w) for d in DELTAS]
    for W in (4.0, 6.0, 8.0, 10.0):                                   # P4 / P8 off-centre position
        xmax = W / 2 - 1.2                                            # smallest sphere-wall gap 0.2 a
        for d in ((0.2, 0.5, 1.0, 3.0) if W <= 6 else (0.2, 1.0, 3.0)):
            xcs = list(np.linspace(0.0, xmax, 5))
            if W == 6.0:                                              # resolve the wall-creep reversal near the wall
                xcs += [1.5, 1.6, 1.7]
            if W > 6.0:
                xcs += [xmax - 0.4, xmax - 0.2]
            for xc in xcs:
                C.append(case('P4', delta=d, h1=round(W / 2 + xc, 6), h2=round(W / 2 - xc, 6), bg=True))
    C += [case('INS', delta=d, h1=2.0, h2=2.0, wt='insulated') for d in DELTAS]   # insulated walls
    for b in (-0.95, -0.5, 0.0, 1.0):                                 # P5 stress-jump coefficient
        C += [case('P5', beta=b, delta=d, h1=2.0, h2=2.0) for d in DELTAS]
    for d in (0.2, 1.0, 5.0):                                         # P6 particle conductivity
        C.append(case('P6', delta=d, h1=2.0, h2=2.0, kps=list(np.round(np.logspace(-1, 2, 13), 6))))
    C.append(case('P6F', delta=0.2, h1=2.0, h2=2.0, kps=[1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 3.0]))  # P6 maximum
    for w in (1.5, 2.0, 3.0, 5.0):                                    # walls only (no bed): the delta -> inf limit
        C.append(case('SLIT', delta=0.0, h1=w, h2=w, slit=True))
    for d in (0.2, 1.0):                                              # convergence in N and in the wall layout
        for n in (8, 10, 12, 14):
            C.append(case('CONV', delta=d, h1=2.0, h2=2.0, N=n, lay='a'))
        C.append(case('CONV', delta=d, h1=2.0, h2=2.0, N=12, lay='b'))
    for n in (8, 10, 12, 14, 16):                                     # convergence at the smallest gap
        C.append(case('CONV', delta=0.05, h1=2.0, h2=2.0, N=n, lay='a'))
    C.append(case('CONV', delta=0.05, h1=2.0, h2=2.0, N=14, lay='b'))
    for n in (6, 8, 10, 12, 14, 16, 18, 20, 24, 28):                  # bed alone: convergence in N (images only)
        for d in (0.05, 0.2):
            C.append(case('CONVBED', delta=d, h1=None, h2=None, N=n))
    for kn in (0.01, 0.1, 0.2):                                       # P9 Knudsen number (particle size), bed alone
        C += [case('P9', Ct=round(2.18 * kn, 6), Cm=round(1.14 * kn, 6), delta=d, h1=None, h2=None) for d in DELTAS]
    for d in DELTAS:                                                  # P8 background flow on the centre line
        C.append(case('P8', delta=d, h1=2.0, h2=2.0, bg=True))
    return C


def ckey(p):
    q = {k: v for k, v in p.items() if k != 'fig'}
    return key_of(q | dict(layout=LAYOUT, v=2))


def wants_split(p):
    """Channel cases whose surface and fibre bed creep are kept apart (the stress-jump family and the default
    bed); the others store only the whole bed creep U_b."""
    if p['fig'] == 'CONV':
        return False
    # by parameters, not by figure label, because identical cases of different figures share one cache entry
    return (abs(p['alpha'] - 10.0) < 1e-9 and abs(p['kb'] - 2.0) < 1e-9 and abs(p['h1'] - 2.0) < 1e-9
            and abs(p['h2'] - 2.0) < 1e-9)


def wants_bg(p):
    """The wall-creep share is computed for every channel case except the convergence and k* scans."""
    return p.get('bg', p['fig'] not in ('CONV', 'P6', 'P6F'))


# ------------------------------------------------------------------------------------------------ one case
_BG = {}


def background(p):
    """Wall-creep background flow (unit C_s^w) of the centred channel of width W, shifted to the case."""
    from background import Background
    W = round(float(p['h1'] + p['h2']), 9)           # h1 + h2 of off-centre cases can differ from W in the last bit
    k = (float(p['alpha']), float(p['gam']), float(p['beta']), W)
    if k not in _BG:
        f = TABLES / f"BG_{key_of(dict(k=list(k), v=1))}.pkl"
        if f.exists():
            with open(f, 'rb') as fh:
                _BG[k] = pickle.load(fh)
        else:
            B = Background(floor_of(p), W / 2, W / 2)
            B.bed._amp = {}
            tmp = f.with_suffix(f'.{os.getpid()}.tmp')
            with open(tmp, 'wb') as fh:
                pickle.dump(B, fh)
            os.replace(tmp, f)
            _BG[k] = B
    return _BG[k], p['h1'] - W / 2                    # sphere axis sits at x = shift in centred coordinates


class Shifted:
    def __init__(self, B, s):
        self.B, self.s = B, s

    def velocity3d(self, X, grad=True):
        Y = X.copy()
        Y[0] = Y[0] + self.s
        return self.B.velocity3d(Y, grad)


def run_case(p):
    from channel import Channel
    from walls import WallLayout
    t0 = time.time()
    h = 1.0 + p['delta']
    N = p.get('N') or (12 if p['delta'] < 0.15 else 10)
    U0 = brock(p['kp'], p['Cs'], p['Ct'], p['Cm'])
    fl = floor_of(p)
    out = dict(U0=U0, N=N)
    if p.get('slit'):
        from channel import Channel
        from walls import WallLayout
        h1, h2 = p['h1'], p['h2']
        W = h1 + h2
        L = WallLayout(0.0, h1, h2, floor=False, Y=10 * W, Z=10 * W, d0=0.3, grow=0.35, dmax=np.inf)
        ch = Channel(Floor('none'), 0.0, h1, h2, 1.0, p['kp'], Ct=p['Ct'], Cm=p['Cm'], Cs=p['Cs'], N=10, mmax=4,
                     layout=L)
        r = ch.solve(('Uz', 'Oy'))
        out.update(Ua=r['Uz'], Ub=0.0, t_res=float(ch.t_res), f_res=float(np.max(ch.f_res)), wall_res=float(ch.wall_res))
    elif p['h1'] is None:
        res = {}
        for name, cb, cf in (('a', 0.0, 0.0), ('s', CB_REF, 0.0), ('f', 0.0, CB_REF)):
            s = Thermophoresis(fl, h, p['kb'], p['kp'], Ct=p['Ct'], Cm=p['Cm'], Cs=p['Cs'], Cb=cb, Cf=cf, N=N, mmax=1)
            res[name] = s.solve(('Uz',))['Uz']
        ubs, uf = (res['s'] - res['a']) / CB_REF, (res['f'] - res['a']) / CB_REF
        out.update(Ua=res['a'], Ubs=ubs, Uf=uf, Ub=ubs + FC * uf)
    else:
        G = get_table(p)
        h1, h2 = p['h1'], p['h2']
        W = h1 + h2
        lay = LAYOUT_FINE if p.get('lay') == 'b' else LAYOUT
        L = WallLayout(h, h1, h2, floor=True, Y=5 * W, Z=h + 5 * W, dmax=np.inf, **lay)
        kps = p.get('kps') or [p['kp']]
        rows = []
        for kp in kps:
            ch = Channel(fl, h, h1, h2, p['kb'], kp, Ct=p['Ct'], Cm=p['Cm'], Cs=p['Cs'], Cb=0.0, N=N, mmax=4,
                         layout=L, green=G, wall_thermal=p.get('wt', 'T0')) if not rows else ch
            ch.kp = kp
            ch.Cb, ch.Cf = 0.0, 0.0
            ra = ch.solve(('Uz', 'Oy'))
            fa = float(np.max(ch.f_res))
            r = dict(kp=kp, U0=brock(kp, p['Cs'], p['Ct'], p['Cm']), Ua=ra['Uz'], Oa=ra['Oy'])
            if wants_split(p):              # surface and fibre creep separately
                ch.Cb = CB_REF
                rb = ch.solve(('Uz', 'Oy'))
                fb = float(np.max(ch.f_res))
                ch.Cb, ch.Cf = 0.0, CB_REF
                rf = ch.solve(('Uz', 'Oy'))
                ubs, uf = (rb['Uz'] - ra['Uz']) / CB_REF, (rf['Uz'] - ra['Uz']) / CB_REF
                obs, of = (rb['Oy'] - ra['Oy']) / CB_REF, (rf['Oy'] - ra['Oy']) / CB_REF
                r.update(Ubs=ubs, Uf=uf, Ub=ubs + FC * uf, Obs=obs, Of=of, Ob=obs + FC * of)
            else:                           # the whole bed creep in one solve (exact by linearity)
                ch.Cb, ch.Cf = CB_REF, FC * CB_REF
                rb = ch.solve(('Uz', 'Oy'))
                fb = float(np.max(ch.f_res))
                r.update(Ub=(rb['Uz'] - ra['Uz']) / CB_REF, Ob=(rb['Oy'] - ra['Oy']) / CB_REF)
            ch.Cb, ch.Cf = 0.0, 0.0
            r.update(t_res=float(ch.t_res), f_res=max(fa, fb, float(np.max(ch.f_res))), wall_res=float(ch.wall_res))
            if wants_bg(p):
                B, s = background(p)
                rw = ch.solve(('Uz', 'Oy'), rhs_extra=ch.background_rhs(Shifted(B, s), 1.0))
                r.update(Uw=rw['Uz'] - ra['Uz'], Ow=rw['Oy'] - ra['Oy'], bg_res=float(B.res))
            rows.append(r)
        out.update(rows[0] if len(rows) == 1 else dict(rows=rows))
        out['nsrc'] = int(L.src['X'].shape[1])
    out['time'] = round(time.time() - t0, 1)
    return out


def worker(p):
    f = CACHE / f"{ckey(p)}.json"
    if f.exists():
        return p['fig'], 'cached', 0.0
    try:
        r = run_case(p)
    except Exception as e:                  # keep the other cases going; the error is reported
        return p['fig'], f'FAILED {type(e).__name__}: {e}', 0.0
    tmp = f.with_suffix('.tmp')
    tmp.write_text(json.dumps(dict(params=p, result=r), default=float, indent=1))
    os.replace(tmp, f)
    return p['fig'], 'ok', r['time']


def table_worker(p):
    t = time.time()
    get_table(p)
    return round(time.time() - t, 1)


def bg_worker(p):
    t = time.time()
    background(p)
    return round(time.time() - t, 1)


def load_results():
    """Cached results of the current model version: a file whose name is not the current key of its own parameters
    was computed by an earlier version and is skipped."""
    out = []
    for f in sorted(CACHE.glob('*.json')):
        d = json.loads(f.read_text())
        if f.stem == ckey(d['params']):
            out.append(d)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--only', default='')
    ap.add_argument('--fresh', action='store_true')
    a = ap.parse_args()
    CACHE.mkdir(parents=True, exist_ok=True)
    cases = all_cases()
    if a.only:
        cases = [c for c in cases if c['fig'] in a.only.split(',')]
    if a.fresh:
        for c in cases:
            (CACHE / f"{ckey(c)}.json").unlink(missing_ok=True)
    todo = [c for c in cases if not (CACHE / f"{ckey(c)}.json").exists()]
    print(f"{len(cases)} cases, {len(todo)} to compute", flush=True)
    if not todo:
        return
    # ProcessPoolExecutor reports a worker killed by the system (e.g. out of memory) as BrokenProcessPool instead
    # of hanging; finished cases are cached, so a rerun resumes where this one stopped.
    from concurrent.futures import ProcessPoolExecutor, as_completed
    ctx = get_context('fork')
    tabs = {table_key(c): c for c in todo if c['h1'] is not None and not c.get('slit')}
    need = list(tabs.values())                       # built, or given the fibre-creep source, where missing
    if need:
        print(f"checking {len(need)} Green tables", flush=True)
        with ProcessPoolExecutor(a.workers, mp_context=ctx) as ex:
            for f in as_completed([ex.submit(table_worker, c) for c in need]):
                print(f"  table done ({f.result()} s)", flush=True)
    bgs = {(c['alpha'], c['gam'], c['beta'], round(float(c['h1'] + c['h2']), 9)): c for c in todo
           if c['h1'] is not None and not c.get('slit') and wants_bg(c)}
    if bgs:
        print(f"checking {len(bgs)} background flows", flush=True)
        with ProcessPoolExecutor(a.workers, mp_context=ctx) as ex:
            for f in as_completed([ex.submit(bg_worker, c) for c in bgs.values()]):
                print(f"  background done ({f.result()} s)", flush=True)
    # expensive cases first (large delta and wide channels have more sources)
    todo.sort(key=lambda c: -((c['h1'] or 0) + (c['h2'] or 0) + c['delta']))
    t0 = time.time()
    # spawned workers, recycled every 4 cases, bound the memory of the per-worker table cache
    # the widest channels need several GB each: one at a time with all BLAS threads, then the rest in parallel with
    # one thread each
    wide = [c for c in todo if (c['h1'] or 0) + (c['h2'] or 0) >= 7.9]
    rest = [c for c in todo if (c['h1'] or 0) + (c['h2'] or 0) < 7.9]
    i = 0
    for group, nw, nt in ((wide, 1, os.cpu_count() or 1), (rest, a.workers, 1)):
        if not group:
            continue
        for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
            os.environ[v] = str(nt)                   # inherited by the spawned workers
        with ProcessPoolExecutor(nw, mp_context=get_context('spawn'), max_tasks_per_child=4) as ex:
            futs = [ex.submit(worker, c) for c in group]
            for f in as_completed(futs):
                fig, st, dt = f.result()
                i += 1
                print(f"[{i}/{len(todo)}] {fig} {st} {dt} s (elapsed {round(time.time() - t0)} s)", flush=True)


if __name__ == '__main__':
    main()
