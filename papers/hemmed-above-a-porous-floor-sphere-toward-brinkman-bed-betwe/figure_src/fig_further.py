"""Figures of Sec. 6 (further behaviour): Knudsen number, force balance, viscosity ratio of the bed, maps over the
bed properties, and the time to deposit. Data: the production cache (P1, P2, P3, P9) and figure_src/data/
discussion.json (code/discussion.py). A figure whose data are missing is skipped."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figures import (results, pick, curve, plot_family, save_csv, finish, dax, plt, COLS, STYLES, MARKS, ONE, TWO,
                     DATA, CB_DEF, CW_DEF, ustar)                                    # noqa: E402

DISC = DATA / 'discussion.json'
KN_DEF = 0.045


def label(ax, s):
    ax.text(0.03, 0.95, s, transform=ax.transAxes, va='top')


def fig_knudsen(R):
    rows = {kn: pick(R, 'P9', Ct=round(2.18 * kn, 6)) for kn in (0.01, 0.1, 0.2)}
    rows[KN_DEF] = pick(R, 'P1', alpha=10.0, h1=None)
    if any(len(v) < 13 for v in rows.values()):
        print('knudsen: data missing, skipped')
        return
    fig, axs = plt.subplots(1, 2, figsize=(TWO, 2.5))
    order = (0.01, KN_DEF, 0.1, 0.2)
    fam = [(rf'$\mathrm{{Kn}}={kn:g}$', *curve(rows[kn])) for kn in order]
    plot_family(axs[0], fam, stem='knudsen', panel='a')
    axs[0].set_ylabel(r'$U^*$')
    fam = []
    for kn in order:
        pr = sorted(rows[kn], key=lambda t: t[0]['delta'])
        fam.append((rf'$\mathrm{{Kn}}={kn:g}$', np.array([p['delta'] for p, _ in pr]),
                    np.array([-CB_DEF * r['Ub'] / r['U0'] for _, r in pr])))
    plot_family(axs[1], fam, stem='knudsen', panel='b')
    axs[1].set_ylabel(r'$C_s^b\,U_b^*$')
    for ax, t in zip(axs, 'ab'):
        dax(ax)
        label(ax, f'({t})')
    axs[0].legend(loc='lower right', frameon=False)
    finish(fig, 'knudsen')


def disc():
    return json.loads(DISC.read_text()) if DISC.exists() else {}


def fig_forces(D):
    if 'forces' not in D:
        print('forces: data missing, skipped')
        return
    F0 = D['forces_inf'][0]
    fig, axs = plt.subplots(1, 2, figsize=(TWO, 2.5))
    famF, famF0, famf = [], [], []
    for a in (1.0, 10.0, 1000.0):
        for cb, fam in ((CB_DEF, famF), (0.0, famF0)):
            rr = sorted([q for q in D['forces'] if q['over']['alpha'] == a and q['Cb'] == cb], key=lambda q: q['delta'])
            fam.append((rf'$\alpha={a:g}$', np.array([q['delta'] for q in rr]), np.array([q['F'] / F0['F'] for q in rr])))
            if cb == CB_DEF:
                famf.append((rf'$\alpha={a:g}$', np.array([q['delta'] for q in rr]),
                             np.array([q['f'] / F0['f'] for q in rr])))
    plot_family(axs[0], famF, stem='forces', panel='a')
    for k, (lab, x, y) in enumerate(famF0):
        from figures import smooth
        xg, yg = smooth(x, y)
        axs[0].plot(xg, yg, color=COLS[k], lw=0.8, alpha=0.6, ls=':')
    save_csv('forces', 'a0', 'delta', [(l + ' Cb=0', *smooth_xy(x, y)) for l, x, y in famF0])
    axs[0].set_ylabel(r'$F_T/F_{T\infty}$')
    plot_family(axs[1], famf, stem='forces', panel='b')
    axs[1].set_yscale('log')
    axs[1].set_ylabel(r'$f/f_\infty$')
    for ax, t in zip(axs, 'ab'):
        dax(ax)
        label(ax, f'({t})')
    axs[1].legend(loc='upper right', frameon=False)
    finish(fig, 'forces')


def smooth_xy(x, y):
    from figures import smooth
    return smooth(x, y)


def fig_gamma(D):
    if 'gamma_a' not in D:
        print('gamma: data missing, skipped')
        return
    fig, axs = plt.subplots(1, 2, figsize=(TWO, 2.5))
    gs = (0.5, 1.0, 2.0, 4.0)
    fam = []
    for g in gs:
        rr = sorted([q for q in D['gamma_a'] if q['over']['gam'] == g], key=lambda q: q['delta'])
        fam.append((rf'$\gamma={g:g}$', np.array([q['delta'] for q in rr]), np.array([q['Ustar'] for q in rr])))
    plot_family(axs[0], fam, stem='gamma', panel='a')
    dax(axs[0])
    axs[0].set_ylabel(r'$U^*$')
    fam = []
    for g in gs:
        rr = sorted([q for q in D['gamma_b'] if q['over']['gam'] == g], key=lambda q: q['over']['beta'])
        fam.append((rf'$\gamma={g:g}$', np.array([q['over']['beta'] / np.sqrt(g) for q in rr]),
                    np.array([q['Ustar'] for q in rr])))
    plot_family(axs[1], fam, log=False, stem='gamma', panel='b', xname='beta_over_sqrt_gamma', xscale='linear')
    axs[1].axvline(-1.0, color='0.5', lw=0.6, ls='--')
    axs[1].set_xlabel(r'$\beta/\sqrt{\gamma}$')
    axs[1].set_ylabel(r'$U^*$ at $\delta=0.2$')
    label(axs[0], '(a)')
    axs[1].text(0.10, 0.95, '(b)', transform=axs[1].transAxes, va='top')
    axs[1].legend(loc='upper right', frameon=False)
    finish(fig, 'gamma')


def fig_maps(D):
    if 'maps' not in D:
        print('maps: data missing, skipped')
        return
    fig, axs = plt.subplots(1, 2, figsize=(TWO, 2.7), sharey=True)
    for ax, d, t in ((axs[0], 0.05, 'a'), (axs[1], 0.2, 'b')):
        rr = [q for q in D['maps'] if q['delta'] == d]
        al = np.unique([q['over']['alpha'] for q in rr])
        kb = np.unique([q['over']['kb'] for q in rr])
        Z = np.full((len(kb), len(al)), np.nan)
        for q in rr:
            Z[np.searchsorted(kb, q['over']['kb']), np.searchsorted(al, q['over']['alpha'])] = q['Ustar']
        lev = np.arange(-0.6, 1.101, 0.05)
        cf = ax.contourf(al, kb, Z, levels=lev, cmap='viridis', extend='both')
        cs = ax.contour(al, kb, Z, levels=np.arange(0.1, 1.101, 0.1), colors='k', linewidths=0.5)
        ax.clabel(cs, fmt='%.1f', fontsize=6.5)
        if Z.min() < 0:
            ax.contour(al, kb, Z, levels=[0.0], colors='r', linewidths=1.0)
        ax.axhline(1.0, color='w', lw=0.8, ls='--')   # k_b* < 1 requires a nanoporous bed
        ax.plot(10, 2, '*', color='w', mec='k', ms=8, mew=0.5)
        ax.set_xscale('log')
        ax.set_yscale('log')
        ax.set_xlabel(r'$\alpha=a/\sqrt{K}$')
        ax.text(0.03, 0.95, f'({t}) $\\delta={d:g}$', transform=ax.transAxes, va='top',
                bbox=dict(boxstyle='round,pad=0.2', fc='w', ec='none', alpha=0.85))
        np.savetxt(DATA / f'maps__{t}.txt', Z, header=f'U* at delta={d}; rows k_b*={list(kb)}; columns alpha={list(al)}')
    axs[0].set_ylabel(r'$k_b^*$')
    cb = fig.colorbar(cf, ax=axs, pad=0.02, fraction=0.04)
    cb.set_label(r'$U^*$')
    finish(fig, 'maps')


def tau(xs, ys, x0=10.0):
    """Time to move from delta = x0 to each delta, in units a/U0: integral of 1/U* (PCHIP in log delta)."""
    f = PchipInterpolator(np.log(xs), 1 / ys)
    xg = np.exp(np.linspace(np.log(xs[0]), np.log(x0), 400))
    g = f(np.log(xg)) * xg                             # d delta = delta d(log delta)
    t = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(np.log(xg)))])
    return xg, t[-1] - t


def fig_time(R):
    """Extra time to move from delta = 10 to delta (>= 0.2, where the continuum model holds) on the channel axis,
    h1 = h2 = 2: (a) three beds with wall creep C_s^w = 1.17 (solid) and without it (thin dashed); (b) gas-filled
    beds of three conductivities, with wall creep. Below delta = 0.2, U* can change sign above dense or poorly
    conducting beds, and the time is then not defined."""
    fams = {'a': [(rf'$\alpha={a:g}$', pick(R, 'P1', alpha=a, h1=2.0)) for a in (1.0, 10.0, 1000.0)],
            'b': [(rf'$k_b^*={k:g}$', pick(R, 'P2', kb=k, h1=2.0) if k != 2.0 else pick(R, 'P1', alpha=10.0, h1=2.0))
                  for k in (1.0, 2.0, 10.0)]}
    if any(len(r) < 13 for f in fams.values() for _, r in f):
        print('time: data missing, skipped')
        return
    fig, axs = plt.subplots(1, 2, figsize=(TWO, 2.5), sharey=True)
    for ax, t in zip(axs, 'ab'):
        dense = []
        for k, (lab, rows) in enumerate(fams[t]):
            for cw, ls, lw, suf in ((CW_DEF, STYLES[k], 1.2, ''), (0.0, (0, (2, 1.5)), 0.7, ' no wall creep')):
                if t == 'b' and cw == 0.0:
                    continue
                xs, ys = curve(rows, Cw=cw)
                keep = xs >= 0.2 - 1e-9
                xg, tg = tau(xs[keep], ys[keep])
                ax.plot(xg, tg - (10.0 - xg), color=COLS[k], ls=ls, lw=lw, label=lab if not suf else None)
                dense.append((lab + suf, xg, tg - (10.0 - xg)))
        save_csv('deposition_time', t, 'delta', dense)
        ax.axhline(0.0, color='0.5', lw=0.5)
        dax(ax)
        ax.set_xlim(0.2, 10)
        label(ax, f'({t})')
        ax.legend(loc='lower left', frameon=False)
    axs[0].set_ylabel(r'$(\tau-\tau_\infty)\,U_0/a$')
    finish(fig, 'deposition_time')


def main():
    R = results()
    D = disc()
    fig_knudsen(R)
    fig_forces(D)
    fig_gamma(D)
    fig_maps(D)
    fig_time(R)


if __name__ == '__main__':
    main()
