"""Comparison with published tables (the two literature tables of Sec. 4.1).

Table "lit_normal": thermophoresis normal to an impermeable plane held at the far-field temperature profile, against
Faltas et al. (Faltas, Sherief, Allam, Nashwan & El-Sayed 2023, Phys. Rev. Fluids 8, 054102), solid-plate columns
(lambda -> infinity, C_hs = 0) of their Tables I and III.

Table "lit_parallel": thermophoresis parallel to one plane wall and along the median plane of a slit, against Keh &
Chen (2003, AIChE J. 49, 2283), Tables 1, 2 and 3 (C_t = C_m = 0). The single wall uses the plane image system of
the bed solver (the wall is the plane z = 0, gradient along x); the slit uses the wall collocation of the channel
solver with no bed.

The script writes the two tables to results/tables/*.tex (their values are typed in main.tex), records the largest differences
as \\val macros, and caches the computed values in figure_src/data/literature.json (pass --fresh to recompute).
Run with `python3 scripts/rp.py run <slug> code/literature.py`.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from images import Floor                    # noqa: E402
from solver import Thermophoresis, brock    # noqa: E402

ROOT = HERE.parent
OUT = ROOT / 'figure_src' / 'data' / 'literature.json'
TAB = ROOT / 'results' / 'tables'  # generated copies; the tables are typed in main.tex

# Faltas et al. (2023), solid plate (lambda -> inf), C_hs = 0
ES1 = {'a_over_z': [0.1, 0.3, 0.5, 0.7, 0.9],             # Table I, C_t* = 2 C_m* = 0.02
       0: [0.99938, 0.9833, 0.92103, 0.76455, 0.39821],
       10: [0.99968, 0.99165, 0.96265, 0.89844, 0.77318]}
ES3 = {'a_over_z': [0.2, 0.6, 0.8],                       # Table III, k* = 100, C_t* = 2 C_m*
       0.0: [0.998, 0.95175, 0.89311], 0.1: [0.99716, 0.92738, 0.82039],
       0.5: [0.99601, 0.88735, 0.69443], 1.0: [0.99563, 0.87438, 0.66105]}
# Keh & Chen (2003), C_t = C_m = 0
KC_AB = [0.2, 0.4, 0.6, 0.8, 0.9]
KC = {('one', 'ins'): {0: [0.99953, 0.99684, 0.99172, 0.98853, 0.99789],     # Table 1
                       10: [0.99828, 0.98640, 0.95251, 0.86845, 0.77441]},
      ('one', 'T0'): {0: [0.99853, 0.98840, 0.95922, 0.88358, 0.79405],      # Table 2
                      10: [0.99978, 0.99888, 0.99907, 1.00890, 1.03209]},
      ('slit', 'ins'): {0: [0.99796, 0.98597, 0.96339, 0.94684],             # Table 3
                        10: [0.99497, 0.96241, 0.88479, 0.74853]},
      ('slit', 'T0'): {0: [0.99586, 0.96931, 0.90602, 0.79069],
                       10: [0.99811, 0.98717, 0.96745, 0.95706]}}


def normal(kp, dz, Ct, Cm):
    """U/U0 of a sphere moving normal to a rigid plane held at the far-field profile (k_b -> inf), converged in N."""
    N = 16 if dz < 0.75 else 26
    s = Thermophoresis(Floor('rigid'), 1 / dz, np.inf, kp, Ct=Ct, Cm=Cm, N=N, mmax=1)
    return -s.solve(('Uz',))['Uz'] / brock(kp, 1.17, Ct, Cm)


def one_wall(kp, ab, wall):
    kb = 0.0 if wall == 'ins' else np.inf
    s = Thermophoresis(Floor('rigid'), 1 / ab, kb, kp, N=14 if ab < 0.7 else 20, mmax=4, d=(1, 0, 0))
    return -s.solve(('Ux', 'Oy'))['Ux'] / brock(kp)


def slit(kp, ab, wall):
    from channel import Channel
    from walls import WallLayout
    b = 1 / ab
    L = WallLayout(0.0, b, b, floor=False, Y=20 * b, Z=20 * b, d0=min(0.3, 0.6 * (b - 1)), grow=0.3, dmax=np.inf)
    ch = Channel(Floor('none'), 0.0, b, b, 1.0, kp, N=10 if ab < 0.7 else 14, mmax=4,
                 wall_thermal='insulated' if wall == 'ins' else 'T0', layout=L)
    return -ch.solve(('Uz',))['Uz'] / brock(kp)


def compute():
    V = {'normal1': {}, 'normal3': {}, 'parallel': {}}
    for kp in (0, 10):
        V['normal1'][str(kp)] = [normal(kp, dz, 0.02, 0.01) for dz in ES1['a_over_z']]
        print('normal k*', kp, V['normal1'][str(kp)], flush=True)
    for cm in (0.0, 0.1, 0.5, 1.0):
        V['normal3'][str(cm)] = [normal(100.0, dz, 2 * cm, cm) for dz in ES3['a_over_z']]
        print('normal Cm', cm, V['normal3'][str(cm)], flush=True)
    for (geo, wall), ref in KC.items():
        for kp in (0, 10):
            t = time.time()
            f = one_wall if geo == 'one' else slit
            V['parallel'][f'{geo}_{wall}_{kp}'] = [f(kp, ab, wall) for ab in KC_AB[:len(ref[kp])]]
            print(geo, wall, kp, V['parallel'][f'{geo}_{wall}_{kp}'], f'{time.time() - t:.0f} s', flush=True)
    return V


def rel(a, b):
    return abs(a - b) / abs(b)


def f5(x):
    return f'{x:.5f}'


def write_tables(V):
    TAB.mkdir(parents=True, exist_ok=True)
    errs = {'n': [], 'one': [], 'slit': [], 'slitwide': []}
    L = [r'\begin{tabular}{lcccc}', r'\toprule',
         r' & \multicolumn{2}{c}{$k^*=0$} & \multicolumn{2}{c}{$k^*=10$}\\',
         r'\cmidrule(lr){2-3}\cmidrule(lr){4-5}',
         r'$a/z_0$ & Faltas et al. & Present & Faltas et al. & Present\\', r'\midrule',
         r'\multicolumn{5}{l}{$C_t\Kn=2C_m\Kn=0.02$}\\']
    for i, dz in enumerate(ES1['a_over_z']):
        p0, p10 = V['normal1']['0'][i], V['normal1']['10'][i]
        errs['n'] += [rel(p0, ES1[0][i]), rel(p10, ES1[10][i])]
        L.append(f'{dz:g} & {ES1[0][i]:.5f} & {f5(p0)} & {ES1[10][i]:.5f} & {f5(p10)}\\\\')
    L += [r'\midrule', r' & \multicolumn{4}{c}{$k^*=100$, $C_t\Kn=2C_m\Kn$}\\',
          r'\cmidrule(lr){2-5}',
          r'$C_m\Kn$ & \multicolumn{2}{c}{$a/z_0=0.6$: Faltas et al., present} & '
          r'\multicolumn{2}{c}{$a/z_0=0.8$: Faltas et al., present}\\', r'\midrule']
    for cm in (0.0, 0.1, 0.5, 1.0):
        r, p = ES3[cm], V['normal3'][str(cm)]
        errs['n'] += [rel(a, b) for a, b in zip(p, r)]
        L.append(f'{cm:g} & {r[1]:.5f} & {f5(p[1])} & {r[2]:.5f} & {f5(p[2])}\\\\')
    L += [r'\bottomrule', r'\end{tabular}']
    (TAB / 'lit_normal.tex').write_text('\n'.join(L) + '\n')

    names = {('one', 'ins'): 'One insulated wall', ('one', 'T0'): 'One wall at the far-field temperature',
             ('slit', 'ins'): 'Slit, insulated walls', ('slit', 'T0'): 'Slit, walls at the far-field temperature'}
    L = [r'\begin{tabular}{lcccc}', r'\toprule',
         r' & \multicolumn{2}{c}{$k^*=0$} & \multicolumn{2}{c}{$k^*=10$}\\',
         r'\cmidrule(lr){2-3}\cmidrule(lr){4-5}',
         r'$a/b$ & Keh and Chen & Present & Keh and Chen & Present\\']
    for (geo, wall), ref in KC.items():
        L += [r'\midrule', rf'\multicolumn{{5}}{{l}}{{{names[(geo, wall)]}}}\\']
        for i, ab in enumerate(KC_AB[:len(ref[0])]):
            p0, p10 = V['parallel'][f'{geo}_{wall}_0'][i], V['parallel'][f'{geo}_{wall}_10'][i]
            errs['one' if geo == 'one' else 'slit'] += [rel(p0, ref[0][i]), rel(p10, ref[10][i])]
            if geo == 'slit' and ab < 0.7:
                errs['slitwide'] += [rel(p0, ref[0][i]), rel(p10, ref[10][i])]
            L.append(f'{ab:g} & {ref[0][i]:.5f} & {f5(p0)} & {ref[10][i]:.5f} & {f5(p10)}\\\\')
    L += [r'\bottomrule', r'\end{tabular}']
    (TAB / 'lit_parallel.tex').write_text('\n'.join(L) + '\n')
    return {k: max(v) for k, v in errs.items()}


def main():
    if OUT.exists() and '--fresh' not in sys.argv:
        V = json.loads(OUT.read_text())
    else:
        V = compute()
        OUT.write_text(json.dumps(V, indent=1))
    E = write_tables(V)
    print('largest relative differences', E)
    from rp_agent.numbers import record
    record('LitNormalErr', E['n'], fmt='{:.0e}', desc='largest relative difference from Faltas et al. (2023), Tables I and III')
    record('LitOneWallErr', E['one'], fmt='{:.0e}', desc='largest relative difference from Keh and Chen (2003), Tables 1 and 2')
    record('LitSlitErrWide', E['slitwide'], fmt='{:.0e}', desc='largest relative difference from Keh and Chen (2003), Table 3, a/b <= 0.6')
    record('LitSlitErr', E['slit'], fmt='{:.0e}', desc='largest relative difference from Keh and Chen (2003), Table 3')


if __name__ == '__main__':
    main()
