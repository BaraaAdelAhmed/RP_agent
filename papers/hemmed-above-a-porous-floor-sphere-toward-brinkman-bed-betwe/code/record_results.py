"""Numbers quoted in the Results and Conclusion, recorded as \\val macros from the production cache (code/production.py)
and from a few bed-only solves (the far-field thermal-image check). Run with
`python3 scripts/rp.py run <slug> code/record_results.py`."""
import numpy as np

import production as PR
from solver import Thermophoresis, brock
from rp_agent.numbers import record

CB = PR.CB_REF


def table():
    cache = {PR.ckey(r['params']): r['result'] for r in PR.load_results()}
    return [(c, cache[PR.ckey(c)]) for c in PR.all_cases() if PR.ckey(c) in cache]


R = table()


def get(fig=None, **kw):
    out = []
    for p, r in R:
        if fig and p['fig'] != fig:
            continue
        ok = True
        for k, v in kw.items():
            pv = p.get(k)
            if v is None:
                ok &= pv is None
            elif pv is None:
                ok = False
            else:
                ok &= abs(pv - v) < 1e-9
        if ok:
            out.append(r)
    if len(out) != 1:
        raise KeyError(f"{fig} {kw}: {len(out)} matches")
    return out[0]


def parts(r):
    ua = -r['Ua'] / r['U0']
    ub = -CB * r['Ub'] / r['U0']
    return ua, ub, ua + ub


def full(r, cw=CB):
    """U* with the wall creep C_s^w = cw added (channel cases with a background flow)."""
    return parts(r)[2] - cw * r['Uw'] / r['U0']


def rec(name, v, fmt="{:.3f}", desc=""):
    record(name, float(v), fmt=fmt, desc=desc)


# --- P1: permeability, near contact (delta = 0.05) with walls (h = 2) and bed only
for a, n in ((1.0, 'One'), (10.0, 'Ten'), (1000.0, 'Rigid')):
    rec(f"PoneWall{n}", parts(get('P1', alpha=a, delta=0.05, h1=2.0))[2], desc=f"U*, alpha={a}, delta=0.05, h=2")
    rec(f"PoneBed{n}", parts(get('P1', alpha=a, delta=0.05, h1=None))[2], desc=f"U*, alpha={a}, delta=0.05, bed only")

# --- P2: bed conductivity at delta = 0.05 (h = 2), with the split into U_a* and the bed-creep share
for kb, n in ((0.1, 'Low'), (10.0, 'High')):
    ua, ub, u = parts(get('P2', kb=kb, delta=0.05))
    rec(f"PtwoU{n}", u, desc=f"U*, k_b*={kb}, delta=0.05")
    rec(f"PtwoUa{n}", ua, desc=f"U_a*, k_b*={kb}, delta=0.05")
    rec(f"PtwoCreep{n}", ub, fmt="{:.3f}", desc=f"C_s^b U_b*, k_b*={kb}, delta=0.05")

# --- far-field thermal image: U*(k_b*) - U*(1) against A R_T / (4 h^3), bed only, no creep
p = PR.BASE
c = p['Ct']
A = (1 / p['kp'] - 1 + c) / (1 + 2 * c + 2 / p['kp'])
rec("DipoleA", A, desc="dipole coefficient A of the particle's temperature disturbance")
fl = PR.floor_of(p)
U0 = brock(p['kp'], p['Cs'], p['Ct'], p['Cm'])
for h, n in ((4.0, 'Four'), (6.0, 'Six')):
    u = {}
    for kb in (0.1, 1.0):
        s = Thermophoresis(fl, h, kb, p['kp'], Ct=c, Cm=p['Cm'], Cs=p['Cs'], Cb=0.0, N=10, mmax=1)
        u[kb] = -s.solve(('Uz',))['Uz'] / U0
    RT = (1 - 0.1) / (1 + 0.1)
    rec(f"ImageNum{n}", u[0.1] - u[1.0], fmt="{:.2e}", desc=f"U*(k_b*=0.1) - U*(1), bed only, h={h}")
    rec(f"ImageFormula{n}", A * RT / (4 * h ** 3), fmt="{:.2e}", desc=f"A R_T/(4h^3), k_b*=0.1, h={h}")

