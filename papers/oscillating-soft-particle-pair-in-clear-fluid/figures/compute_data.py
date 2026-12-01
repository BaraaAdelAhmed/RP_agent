"""Compute every data set used in the figures and tables (run from this folder: python3 compute_data.py [name ...]).
All quantities are the impedances Z (F_k = -sum_j Z_kj U_j, normalised by 6 pi mu b1) of osc_pair.py."""
import sys, os, time
import numpy as np
from multiprocessing import Pool
from osc_pair import impedance, single_Z, Pair

os.makedirs('data', exist_ok=True)
SOLID_A = 1 / (1 + 1e-6)
BASE = dict(a1=0.5, a2=0.5, b2=1.0, alD1=10.0, alD2=10.0, phi1=0.9, phi2=0.9, lam1=0.0, lam2=0.0, xi=0.0)
SOLID = dict(BASE, a1=SOLID_A, a2=SOLID_A)


def Nsel(d):
    return 20 if d <= 0.8 else 32


def job(args):
    Wo, d, kw = args
    try:
        return impedance(Wo, d, N=Nsel(d), **kw)
    except Exception as e:
        print('fail', Wo, d, e, flush=True)
        return np.full((2, 2), np.nan + 0j)


def run(tasks):
    with Pool(4) as p:
        return np.array(p.map(job, tasks, chunksize=4))


def iso(Wo, kw):
    k = {x: kw[x] for x in ('a1', 'alD1', 'phi1', 'lam1', 'xi')}
    return single_Z(Wo, **k)


def d_isolated():
    Wo = np.logspace(-2, 2, 241)
    out = {'Wo': Wo}
    for al in [3, 10, 30, 100]:
        out['al%d' % al] = np.array([iso(w, dict(BASE, alD1=al)) for w in Wo])
    out['solid'] = np.array([iso(w, SOLID) for w in Wo])
    out['core'] = np.array([iso(w, dict(SOLID, a1=0.5 * SOLID_A)) for w in Wo]) # bare core radius 0.5
    np.savez('data/isolated.npz', **out)


def d_delta():
    dl = np.linspace(0.02, 0.99, 121); Wos = [0.3, 1, 3, 6]
    out = {'delta': dl, 'Wos': np.array(Wos)}
    for nm, kw in [('soft', BASE), ('solid', SOLID)]:
        Z = run([(w, d, kw) for w in Wos for d in dl])
        out[nm] = Z.reshape(len(Wos), len(dl), 2, 2)
        out[nm + '_iso'] = np.array([iso(w, kw) for w in Wos])
    np.savez('data/vs_delta.npz', **out)


def d_wo():
    Wo = np.logspace(-1.5, 2, 201); ds = [0.5, 0.8, 0.95]
    out = {'Wo': Wo, 'ds': np.array(ds)}
    for nm, kw in [('soft', BASE), ('solid', SOLID)]:
        Z = run([(w, d, kw) for d in ds for w in Wo])
        out[nm] = Z.reshape(len(ds), len(Wo), 2, 2)
        out[nm + '_iso'] = np.array([iso(w, kw) for w in Wo])
    np.savez('data/vs_wo.npz', **out)


def m12(Wo, d, kw):
    return -9 * impedance(Wo, d, N=Nsel(d), **kw)[0, 1].imag / Wo**2


def crossing(args):
    """first Womersley number at which the mutual added-mass coefficient C12 changes sign (scan, then bisection)."""
    gap, kw = args
    d = 2.0 / (2.0 + gap)
    grid = np.logspace(np.log10(0.05), np.log10(8.0), 41)
    vals = [m12(w, d, kw) for w in grid]
    i = next((i for i in range(40) if np.sign(vals[i]) != np.sign(vals[i + 1])), None)
    if i is None:
        return np.nan
    lo, hi, flo = grid[i], grid[i + 1], vals[i]
    for _ in range(40):
        mid = np.sqrt(lo * hi); fm = m12(mid, d, kw)
        if np.sign(fm) == np.sign(flo):
            lo, flo = mid, fm
        else:
            hi = mid
        if hi / lo < 1 + 1e-6:
            break
    return np.sqrt(lo * hi)


def d_crossover():
    gaps = np.logspace(-2, 1, 31)
    out = {'gap': gaps}
    for nm, kw in [('soft', BASE), ('solid', SOLID), ('soft3', dict(BASE, alD1=3, alD2=3)),
                   ('soft30', dict(BASE, alD1=30, alD2=30))]:
        with Pool(4) as p:
            out[nm] = np.array(p.map(crossing, [(g, kw) for g in gaps]))
        print(nm, out[nm], flush=True)
    np.savez('data/crossover.npz', **out)


def d_shell():
    Wo = np.logspace(-1.5, 2, 201); d = 0.8
    out = {'Wo': Wo}
    sets = {'al%d' % a: dict(BASE, alD1=a, alD2=a) for a in [3, 10, 30, 100]}
    sets.update({'ab%02d' % int(10 * r): dict(BASE, a1=r, a2=r) for r in [0.3, 0.6, 0.9]})
    for nm, kw in sets.items():
        out[nm] = run([(w, d, kw) for w in Wo])
        out[nm + '_iso'] = np.array([iso(w, kw) for w in Wo])
    np.savez('data/shell.npz', **out)


