"""Validation and convergence numbers quoted in the paper (Tables of Sec. 4.1), recorded as \\val macros.

Run with `python3 scripts/rp.py run <slug> code/validation.py` (so that rp_agent.numbers.record finds the project).
Results are cached in figure_src/data/validation.json; pass --fresh to recompute.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from images import Floor                                     # noqa: E402
from solver import resistance, Thermophoresis, brock          # noqa: E402
import production as PR                                       # noqa: E402

ROOT = HERE.parent
OUT = ROOT / 'figure_src' / 'data' / 'validation.json'


def brenner(dz):
    """Brenner (1961) exact normal drag factor of a no-slip sphere at gap ratio dz = a/z0 from a rigid plane."""
    a = np.arccosh(1 / dz)
    s = 0.0
    for n in range(1, int(300 / a) + 2):
        k = n * (n + 1) / ((2 * n - 1) * (2 * n + 3))
        s += k * ((2 * np.sinh((2 * n + 1) * a) + (2 * n + 1) * np.sinh(2 * a))
                  / (4 * np.sinh((n + .5) * a) ** 2 - (2 * n + 1) ** 2 * np.sinh(a) ** 2) - 1)
    return 4 / 3 * np.sinh(a) * s


def compute():
    V = {}
    t = time.time()
    # 1. unbounded slip sphere (Basset), slip length 1/beta* = 0.2
    Fz = resistance(Floor('none'), 5.0, 3, 1, slip=0.2, U=(0, 0, 1))[1]
    V['basset'] = dict(present=-Fz / (6 * np.pi), exact=(5 + 2) / (5 + 3))
    # 2. Brock velocity (unbounded), default parameters
    s = Thermophoresis(Floor('none'), 5.0, 1.0, 10.0, Ct=0.1, Cm=0.05, N=3, mmax=1)
    V['brock'] = dict(present=-s.solve(('Uz',))['Uz'], exact=brock(10.0, 1.17, 0.1, 0.05))
    # 3. Brenner, a/z0 = 0.6 and 0.9
    for dz, key in ((0.6, 'brennerA'), (0.9, 'brennerB')):
        Fz = resistance(Floor('rigid'), 1 / dz, 28, 0, U=(0, 0, 1))[1]
        V[key] = dict(present=-Fz / (6 * np.pi), exact=brenner(dz), dz=dz)
    # 4. independent solver (skewed-descent project), stress-jump bed, a/z0 = 0.3, slip sphere beta* = 5
    fn = -resistance(Floor.faltas2021(0.5, 10, 0.1), 1 / 0.3, 14, 0, slip=0.2, U=(0, 0, 1))[1] / (6 * np.pi)
    V['indep'] = dict(present=fn, exact=1.227072250632855)
    # 5. Faltas et al. (2021), Table 2, far field a/z0 = 0.2 (drag normalised by the unbounded slip drag)
    Fz = resistance(Floor.faltas2021(0.5, 10, 0.1), 5.0, 14, 0, slip=0.2, U=(0, 0, 1))[1]
    V['faltas'] = dict(present=-Fz / (6 * np.pi * 7 / 8), exact=1.238774)
    # 6. Keh & Chen (2003), one wall, a/b = 0.8, k* = 10: insulated (Table 1) and isothermal (Table 2)
    for kb, key, ref in ((0.0, 'kehIns', 0.86845), (np.inf, 'kehIso', 1.00890)):
        s = Thermophoresis(Floor('rigid'), 1 / 0.8, kb, 10, N=18, mmax=4, d=(1, 0, 0))
        V[key] = dict(present=-s.solve(('Ux', 'Oy'))['Ux'] / brock(10), exact=ref)
    # 7. Keh & Chen (2003), Table 3: slit, insulated walls, k* = 0, a/b = 0.4
    from channel import Channel
    from walls import WallLayout
    b = 2.5
    L = WallLayout(0.0, b, b, floor=False, Y=20 * b, Z=20 * b, d0=0.3, grow=0.35, dmax=np.inf)
    ch = Channel(Floor('none'), 0.0, b, b, 1.0, 0.0, N=10, mmax=4, wall_thermal='insulated', layout=L)
    V['kehSlit'] = dict(present=-ch.solve(('Uz',))['Uz'] / brock(0.0), exact=0.98597)
    # 8. reciprocal symmetry of the channel resistance (side walls on the default bed), Fx(Uz) = Fz(Ux)
    import production as PR
    G = PR.get_table(dict(PR.BASE))
    # The rigid floor uses plain wall spacing: with the exact Blake images, foot-band sources sit almost on their
    # own images and the lateral (Ux) solution loses accuracy. Every production case has a Brinkman bed and uses
    # the foot band, which the Brinkman wall foot needs.
    plain = dict(d0=0.3, grow=0.35)
    for key, fl, green, lay in (('symRigid', Floor('rigid'), None, plain),
                                ('symBed', PR.floor_of(PR.BASE), G, PR.LAYOUT)):
        L = WallLayout(2.0, 2.0, 3.0, floor=True, Y=25, Z=27, dmax=np.inf, **lay)
        ch = Channel(fl, 2.0, 2.0, 3.0, 1.0, 0.0, N=10, mmax=4, layout=L, green=green)
        Fz = ch.resistance(U=(0, 0, 1))
        Fx = ch.resistance(U=(1, 0, 0))
        To = ch.resistance(Om=(0, 1, 0))
        V[key] = dict(present=Fz[0], exact=Fx[1], fzz=Fz[1] / (6 * np.pi), tyuz=Fz[2], fzoy=To[1])
    # 9. reciprocal identity (eq:reciprocal), bed-only default bed with bed creep, delta = 0.5
    V.update(recip())
    V.update(slip_mfs())
    V.update(faltas21_table1())
    V['time'] = round(time.time() - t, 1)
    return V


def recip():
    """Reciprocal identity with surface and fibre creep of the bed (C_f = FC C_s^b)."""
    from reciprocal_check import reciprocal_velocity
    r = reciprocal_velocity(PR.floor_of(PR.BASE), 1.5, 2.0, 10.0, 0.1, 0.05, 1.17, 1.17, Cf=PR.FC * 1.17)
    return {'recip': dict(present=-r['U_rec'] / r['U0'], exact=-r['U'] / r['U0'], Cf=PR.FC * 1.17)}


FALTAS21_T1B = {(0.6, 1): 1.9319, (0.6, 10): 2.19369, (0.4, 1): 1.52407, (0.4, 10): 1.60088, (0.2, 1): 1.22594}


def faltas21_table1():
    """Faltas et al. (2021), Table 1(b): converged drag W_t of a slip sphere (beta* = 5) moving normal to a
    stress-jump bed, sigma = 0.3, eta = 0.4, at a/d = 0.2, 0.4, 0.6 and alpha = 1, 10 (their convention,
    images.Floor.faltas2021), normalised by the unbounded slip drag. Present values at N = 14 and 20."""
    out = []
    for (dF, a), ref in FALTAS21_T1B.items():
        w = [-resistance(Floor.faltas2021(0.4, a, 0.3), 1 / dF, n, 0, slip=0.2, U=(0, 0, 1))[1] / (6 * np.pi * 7 / 8)
             for n in (14, 20)]
        out.append(dict(dF=dF, alpha=a, ref=ref, present=w[1], conv=abs(w[1] / w[0] - 1)))
    return {'faltas21': out}


def slip_mfs():
    """Slip sphere (beta* = 5) toward a rigid plane at a/z0 = 0.8: images against an independent MFS solver with
    Blake's closed-form image system (code/blake_mfs.py), which shares no code with the image solver."""
    from blake_mfs import drag
    Fz = resistance(Floor('rigid'), 1.25, 22, 0, slip=0.2, U=(0, 0, 1))[1]
    W, _ = drag(1.25, 0.2, 500, 1200)
    return {'slipMFS': dict(present=-Fz / (6 * np.pi * 7 / 8), exact=W)}