# --- P3: channel width near contact; creep screening by the walls
for w, n in ((1.5, 'Narrow'), (5.0, 'Wide')):
    ua, ub, u = parts(get('P3', delta=0.05, h1=w))
    rec(f"PthreeU{n}", u, desc=f"U*, h1=h2={w}, delta=0.05")
    rec(f"PthreeCreep{n}", ub, desc=f"C_s^b U_b*, h1=h2={w}, delta=0.05")
ua, ub, u = parts(get('P1', alpha=10.0, delta=0.05, h1=None))
rec("PthreeUNone", u, desc="U*, no walls, delta=0.05")
rec("PthreeCreepNone", ub, desc="C_s^b U_b*, no walls, delta=0.05")
for w, n in ((1.5, 'Narrow'),):
    rec(f"PthreeUaOne{n}", parts(get('P3', delta=1.0, h1=w))[0], desc=f"U_a*, h1=h2={w}, delta=1")
rec("PthreeUaOneNone", parts(get('P1', alpha=10.0, delta=1.0, h1=None))[0], desc="U_a*, no walls, delta=1")
# slit values (no bed)
for w, n in ((1.5, 'Narrow'), (2.0, 'Default'), (5.0, 'Wide')):
    rec(f"Slit{n}", parts(get('SLIT', h1=w))[2], fmt="{:.4f}", desc=f"U*, slit h1=h2={w}, no bed")

# --- interaction of bed and walls (creative angle 3): U*_full - U*_bed - U*_slit + 1, h = 2
for d, n in ((0.2, 'Close'), (1.0, 'One'), (3.0, 'Three')):
    full = parts(get('P1', alpha=10.0, delta=d, h1=2.0))[2]
    bed = parts(get('P1', alpha=10.0, delta=d, h1=None))[2]
    slit = parts(get('SLIT', h1=2.0))[2]
    rec(f"Interact{n}", full - bed - slit + 1.0, fmt="{:+.3f}", desc=f"interaction term, delta={d}, h=2")

# --- P5: stress-jump coefficient near contact
for b, n in ((-0.95, 'MinusOne'), (-0.5, 'MinusHalf'), (0.0, 'Zero'), (1.0, 'One')):
    try:
        rec(f"PfiveU{n}", parts(get('P5', beta=b, delta=0.05))[2], desc=f"U*, beta={b}, delta=0.05")
    except KeyError:
        pass

# --- P7: bed creep share near contact (default C_s^b = 1.17) and for C_s^b = 2
ua, ub, u = parts(get('P1', alpha=10.0, delta=0.05, h1=2.0))
rec("PsevenUa", ua, desc="U_a*, delta=0.05, h=2")
rec("PsevenU", u, desc="U*, C_s^b=1.17, delta=0.05, h=2")
rec("PsevenUtwo", ua + 2.0 / CB * ub, desc="U*, C_s^b=2, delta=0.05, h=2")

rec("PsevenArrest", ua / (-ub / CB), fmt="{:.1f}", desc="C_s^b that stops the particle, delta=0.05, h=2")

# --- P6: particle conductivity at delta = 0.2, the creep-free part and the bed-creep share at the ends
rows = get('P6', delta=0.2)['rows']
for row, n in ((min(rows, key=lambda q: q['kp']), 'Low'), (max(rows, key=lambda q: q['kp']), 'High')):
    rec(f"PsixUa{n}", -row['Ua'] / row['U0'], desc=f"U_a*, k*={row['kp']:g}, delta=0.2")
    rec(f"PsixCreep{n}", -CB * row['Ub'] / row['U0'], fmt="{:+.3f}", desc=f"C_s^b U_b*, k*={row['kp']:g}, delta=0.2")