def d_slipjump():
    Wo = np.logspace(-1.5, 2, 201); d = 0.8
    out = {'Wo': Wo}
    sets = {}
    for lam in [0, 0.1, 1, 1e6]:
        sets['lam%g' % lam] = dict(BASE, alD1=3, alD2=3, a1=0.8, a2=0.8, lam1=lam, lam2=lam)
    for xi in [-0.3, 0.0, 0.3]:
        sets['xi%g' % xi] = dict(BASE, xi=xi)
    for nm, kw in sets.items():
        out[nm] = run([(w, d, kw) for w in Wo])
        out[nm + '_iso'] = np.array([iso(w, kw) for w in Wo])
        print(nm, 'min Re Ziso', out[nm + '_iso'].real.min(), flush=True)
    np.savez('data/slipjump.npz', **out)


def d_map():
    Wo = np.logspace(-1, 2, 46); al = np.logspace(0, 2.5, 41); d = 0.8
    Z = run([(w, d, dict(BASE, alD1=a, alD2=a)) for a in al for w in Wo]).reshape(len(al), len(Wo), 2, 2)
    np.savez('data/map.npz', Wo=Wo, al=al, Z=Z)


def d_convergence():
    kw = dict(BASE, a2=1.0, b2=2.0, alD2=5.0, lam1=1.0, lam2=1.0, xi=0.1)
    out = {}
    for Wo in [1.0, 10.0]:
        for d in [0.5, 0.8, 0.95, 0.99]:
            Ns = list(range(4, 61, 2))
            Z = np.array([impedance(Wo, d, N=N, **kw) for N in Ns])
            out['Wo%g_d%g' % (Wo, d)] = Z
            out['Ns'] = np.array(Ns)
            print(Wo, d, Z[-1, 0], flush=True)
    np.savez('data/convergence.npz', **out)


ALL = dict(isolated=d_isolated, delta=d_delta, wo=d_wo, crossover=d_crossover, shell=d_shell,
           slipjump=d_slipjump, map=d_map, convergence=d_convergence)

if __name__ == '__main__':
    names = sys.argv[1:] or list(ALL)
    for n in names:
        t = time.time(); ALL[n](); print('done', n, '%.0fs' % (time.time() - t), flush=True)


def psi_field(P, X, Zc):
    """stream function amplitude on a grid (X radial, Zc axial; origin O1); core regions get the rigid value."""
    from osc_pair import mode, G, EXT, SHELL
    out = np.zeros(X.shape, complex)
    cen = [0.0, P.h]
    for idx in np.ndindex(X.shape):
        x, z = X[idx], Zc[idx]
        r = [np.hypot(x, z - c) for c in cen]
        th = [np.arctan2(x, z - c) for c in cen]
        inside = None
        for k in range(2):
            if r[k] < P.b[k]:
                inside = k
        if inside is None:
            s = 0
            for m in range(2):
                for ti, kd in enumerate(EXT):
                    for n in range(2, P.N + 2):
                        s += P.x[P.idx(m, 4 + ti, n)] * mode(kd, n, r[m], P.lam, P.b[m])[0] * G(n, np.cos(th[m]))
            out[idx] = s
        else:
            k = inside
            if r[k] < P.a[k]:
                out[idx] = -P.U[k] * r[k]**2 * G(2, np.cos(th[k]))
            else:
                s = 0
                for ti, kd in enumerate(SHELL):
                    for n in range(2, P.N + 2):
                        s += P.x[P.idx(k, ti, n)] * mode(kd, n, r[k], P.al[k], P.rref(kd, k))[0] * G(n, np.cos(th[k]))
                out[idx] = s
    return out


def stream_job(args):
    Wo, U2 = args
    P = Pair(Wo, 0.8, N=20, **BASE); P.solve([1.0, U2])
    x = np.linspace(1e-3, 2.6, 90); z = np.linspace(-2.4, P.h + 2.4, 170)
    X, Zc = np.meshgrid(x, z)
    return psi_field(P, X, Zc), X, Zc, P.h


def d_stream():
    cases = [(0.5, 1.0), (5.0, 1.0), (0.5, -1.0), (5.0, -1.0)]
    with Pool(4) as p:
        res = p.map(stream_job, cases)
    out = {}
    for i, (c, r) in enumerate(zip(cases, res)):
        out['psi%d' % i] = r[0]; out['X'] = r[1]; out['Z'] = r[2]; out['h'] = r[3]
    out['cases'] = np.array(cases)
    np.savez('data/stream.npz', **out)


ALL['stream'] = d_stream


def d_farfield():
    """isolated dipole strengths D(Wo) for the far-field law, Eq. (farfield), for the base soft and rigid particles."""
    from osc_pair import Pair
    out = {}
    for nm, kw in [('soft', BASE), ('solid', SOLID)]:
        Ds = []
        for Wo in [0.3, 1, 3, 6]:
            P = Pair(Wo, 0.5, single=True, N=4, **{k: v for k, v in kw.items() if k.endswith('1')})
            P.solve([1.0, 0.0])
            Ds.append(P.x[P.idx(0, 4, 2)] * 1.0)   # dipole coefficient of r^{-1} G_2 (R_1 = 1)
        out[nm] = np.array(Ds)
    out['Wos'] = np.array([0.3, 1, 3, 6])
    np.savez('data/farfield.npz', **out)


ALL['farfield'] = d_farfield
