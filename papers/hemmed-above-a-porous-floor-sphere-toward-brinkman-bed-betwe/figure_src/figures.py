"""Parametric figures P1-P8 and the arrest map, from the production results (code/production.py cache).

Computed values are drawn as symbols; the lines through them are shape-preserving (PCHIP) interpolants in log(delta)
(or in the plotted variable), which add no information beyond the symbols. Each panel's plotted data (the
interpolated curves) is written to figure_src/data/<stem>__<panel>.csv for `rp.py curves`; the computed points are
written to figure_src/data/points/<stem>__<panel>.csv.

U* = U/U0 is positive toward the bed. U = U_a + C_s^b U_b + C_s^w U_w (exact superposition), where U_b is the whole
bed creep per unit C_s^b (on the surface and, with C_f = C_s^b/3, along the fibres). Channel figures include the wall
creep C_s^w = 1.17 unless the caption says otherwise.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt                     # noqa: E402
import numpy as np                                  # noqa: E402
from scipy.interpolate import PchipInterpolator     # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'code'))
import production as PR                             # noqa: E402

FIG = ROOT / 'figures'
DATA = ROOT / 'figure_src' / 'data'
PTS = DATA / 'points'
plt.rcParams.update({'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 8.5, 'axes.labelsize': 9,
                     'legend.fontsize': 7.5, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'lines.linewidth': 1.2,
                     'axes.linewidth': 0.6, 'xtick.direction': 'in', 'ytick.direction': 'in'})
COLS = ['#0072B2', '#D55E00', '#009E73', '#CC79A7', '#E69F00', '#000000']
STYLES = ['-', '--', '-.', (0, (1, 1)), (0, (5, 1, 1, 1)), (0, (3, 1, 1, 1, 1, 1))]
MARKS = ['o', 's', '^', 'D', 'v', 'x']
CB_DEF = 1.17
CW_DEF = 1.17
ONE = 3.4      # column width (in)
TWO = 7.0


def results():
    """(params, result) for every case of every figure. Identical cases of different figures share one cache entry
    (the cache key ignores the figure label), so results are matched to all_cases() by key."""
    cache = {PR.ckey(r['params']): r['result'] for r in PR.load_results()}
    return [(c, cache[PR.ckey(c)]) for c in PR.all_cases() if PR.ckey(c) in cache]


def pick(R, fig=None, **kw):
    out = []
    for p, r in R:
        if fig is not None and p['fig'] != fig:
            continue
        if all((p.get(k) == v) if not isinstance(v, float) or p.get(k) is None else
               (p.get(k) is not None and abs(p[k] - v) < 1e-9) for k, v in kw.items()):
            out.append((p, r))
    return out


def ustar(r, Cb=CB_DEF, Cw=0.0):
    return -(r['Ua'] + Cb * r['Ub'] + Cw * r.get('Uw', 0.0)) / r['U0']


def curve(pairs, Cb=CB_DEF, Cw=0.0, x='delta'):
    pairs = sorted(pairs, key=lambda t: t[0][x])
    xs = np.array([p[x] for p, _ in pairs], float)
    ys = np.array([ustar(r, Cb, Cw) for _, r in pairs])
    return xs, ys


def smooth(xs, ys, log=True, n=240):
    if len(xs) < 3:
        return xs, ys
    u = np.log(xs) if log else xs
    f = PchipInterpolator(u, ys)
    ug = np.linspace(u[0], u[-1], n)
    return (np.exp(ug) if log else ug), f(ug)


def save_csv(stem, panel, xname, curves, xscale='log', yscale='linear', points=False):
    d = PTS if points else DATA
    d.mkdir(parents=True, exist_ok=True)
    curves = [(lab.replace(',', ';'), x, y) for lab, x, y in curves]   # labels become CSV header cells
    xs = curves[0][1]
    same = all(len(c[1]) == len(xs) and np.allclose(c[1], xs) for c in curves)
    f = d / f"{stem}__{panel}.csv"
    with open(f, 'w') as fh:
        fh.write(f"# xscale={xscale} yscale={yscale}\n")
        if same:
            fh.write(','.join([xname] + [c[0] for c in curves]) + '\n')
            for i in range(len(xs)):
                fh.write(','.join([f"{xs[i]:.8g}"] + [f"{c[2][i]:.8g}" for c in curves]) + '\n')
        else:                                   # union of the x values, empty cells where a curve is undefined
            xu = np.unique(np.round(np.concatenate([np.asarray(c[1], float) for c in curves]), 10))
            fh.write(','.join([xname] + [c[0] for c in curves]) + '\n')
            look = [{round(float(a), 10): b for a, b in zip(c[1], c[2])} for c in curves]
            for x in xu:
                cells = [f"{lk[x]:.8g}" if x in lk else '' for lk in look]
                fh.write(','.join([f"{x:.8g}"] + cells) + '\n')


def plot_family(ax, fam, log=True, stem=None, panel=None, xname='delta', xscale='log', idx=None):
    """fam: list of (label, xs, ys). Symbols at the computed points, PCHIP line through them. idx: optional style
    indices, to keep one colour per curve across panels."""
    dense, raw = [], []
    for k, (lab, xs, ys) in enumerate(fam):
        i = idx[k] if idx is not None else k
        xg, yg = smooth(xs, ys, log)
        ax.plot(xg, yg, color=COLS[i % 6], ls=STYLES[i % 6], label=lab)
        ax.plot(xs, ys, MARKS[i % 6], color=COLS[i % 6], ms=3.0, mfc='white', mew=0.8)
        dense.append((lab, xg, yg))
        raw.append((lab, xs, ys))
    if stem:
        save_csv(stem, panel, xname, dense, xscale)
        save_csv(stem, panel, xname, raw, xscale, points=True)


def finish(fig, stem):
    FIG.mkdir(exist_ok=True)
    fig.savefig(FIG / f"{stem}.pdf", bbox_inches='tight', pad_inches=0.02)
    plt.close(fig)


def dax(ax, xl=r'$\delta = z_0/a - 1$'):
    ax.axvspan(0.05, 0.2, color='0.93', lw=0, zorder=0)     # gap below about four mean free paths: extrapolation
    ax.set_xscale('log')
    ax.set_xlabel(xl)
    ax.set_xlim(0.05, 10)


def slit_value(R, w):
    s = pick(R, 'SLIT', h1=w)
    return ustar(s[0][1], 0.0) if s else None


# ------------------------------------------------------------------------------------------------ figures
def fig_p1(R):
    fig, axs = plt.subplots(1, 2, figsize=(TWO, 2.5), sharey=True)
    for k, (walls, ax, panel) in enumerate(((True, axs[0], 'a'), (False, axs[1], 'b'))):
        fam = []
        for a in (1.0, 3.0, 10.0, 30.0, 1000.0):
            prs = pick(R, 'P1', alpha=a, h1=2.0) if walls else pick(R, 'P1', alpha=a, h1=None)
            if prs:
                fam.append((rf"$\alpha={a:g}$", *curve(prs, Cw=CW_DEF if walls else 0.0)))
        plot_family(ax, fam, stem='p1_permeability', panel=panel)
        dax(ax)
        if not walls:
            ax.axhline(1.0, color='0.5', lw=0.6, ls=':')
        ax.text(0.03, 0.95, f"({panel})", transform=ax.transAxes, va='top')
    axs[0].set_ylabel(r'$U^*$')
    for ax in axs:
        ax.axvspan(0.05, 0.2, color='0.93', lw=0, zorder=0)       # gaps below one radius-fifth: model limit
    lo, hi = axs[0].get_ylim()
    axs[0].set_ylim(lo, hi + 0.12 * (hi - lo))  # headroom for the panel labels
    axs[1].legend(loc='center left', bbox_to_anchor=(1.02, 0.5), frameon=False)
    fig.subplots_adjust(wspace=0.08)
    finish(fig, 'p1_permeability')


def simple_delta_fig(R, stem, fig_id, key, values, labfmt, extra=None, ylab=r'$U^*$', base=None, Cw=CW_DEF,
                     nocreep=False):
    """One family against delta; with nocreep, the same cases without bed creep as thin dashed lines."""
    fig, ax = plt.subplots(figsize=(ONE, 2.5))
    fam, fam0 = [], []
    for v in values:
        prs = pick(R, fig_id, **{key: v}) if fig_id else []
        if base is not None and abs(v - base[0]) < 1e-12:
            prs = base[1]
        if prs:
            fam.append((labfmt(v), *curve(prs, Cw=Cw)))
            if nocreep:
                fam0.append((labfmt(v) + ' no bed creep', *curve(prs, Cb=0.0, Cw=Cw)))
    if extra:
        fam += extra
    plot_family(ax, fam, stem=stem, panel='a')
    for i, (lab, xs, ys) in enumerate(fam0):
        xg, yg = smooth(xs, ys)
        ax.plot(xg, yg, color=COLS[i % 6], ls=(0, (2, 1.5)), lw=0.7)
    if fam0:
        save_csv(stem, 'a0', 'delta', [(l, *smooth(x, y)) for l, x, y in fam0])
    ax.axvspan(0.05, 0.2, color='0.93', lw=0, zorder=0)
    dax(ax)
    ax.set_ylabel(ylab)
    ax.legend(loc='center left', bbox_to_anchor=(1.02, 0.5), frameon=False)
    return fig, ax


def fig_p2(R):
    base = (2.0, pick(R, 'P1', alpha=10.0, h1=2.0))
    fig, ax = simple_delta_fig(R, 'p2_bed_conductivity', 'P2', 'kb', (0.1, 0.5, 1.0, 2.0, 10.0),
                               lambda v: rf"$k_b^*={v:g}$", base=base)
    finish(fig, 'p2_bed_conductivity')


def fig_p3(R):
    """(a) U* on the channel axis without wall creep: two widths, insulated walls and no walls (the screening of
    the bed creep by the walls); (b) the full velocity with wall creep C_s^w = 1.17 for four widths."""
    fig, axs = plt.subplots(1, 2, figsize=(TWO, 2.5))
    bed = pick(R, 'P1', alpha=10.0, h1=None)
    xb, yb = curve(bed)
    fam_a, fam_b = [], []
    for w in (1.5, 2.0, 3.0, 5.0):
        prs = pick(R, 'P3', h1=w) if w != 2.0 else pick(R, 'P1', alpha=10.0, h1=2.0)
        if w in (1.5, 2.0):
            fam_a.append((rf"$h_1=h_2={w:g}$", *curve(prs)))
        fam_b.append((rf"$h_1=h_2={w:g}$", *curve(prs, Cw=CW_DEF)))
    ins = pick(R, 'INS', h1=2.0)
    idx_a = [0, 1]
    if ins:
        fam_a.append((r"$h_1=h_2=2$, insulated", *curve(ins)))
        idx_a.append(3)
    fam_a.append((r"no walls", xb, yb))
    idx_a.append(4)
    fam_b.append((r"no walls", xb, yb))
    plot_family(axs[0], fam_a, stem='p3_channel_width', panel='a', idx=idx_a)
    for i, w in enumerate((1.5, 2.0)):
        sv = slit_value(R, w)
        if sv is not None:
            axs[0].plot([10.0], [sv], '<', color=COLS[i], ms=4, clip_on=False)
    plot_family(axs[1], fam_b, stem='p3_channel_width', panel='b', idx=[0, 1, 2, 5, 4])
    axs[1].axhline(1.0, color='0.5', lw=0.5)
    for ax in axs:
        ax.axvspan(0.05, 0.2, color='0.93', lw=0, zorder=0)
        dax(ax)
        ax.set_ylabel(r'$U^*$')
    axs[0].text(0.03, 0.95, '(a) no wall creep', transform=axs[0].transAxes, va='top')
    axs[1].text(0.03, 0.95, '(b) $C_s^w=1.17$', transform=axs[1].transAxes, va='top')
    axs[0].legend(loc='lower right', frameon=False)
    axs[1].legend(loc='center left', bbox_to_anchor=(1.02, 0.5), frameon=False)
    fig.subplots_adjust(wspace=0.3)
    finish(fig, 'p3_channel_width')


def xc_curves(R, W, d, Cb=CB_DEF, Cw=0.0):
    prs = [(p, r) for p, r in pick(R, 'P4', delta=d) if abs(p['h1'] + p['h2'] - W) < 1e-9]
    xc = np.array([p['h1'] - W / 2 for p, _ in prs])
    ys = np.array([ustar(r, Cb, Cw) for _, r in prs])
    o = np.argsort(xc)
    xc, ys = xc[o], ys[o]
    # mirror symmetry x -> -x of the whole problem: U*(x_c) = U*(-x_c)
    X = np.concatenate([-xc[::-1][:-1], xc]) if len(xc) else xc
    Y = np.concatenate([ys[::-1][:-1], ys]) if len(xc) else ys
    return X, Y


def fig_p4(R):
    fig, axs = plt.subplots(1, 2, figsize=(TWO, 2.5), sharey=True)
    for ax, W, panel in ((axs[0], 4.0, 'a'), (axs[1], 6.0, 'b')):
        fam = []
        for d in (0.2, 0.5, 1.0, 3.0):
            X, Y = xc_curves(R, W, d)
            if len(X):
                fam.append((rf"$\delta={d:g}$", X / (W / 2), Y))
        plot_family(ax, fam, log=False, stem='p4_offcentre', panel=panel, xname='xc_over_halfwidth',
                    xscale='linear')
        ax.set_xlabel(r'$x_c/(W/2)$')
        ax.text(0.03, 0.95, f"({panel}) $W={W:g}$", transform=ax.transAxes, va='top')
    axs[0].set_ylabel(r'$U^*$')
    lo, hi = axs[0].get_ylim()
    axs[0].set_ylim(lo, hi + 0.12 * (hi - lo))  # headroom for the panel labels
    axs[1].legend(loc='center left', bbox_to_anchor=(1.02, 0.5), frameon=False)
    fig.subplots_adjust(wspace=0.08)
    finish(fig, 'p4_offcentre')


def fig_p5(R):
    base = (0.5, pick(R, 'P1', alpha=10.0, h1=2.0))
    fig, ax = simple_delta_fig(R, 'p5_stress_jump', 'P5', 'beta', (-0.95, -0.5, 0.0, 0.5, 1.0),
                               lambda v: rf"$\beta={v:g}$", base=base, Cw=0.0, nocreep=True)
    lo, hi = ax.get_ylim()
    ax.set_ylim(lo, hi + 0.12 * (hi - lo))  # headroom for the panel label
    ax.text(0.03, 0.95, '(a)', transform=ax.transAxes, va='top')
    finish(fig, 'p5_stress_jump')


def fig_p6(R):
    fig, ax = plt.subplots(figsize=(ONE, 2.5))
    fam = []
    for d in (0.2, 1.0, 5.0):
        prs = pick(R, 'P6', delta=d)
        if prs:
            rows = prs[0][1]['rows']
            k = np.array([r['kp'] for r in rows])
            y = np.array([ustar(r) for r in rows])
            fam.append((rf"$\delta={d:g}$", k, y))
    plot_family(ax, fam, stem='p6_particle_conductivity', panel='a', xname='kstar')
    ax.set_xscale('log')
    ax.set_xlabel(r'$k^* = k_p/k_g$')
    ax.set_xlim(0.1, 100)
    ax.set_ylabel(r'$U^*$')
    lo, hi = ax.get_ylim()
    ax.set_ylim(lo, hi + 0.12 * (hi - lo))  # headroom for the panel label
    ax.text(0.03, 0.95, '(b)', transform=ax.transAxes, va='top')
    ax.legend(loc='center left', bbox_to_anchor=(1.02, 0.5), frameon=False)
    finish(fig, 'p6_particle_conductivity')


def fig_p7(R):
    prs = pick(R, 'P1', alpha=10.0, h1=2.0)
    fig, ax = plt.subplots(figsize=(ONE, 2.5))
    fam = [(rf"$C_s^b={cb:g}$", *curve(prs, Cb=cb)) for cb in (0.0, 0.5, 1.17, 2.0)] if prs else []
    plot_family(ax, fam, stem='p7_bed_creep', panel='a')
    dax(ax)
    ax.set_ylabel(r'$U^*$')
    ax.legend(loc='center left', bbox_to_anchor=(1.02, 0.5), frameon=False)
    finish(fig, 'p7_bed_creep')


def fig_p8(R):
    fig, axs = plt.subplots(1, 2, figsize=(TWO, 2.5))
    prs = pick(R, 'P8')
    fam = [(rf"$C_s^w={cw:g}$", *curve(prs, Cw=cw)) for cw in (0.0, 0.5, 1.17)] if prs else []
    plot_family(axs[0], fam, stem='p8_wall_creep', panel='a')
    dax(axs[0])
    axs[0].set_ylabel(r'$U^*_{\mathrm{tot}}$')
    axs[0].text(0.03, 0.95, '(a) $x_c=0$', transform=axs[0].transAxes, va='top')
    fam = []
    for d, cw in ((1.0, 0.0), (0.2, 1.17), (1.0, 1.17), (3.0, 1.17)):
            X, Y = xc_curves(R, 4.0, d, Cw=cw)
            if len(X):
                fam.append((rf"$\delta={d:g},\ C_s^w={cw:g}$", X / 2.0, Y))
    plot_family(axs[1], fam, log=False, stem='p8_wall_creep', panel='b', xname='xc_over_halfwidth',
                xscale='linear')
    axs[1].set_xlabel(r'$x_c/(W/2)$')
    axs[1].axhline(0.0, color='0.5', lw=0.5)
    axs[1].text(0.03, 0.95, '(b) $W=4$', transform=axs[1].transAxes, va='top')
    for ax in axs:
        ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.22), frameon=False, ncol=2)
    fig.subplots_adjust(wspace=0.28)
    finish(fig, 'p8_wall_creep')


def fig_arrest(R):
    """(a) Wall-creep share U_w* per unit C_s^w across channels W = 4 to 10. (b) Total velocity with the kinetic
    value C_s^w = 1.17 across W = 6, 8 and 10: where it becomes negative near the walls, wall creep arrests the
    particle."""
    fig, axs = plt.subplots(1, 2, figsize=(TWO, 2.6))
    fam_a = []
    for W, d in ((4.0, 0.2), (4.0, 3.0), (6.0, 3.0), (10.0, 0.2), (10.0, 1.0), (10.0, 3.0)):
            prs = [(p, r) for p, r in pick(R, 'P4', delta=d) if abs(p['h1'] + p['h2'] - W) < 1e-9]
            if not prs:
                continue
            xc = np.array([p['h1'] - W / 2 for p, _ in prs])
            uw = np.array([-r['Uw'] / r['U0'] for _, r in prs])
            o = np.argsort(xc)
            xc, uw = xc[o], uw[o]
            X = np.concatenate([-xc[::-1][:-1], xc]) / (W / 2)
            fam_a.append((rf"$W={W:g},\ \delta={d:g}$", X, np.concatenate([uw[::-1][:-1], uw])))
    plot_family(axs[0], fam_a, log=False, stem='arrest_map', panel='a', xname='xc_over_halfwidth', xscale='linear')
    axs[0].axhline(0, color='0.5', lw=0.5)
    axs[0].set_xlabel(r'$x_c/(W/2)$')
    axs[0].set_ylabel(r'$U_w^*$ (per unit $C_s^w$)')
    axs[0].text(0.03, 0.95, '(a)', transform=axs[0].transAxes, va='top')
    fam_b = []
    for W, d in ((6.0, 3.0), (8.0, 1.0), (8.0, 3.0), (10.0, 1.0), (10.0, 3.0)):
        X, Y = xc_curves(R, W, d, Cw=CW_DEF)
        fam_b.append((rf"$W={W:g},\ \delta={d:g}$", X / (W / 2), Y))
    plot_family(axs[1], fam_b, log=False, stem='arrest_map', panel='b', xname='xc_over_halfwidth', xscale='linear')
    axs[1].axhline(0, color='0.5', lw=0.5)
    axs[1].set_xlabel(r'$x_c/(W/2)$')
    axs[1].set_ylabel(r'$U^*_{\mathrm{tot}}$')
    axs[1].text(0.03, 0.95, '(b) $C_s^w=1.17$', transform=axs[1].transAxes, va='top')
    for ax in axs:
        ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.22), frameon=False, ncol=2)
    fig.subplots_adjust(wspace=0.3)
    finish(fig, 'arrest_map')


def main():
    R = results()
    for f in (fig_p1, fig_p2, fig_p3, fig_p4, fig_p5, fig_p6, fig_p7, fig_p8, fig_arrest):
        try:
            f(R)
        except Exception as e:      # report and continue so that partial data can be inspected
            print(f"{f.__name__}: {type(e).__name__}: {e}")
            if '--strict' in sys.argv:
                raise


if __name__ == '__main__':
    main()