# --- P8: wall creep on the axis (h = 2)
r = get('P8', delta=10.0, h1=2.0)
uw = -r['Uw'] / r['U0']
rec("PeightUw", uw, fmt="{:.2f}", desc="U_w* per unit C_s^w on the axis, delta=10, h=2")
rec("PeightTot", parts(r)[2] + CB * uw, fmt="{:.2f}", desc="U_tot* with C_s^w=1.17, axis, delta=10")
r = get('P8', delta=0.05, h1=2.0)
rec("PeightUwClose", -r['Uw'] / r['U0'], fmt="{:.2f}", desc="U_w* per unit C_s^w on the axis, delta=0.05")

# --- arrest near the walls (W = 6): smallest positive C_s^w* over the computed positions, per delta
for d, n in ((1.0, 'One'), (3.0, 'Three')):
    best = np.inf
    for p_, r_ in R:
        if p_['fig'] == 'P4' and abs(p_['delta'] - d) < 1e-9 and abs(p_['h1'] + p_['h2'] - 6.0) < 1e-9:
            uw = -r_['Uw'] / r_['U0']
            if uw < 0:
                best = min(best, parts(r_)[2] / (-uw))
    if np.isfinite(best):
        rec(f"Arrest{n}", best, fmt="{:.2f}", desc=f"smallest arresting C_s^w, W=6, delta={d}")

# --- convergence (CONV): spread in N = 8..14 and the change with the fine layout
for d, n in ((0.2, 'Close'), (1.0, 'One')):
    us = [parts(r_)[2] for p_, r_ in R if p_['fig'] == 'CONV' and abs(p_['delta'] - d) < 1e-9
          and p_.get('lay') != 'b']
    rec(f"ConvN{n}", max(us) - min(us), fmt="{:.0e}", desc=f"spread of U* over N=8..14, delta={d}")
    a_ = [parts(r_)[2] for p_, r_ in R if p_['fig'] == 'CONV' and abs(p_['delta'] - d) < 1e-9 and p_.get('N') == 12
          and p_.get('lay') != 'b']
    b_ = [parts(r_)[2] for p_, r_ in R if p_['fig'] == 'CONV' and abs(p_['delta'] - d) < 1e-9 and p_.get('lay') == 'b']
    rec(f"ConvLay{n}", abs(b_[0] - a_[0]), fmt="{:.1e}", desc=f"change of U* with the fine wall layout, delta={d}")
# --- non-monotonic approach above the most permeable bed (alpha = 1, bed alone): minimum of U* and U_a* at contact
pr = sorted([(p_['delta'], parts(r_)) for p_, r_ in R if p_['fig'] == 'P1' and p_['alpha'] == 1.0 and p_['h1'] is None])
dmin, (_, _, umin) = min(pr, key=lambda q: q[1][2])
rec("PoneBedOneMin", umin, desc="smallest U* above the bed alone, alpha = 1 (computed grid)")
rec("PoneBedOneMinDelta", dmin, fmt="{:.2f}", desc="gap of the smallest U*, alpha = 1, bed alone (computed grid)")
rec("PoneBedOneUa", pr[0][1][0], desc="U_a* above the bed alone, alpha = 1, delta = 0.05")

# --- delta = 0.2 counterparts of the near-contact numbers (gap of several mean free paths for the default particle)
for a, n in ((1.0, 'One'), (10.0, 'Ten'), (1000.0, 'Rigid')):
    rec(f"PoneWall{n}Pt", parts(get('P1', alpha=a, delta=0.2, h1=2.0))[2], desc=f"U*, alpha={a}, delta=0.2, h=2")
for kb, n in ((0.1, 'Low'), (10.0, 'High')):
    rec(f"PtwoU{n}Pt", parts(get('P2', kb=kb, delta=0.2))[2], desc=f"U*, k_b*={kb}, delta=0.2")