def main():
    if OUT.exists() and '--fresh' not in sys.argv:
        V = json.loads(OUT.read_text())
        new = {}
        if 'slipMFS' not in V:
            new.update(slip_mfs())
        if 'Cf' not in V.get('recip', {}):              # computed before the fibre creep was added
            new.update(recip())
        if 'faltas21' not in V:
            new.update(faltas21_table1())
        if new:
            V.update(new)
            OUT.write_text(json.dumps(V, indent=1, default=float))
    else:
        V = compute()
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(V, indent=1, default=float))
    from rp_agent.numbers import record
    names = dict(basset='Basset', brock='Brock', brennerA='BrennerA', brennerB='BrennerB', indep='Indep',
                 faltas='Faltas', kehIns='KehIns', kehIso='KehIso', kehSlit='KehSlit',
                 recip='Recip', slipMFS='SlipMFS')
    for k, n in names.items():
        v = V[k]
        record(f"Val{n}Present", v['present'], fmt="{:.6f}", desc=f"validation {k}: present")
        record(f"Val{n}Ref", v['exact'], fmt="{:.6f}", desc=f"validation {k}: reference")
        record(f"Val{n}Err", abs(v['present'] / v['exact'] - 1), fmt="{:.1e}", desc=f"validation {k}: rel. diff")
    F = V['faltas21']
    d = [abs(q['present'] / q['ref'] - 1) for q in F]
    record("FaltasTabMin", min(d), fmt="{:.1e}", desc="smallest rel. diff from Faltas et al. (2021) Table 1(b)")
    record("FaltasTabMax", max(d), fmt="{:.1e}", desc="largest rel. diff from Faltas et al. (2021) Table 1(b)")
    record("FaltasTabConv", max(q['conv'] for q in F), fmt="{:.0e}", desc="change of present W_t from N=14 to 20")
    for k, n in (('symRigid', 'Rigid'), ('symBed', 'Bed')):
        v = V[k]
        record(f"Sym{n}FxUz", v['present'], fmt="{:.4f}", desc=f"resistance Fx(Uz), {k}")
        record(f"Sym{n}FzUx", v['exact'], fmt="{:.4f}", desc=f"resistance Fz(Ux), {k}")
        record(f"Sym{n}Err", abs(v['present'] / v['exact'] - 1), fmt="{:.1e}", desc=f"symmetry error, {k}")
        record(f"Sym{n}TyUz", v['tyuz'], fmt="{:.4f}", desc=f"resistance Ty(Uz), {k}")
        record(f"Sym{n}FzOy", v['fzoy'], fmt="{:.4f}", desc=f"resistance Fz(Oy), {k}")
        record(f"Sym{n}ErrRot", abs(v['tyuz'] / v['fzoy'] - 1), fmt="{:.1e}", desc=f"rotation symmetry error, {k}")
    print(json.dumps(V, indent=1, default=float))


if __name__ == '__main__':
    main()