rec("PthreeUNarrowPt", parts(get('P3', delta=0.2, h1=1.5))[2], desc="U*, h1=h2=1.5, delta=0.2")
rec("PthreeUNonePt", parts(get('P1', alpha=10.0, delta=0.2, h1=None))[2], desc="U*, no walls, delta=0.2")
rec("PfiveUMinusOnePt", parts(get('P5', beta=-0.95, delta=0.2))[2], desc="U*, beta=-0.95, delta=0.2")
ua, ub, u = parts(get('P1', alpha=10.0, delta=0.2, h1=2.0))
rec("PsevenArrestPt", ua / (-ub / CB), fmt="{:.1f}", desc="C_s^b that stops the particle, delta=0.2, h=2")

# --- convergence at the smallest gap (delta = 0.05, h = 2): spread over N = 8..16 and the fine-layout change
us = [parts(r_)[2] for p_, r_ in R if p_['fig'] == 'CONV' and abs(p_['delta'] - 0.05) < 1e-9 and p_.get('lay') != 'b']
rec("ConvNContact", max(us) - min(us), fmt="{:.0e}", desc="spread of U* over N=8..16, delta=0.05")
a_ = [parts(r_)[2] for p_, r_ in R if p_['fig'] == 'CONV' and abs(p_['delta'] - 0.05) < 1e-9 and p_.get('N') == 14
      and p_.get('lay') != 'b']
b_ = [parts(r_)[2] for p_, r_ in R if p_['fig'] == 'CONV' and abs(p_['delta'] - 0.05) < 1e-9 and p_.get('lay') == 'b']
rec("ConvLayContact", abs(b_[0] - a_[0]), fmt="{:.1e}", desc="change of U* with the fine wall layout, delta=0.05")
print("recorded")


# --- quantities read off the figures, computed here so that the text quotes recorded values
# P4: largest relative change of U* (no wall creep) across the channel, over W and delta
dev = 0.0
for W in (4.0, 6.0):
    for d in (0.2, 0.5, 1.0, 3.0):
        prs = [(p_, r_) for p_, r_ in R if p_['fig'] == 'P4' and abs(p_['delta'] - d) < 1e-9
               and abs(p_['h1'] + p_['h2'] - W) < 1e-9]
        cen = [parts(r_)[2] for p_, r_ in prs if abs(p_['h1'] - W / 2) < 1e-9][0]
        dev = max(dev, max(abs(parts(r_)[2] / cen - 1) for _, r_ in prs))
rec("PfourMaxDev", 100 * dev, fmt="{:.1f}", desc="largest change of U* across the channel, per cent")


def crossing(xs, ys):
    """First zero of ys (linear interpolation), or nan."""
    for i in range(len(xs) - 1):
        if ys[i] == 0 or ys[i] * ys[i + 1] < 0:
            return xs[i] - ys[i] * (xs[i + 1] - xs[i]) / (ys[i + 1] - ys[i])
    return float('nan')


# P3: gap at which the wall factor U*/U*_bed crosses unity, h1 = h2 = 1.5 (interpolated in log delta)
bed = {p_['delta']: parts(r_)[2] for p_, r_ in R if p_['fig'] == 'P1' and p_['alpha'] == 10.0 and p_['h1'] is None}
nar = {p_['delta']: parts(r_)[2] for p_, r_ in R if p_['fig'] == 'P3' and p_['h1'] == 1.5}
ds = sorted(set(bed) & set(nar))
lx = crossing(np.log(ds), [nar[d] / bed[d] - 1 for d in ds])
rec("PthreeCross", float(np.exp(lx)), fmt="{:.2f}", desc="delta where U*/U*_bed = 1, h1 = h2 = 1.5")

# wall-creep reversal in W = 6: distance of the sphere centre from the nearer wall where U_w* = 0
for d, n in ((1.0, 'One'), (3.0, 'Three')):
    prs = sorted([(p_['h1'] - 3.0, -r_['Uw'] / r_['U0']) for p_, r_ in R if p_['fig'] == 'P4'
                  and abs(p_['delta'] - d) < 1e-9 and abs(p_['h1'] + p_['h2'] - 6.0) < 1e-9])
    xc0 = crossing([q[0] for q in prs], [q[1] for q in prs])
    rec(f"ReverseWall{n}", 3.0 - xc0, fmt="{:.2f}", desc=f"centre-to-wall distance of the U_w* reversal, W=6, delta={d}")

# P6: particle conductivity of the maximum of U* at delta = 0.2
rows = get('P6', delta=0.2)['rows']
fine = sorted(get('P6F', delta=0.2)['rows'], key=lambda q: q['kp'])
lk = np.log([q['kp'] for q in fine])
us = np.array([-(q['Ua'] + CB * q['Ub']) / q['U0'] for q in fine])
i = int(np.argmax(us))
sl = slice(max(i - 2, 0), min(i + 3, len(us)))
c2, c1, _ = np.polyfit(lk[sl], us[sl], 2)                 # parabola in log k* through the points around the peak
rec("PsixKmax", float(np.exp(-c1 / (2 * c2))), fmt="{:.1f}", desc="k* at the maximum of U*, delta = 0.2 (refined)")
rec("PsixUmax", float(us.max()), desc="largest U* over k*, delta = 0.2")

# background flow: vertical velocity on the axis at z = 0.25 a (W = 4, per unit C_s^w)
B, _ = PR.background(dict(PR.BASE, h1=2.0, h2=2.0))
u, _ = B.velocity(np.array([[0.0], [0.25]]), grad=False)
rec("BgCore", float(u[1, 0]), fmt="{:.3f}", desc="v_z^w / C_s^w on the axis at z = 0.25a, W = 4")
# Knudsen number, bed alone (P9 and the default P1 bed-alone row): U* at delta = 0.05
from scipy.interpolate import PchipInterpolator


def family(fig, **kw):
    """All (params, result) of one figure family, every gap."""
    out = []
    for p, r in R:
        if p['fig'] != fig:
            continue
        if all((p.get(k) is None) if v is None else (p.get(k) is not None and abs(p[k] - v) < 1e-9)
               for k, v in kw.items()):
            out.append((p, r))
    return out


def u_at(rows, d):
    r = [q for p, q in rows if abs(p['delta'] - d) < 1e-9][0]
    return -(r['Ua'] + CB * r['Ub']) / r['U0'], -CB * r['Ub'] / r['U0']


for kn, n in ((0.01, 'Low'), (0.2, 'High')):
    rows = family('P9', Ct=round(2.18 * kn, 6), h1=None)
    if rows:
        u, c = u_at(rows, 0.05)
        rec(f"Kn{n}U", u, fmt="{:.3f}", desc=f"U*, bed alone, delta=0.05, Kn={kn}")
        rec(f"Kn{n}Creep", c, fmt="{:.3f}", desc=f"C_s^b U_b*, bed alone, delta=0.05, Kn={kn}")
u, c = u_at(family('P1', alpha=10.0, h1=None), 0.05)
rec("KnDefCreep", c, fmt="{:.3f}", desc="C_s^b U_b*, bed alone, delta=0.05, default Kn")


def extra_time(rows, x0=10.0):
    """(tau - tau_inf) U0/a from delta = x0 to 0.05: integral of (1/U* - 1) d delta (PCHIP in log delta)."""
    rows = sorted(rows, key=lambda t: t[0]['delta'])
    xs = np.array([p['delta'] for p, _ in rows])
    ys = np.array([-(r['Ua'] + CB * r['Ub']) / r['U0'] for _, r in rows])
    f = PchipInterpolator(np.log(xs), 1 / ys)
    lg = np.linspace(np.log(xs[0]), np.log(x0), 2000)
    g = (f(lg) - 1) * np.exp(lg)
    return float(np.sum(0.5 * (g[1:] + g[:-1]) * np.diff(lg)))


for a, n in ((1.0, 'One'), (10.0, 'Ten'), (1000.0, 'Rigid')):
    rec(f"Time{n}", extra_time(family('P1', alpha=a, h1=2.0)), fmt="{:.2f}",
        desc=f"(tau - tau_inf) U0/a from delta=10 to 0.05, channel h=2, alpha={a:g}")
for kb, n in ((0.1, 'Low'), (10.0, 'High')):
    rec(f"TimeKb{n}", extra_time(family('P2', kb=kb, h1=2.0)), fmt="{:.2f}",
        desc=f"(tau - tau_inf) U0/a from delta=10 to 0.05, channel h=2, k_b*={kb:g}")

# --- revision: wall creep on (C_s^w = 1.17), the gap delta = 0.2, fibre creep, wide channels, insulated walls
def ext_time(rows, f, x0=10.0, x1=0.2):
    rows = sorted(rows, key=lambda t: t[0]['delta'])
    xs = np.array([p['delta'] for p, _ in rows])
    ys = np.array([f(r) for _, r in rows])
    g_ = PchipInterpolator(np.log(xs), 1 / ys)
    lg = np.linspace(np.log(x1), np.log(x0), 2000)
    g = (g_(lg) - 1) * np.exp(lg)
    return float(np.sum(0.5 * (g[1:] + g[:-1]) * np.diff(lg)))


for a, n in ((1.0, 'One'), (10.0, 'Ten'), (1000.0, 'Rigid')):
    r = get('P1', alpha=a, delta=0.2, h1=2.0)
    rec(f"WcWall{n}", full(r), desc=f"U* with C_s^w=1.17, alpha={a}, delta=0.2, h=2")
    rec(f"WcTime{n}", ext_time(family('P1', alpha=a, h1=2.0), full), fmt="{:.2f}",
        desc=f"(tau - tau_inf) U0/a from delta=10 to 0.2 with wall creep, alpha={a:g}")
    rec(f"NoWcTime{n}", ext_time(family('P1', alpha=a, h1=2.0), lambda q: parts(q)[2]), fmt="{:.2f}",
        desc=f"(tau - tau_inf) U0/a from delta=10 to 0.2 without wall creep, alpha={a:g}")
r = get('P1', alpha=10.0, delta=0.2, h1=2.0)
ua, ub, u = parts(r)
uw = -r['Uw'] / r['U0']
rec("WcUa", ua, desc="U_a*, alpha=10, delta=0.2, h=2")
rec("WcBed", ub, fmt="{:+.3f}", desc="C_s^b U_b* (surface + fibre), delta=0.2, h=2")
rec("WcSurf", -CB * r['Ubs'] / r['U0'], fmt="{:+.4f}", desc="surface bed creep share, delta=0.2, h=2")
rec("WcFibre", -CB * PR.FC * r['Uf'] / r['U0'], fmt="{:+.3f}", desc="fibre bed creep share, delta=0.2, h=2")
rec("WcWall", CB * uw, fmt="{:+.3f}", desc="C_s^w U_w*, delta=0.2, h=2")
rec("WcPerUnit", uw, desc="U_w* per unit C_s^w, delta=0.2, h=2")
rec("WcTotal", u + CB * uw, desc="U* with all creeps, delta=0.2, h=2")
rec("WcArrestWall", u / (-uw), fmt="{:.2f}", desc="C_s^w that stops the particle on the axis, delta=0.2, h=2")
rec("WcArrestBed", ua / (-ub / CB), fmt="{:.1f}", desc="C_s^b that stops it, delta=0.2, h=2, no wall creep")
r1 = get('P1', alpha=10.0, delta=1.0, h1=2.0)
rec("WcTotalOne", full(r1), desc="U* with all creeps, delta=1, h=2")
r0 = get('P1', alpha=10.0, delta=0.2, h1=None)
rec("WcBedAlone", parts(r0)[2], desc="U*, bed alone, delta=0.2")
rec("WcBedAloneCreep", parts(r0)[1], fmt="{:+.3f}", desc="C_s^b U_b*, bed alone, delta=0.2")
rec("WcBedAloneFibre", -CB * PR.FC * r0['Uf'] / r0['U0'], fmt="{:+.3f}", desc="fibre share, bed alone, delta=0.2")
for kb, n in ((1.0, 'Unit'), (10.0, 'High')):
    r = get('P2', kb=kb, delta=0.2)
    rec(f"WcKb{n}", full(r), desc=f"U* with C_s^w=1.17, k_b*={kb}, delta=0.2")
    rec(f"WcKb{n}Creep", parts(r)[1], fmt="{:+.3f}", desc=f"C_s^b U_b*, k_b*={kb}, delta=0.2")
for w, n in ((1.5, 'Narrow'), (5.0, 'Wide')):
    r = get('P3', delta=0.2, h1=w)
    rec(f"WcW{n}", full(r), desc=f"U* with C_s^w=1.17, h={w}, delta=0.2")
    rec(f"WcW{n}Uw", -r['Uw'] / r['U0'], desc=f"U_w* per unit C_s^w, h={w}, delta=0.2")
# P5 at delta = 0.2: friction and the two creep shares
for b, n in ((-0.95, 'MinusOne'), (0.0, 'Zero'), (1.0, 'One')):
    r = get('P5', beta=b, delta=0.2)
    rec(f"WcBeta{n}Ua", parts(r)[0], desc=f"U_a*, beta={b}, delta=0.2")
    rec(f"WcBeta{n}Surf", -CB * r['Ubs'] / r['U0'], fmt="{:+.3f}", desc=f"surface creep share, beta={b}, delta=0.2")
    rec(f"WcBeta{n}Fibre", -CB * PR.FC * r['Uf'] / r['U0'], fmt="{:+.3f}", desc=f"fibre creep share, beta={b}")
# insulated walls (no bed creep difference in U_w: same walls)
for d, n in ((0.2, 'Close'), (1.0, 'One')):
    ri = get('INS', delta=d, h1=2.0)
    rt = get('P1', alpha=10.0, delta=d, h1=2.0)
    rec(f"Ins{n}", parts(ri)[2], desc=f"U*, insulated walls, no wall creep, delta={d}, h=2")
    rec(f"Ins{n}Creep", parts(ri)[1], fmt="{:+.3f}", desc=f"C_s^b U_b*, insulated walls, delta={d}")
    rec(f"Iso{n}Creep", parts(rt)[1], fmt="{:+.3f}", desc=f"C_s^b U_b*, isothermal walls, delta={d}")
# wall-creep arrest in wide channels: does C_s^w = 1.17 stop the particle somewhere? smallest arresting C_s^w
for W, n in ((4.0, 'Four'), (6.0, 'Six'), (8.0, 'Eight'), (10.0, 'Ten')):
    for d, m in ((0.2, 'Close'), (1.0, 'One'), (3.0, 'Three')):
        prs = [(p_, r_) for p_, r_ in R if p_['fig'] == 'P4' and abs(p_['delta'] - d) < 1e-9
               and abs(p_['h1'] + p_['h2'] - W) < 1e-9]
        if not prs:
            continue
        cs = [parts(r_)[2] / (r_['Uw'] / r_['U0']) for _, r_ in prs if r_['Uw'] / r_['U0'] > 0]
        best = min(cs) if cs else float('nan')
        if np.isfinite(best):
            rec(f"ArrW{n}{m}", best, fmt="{:.2f}", desc=f"smallest arresting C_s^w over x_c, W={W:g}, delta={d}")
        umin = min(full(r_) for _, r_ in prs)
        rec(f"MinW{n}{m}", umin, fmt="{:+.3f}", desc=f"smallest U* across the channel with C_s^w=1.17, W={W:g}, delta={d}")
        cen = [full(r_) for p_, r_ in prs if abs(p_['h1'] - W / 2) < 1e-9]
        if cen:
            rec(f"CenW{n}{m}", cen[0], desc=f"U* on the axis with C_s^w=1.17, W={W:g}, delta={d}")
print("recorded (figure quantities)")
