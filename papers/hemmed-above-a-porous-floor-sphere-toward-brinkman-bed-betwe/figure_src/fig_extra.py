"""Figures added in the second draft:
  asymptote     the far-field thermal image A R/(4h^3) against the exact bed-alone difference (code/image_asymptote.py);
  convergence   convergence of U* with the truncation order N, bed alone and in the channel (CONVBED, CONV cases of
                code/production.py);
  flowfields    gas velocity in the plane y = 0 for four beds (code/flowfields.py).
Each panel's data is written to figure_src/data/ for `rp.py curves`."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt                     # noqa: E402
import numpy as np                                  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'code'))
sys.path.insert(0, str(ROOT / 'figure_src'))
import production as PR                             # noqa: E402
from figures import COLS, STYLES, MARKS, ONE, TWO, save_csv, finish, results, ustar   # noqa: E402

DATA = ROOT / 'figure_src' / 'data'


def label(ax, s):
    ax.text(0.03, 0.97, f'({s})', transform=ax.transAxes, va='top', bbox=dict(fc='white', ec='none', pad=1))


def fig_asymptote():
    V = json.loads((DATA / 'image_asymptote.json').read_text())
    p = PR.BASE
    c = p['Ct']
    A = (1 / p['kp'] - 1 + c) / (1 + 2 * c + 2 / p['kp'])
    h = np.array(V['h'])
    hh = np.geomspace(h[0], h[-1], 200)
    fig, ax = plt.subplots(1, 2, figsize=(TWO, 2.7), gridspec_kw=dict(wspace=0.32))
    dense, pts, errs = [], [], []
    for i, kb in enumerate((0.1, 10.0)):
        R = (1 - kb) / (1 + kb)
        num = np.array(V['U'][str(kb)]) - np.array(V['U']['1.0'])
        ax[0].axhline(A * R / 4, color=COLS[i], ls=STYLES[1], lw=0.9)
        ax[0].plot(h, h ** 3 * num, MARKS[i], color=COLS[i], ms=3.5, mfc='white', mew=0.8, ls='-', lw=0.8,
                   label=rf'$k_b^*={kb:g}$')
        dense.append((rf'asymptote k_b*={kb:g}', hh, A * R / 4 + 0 * hh))
        pts.append((rf'exact k_b*={kb:g}', h, h ** 3 * num))
        err = np.abs(num / (A * R / (4 * h ** 3)) - 1)
        ax[1].plot(h, err, MARKS[i], color=COLS[i], ms=3.5, mfc='white', mew=0.8, ls='-', lw=0.8,
                   label=rf'$k_b^*={kb:g}$')
        errs.append((rf'k_b*={kb:g}', h, err))
    ax[0].plot([], [], color='0.3', ls=STYLES[1], lw=0.9, label=r'$\mathcal{A}R/4$')
    ref = errs[0][2][-4] * (hh / h[-4]) ** -3
    ax[1].plot(hh, ref, color='0.5', ls=':', lw=0.9, label=r'slope $-3$')
    from matplotlib.ticker import FixedLocator, NullFormatter, ScalarFormatter
    for a in ax:
        a.set_xscale('log')
        a.xaxis.set_major_locator(FixedLocator([1.5, 2, 3, 5, 8, 12]))
        a.xaxis.set_major_formatter(ScalarFormatter())
        a.xaxis.set_minor_formatter(NullFormatter())
        a.set_xlabel(r'$h = z_0/a$')
    ax[1].set_yscale('log')
    ax[0].axhline(0, color='0.7', lw=0.5)
    ax[0].set_ylabel(r'$h^3\,[U^*(k_b^*)-U^*(1)]$')
    ax[1].set_ylabel('relative error of the asymptote')
    ax[0].legend(frameon=False, loc='center right')
    ax[1].legend(frameon=False, loc='lower left')
    label(ax[0], 'a')
    label(ax[1], 'b')
    save_csv('asymptote', 'a', 'h', dense)  # noqa
    save_csv('asymptote', 'a', 'h', pts, points=True)
    save_csv('asymptote', 'b', 'h', errs, yscale='log')
    finish(fig, 'asymptote')


def fig_convergence():
    R = results()
    fig, ax = plt.subplots(1, 2, figsize=(TWO, 2.7), gridspec_kw=dict(wspace=0.32))
    curves = []
    for i, d in enumerate((0.05, 0.2)):
        pr = sorted([(p['N'], ustar(r)) for p, r in R if p['fig'] == 'CONVBED' and abs(p['delta'] - d) < 1e-9])
        if len(pr) < 3:
            continue
        N = np.array([q[0] for q in pr], float)
        u = np.array([q[1] for q in pr])
        e = np.abs(u[:-1] - u[-1])
        ax[0].plot(N[:-1], np.maximum(e, 1e-16), MARKS[i], color=COLS[i], ls='-', lw=0.8, ms=3.5, mfc='white',
                   mew=0.8, label=rf'$\delta={d:g}$')
        curves.append((rf'delta={d:g}', N[:-1], np.maximum(e, 1e-16)))
    ax[0].set_yscale('log')
    ax[0].set_xlabel(r'truncation order $N$')
    ax[0].set_ylabel(r'$|U^*(N)-U^*(N_{\max})|$')
    ax[0].legend(frameon=False, loc='upper right')
    label(ax[0], 'a')
    save_csv('convergence', 'a', 'N', curves, xscale='linear', yscale='log')
    curves = []
    for i, d in enumerate((0.05, 0.2, 1.0)):
        pr = sorted([(p['N'], ustar(r)) for p, r in R if p['fig'] == 'CONV' and abs(p['delta'] - d) < 1e-9
                     and p.get('lay') != 'b'])
        if len(pr) < 2:
            continue
        N = np.array([q[0] for q in pr], float)
        u = np.array([q[1] for q in pr])
        ax[1].plot(N, u / u[-1] - 1, MARKS[i], color=COLS[i], ls=STYLES[i], lw=0.8, ms=3.5, mfc='white', mew=0.8,
                   label=rf'$\delta={d:g}$')
        curves.append((rf'delta={d:g}', N, u / u[-1] - 1))
    ax[1].axhline(0, color='0.7', lw=0.5)
    ax[1].set_xlabel(r'truncation order $N$')
    ax[1].set_ylabel(r'$U^*(N)/U^*(N_{\max})-1$')
    ax[1].ticklabel_format(axis='y', style='sci', scilimits=(0, 0), useMathText=True)
    ax[1].ticklabel_format(axis='y', style='sci', scilimits=(-2, 2))
    ax[1].legend(frameon=False, loc='lower right')
    label(ax[1], 'b')
    save_csv('convergence', 'b', 'N', curves, xscale='linear')
    finish(fig, 'convergence')


def fig_flowfields():
    D = np.load(DATA / 'flowfields.npz')
    xs, zs, h = D['xs'], D['zs'], float(D['h'])
    titles = {'a': r'$\alpha=1000$, $C_s^b=0$', 'b': r'$\alpha=10$, $C_s^b=0$', 'c': r'$\alpha=10$, $C_s^b=1.17$',
              'd': r'$k_b^*=0.1$, $C_s^b=1.17$'}
    sp = {t: np.hypot(D[f'ux_{t}'], D[f'uz_{t}']) / abs(float(D[f'U_{t}'])) for t in 'abcd'}
    levels = np.linspace(0, 1.0, 11)
    fig, axs = plt.subplots(1, 4, figsize=(TWO, 2.6), sharey=True, gridspec_kw=dict(wspace=0.08))
    for a, t in zip(axs, 'abcd'):
        ux, uz = D[f'ux_{t}'], D[f'uz_{t}']
        cf = a.contourf(xs, zs, np.clip(sp[t], 0, 1.0), levels=levels, cmap='Blues', extend='max')
        a.streamplot(xs, zs, np.nan_to_num(ux), np.nan_to_num(uz), color='k', density=0.9, linewidth=0.5,
                     arrowsize=0.6)
        a.add_patch(plt.Circle((0, h), 1.0, fc='0.85', ec='k', lw=0.8, zorder=3))
        a.annotate('', xy=(0, h - 0.55), xytext=(0, h + 0.35), zorder=4,
                   arrowprops=dict(arrowstyle='->', lw=0.9, color='k'))
        a.axhspan(-0.3, 0, fc='0.75', ec='none', hatch='....', zorder=2)
        a.axhline(0, color='k', lw=0.8)
        for xw in (xs[0], xs[-1]):
            a.axvline(xw, color='k', lw=1.5)
        a.set_xlim(xs[0], xs[-1])
        a.set_ylim(-0.3, zs[-1])
        a.set_aspect('equal')
        a.set_xlabel(r'$x/a$')
        a.set_title(f'({t}) ' + titles[t] + '\n' + rf'$U^*={float(D[f"Ustar_{t}"]):.3f}$', fontsize=7.5)
    axs[0].set_ylabel(r'$z/a$')
    cb = fig.colorbar(cf, ax=axs, shrink=0.8, pad=0.015)
    cb.set_label(r'$|\mathbf{v}|/|U|$')
    finish(fig, 'flowfields')


if __name__ == '__main__':
    fig_asymptote()
    if any(p['fig'] == 'CONVBED' for p, _ in results()):
        fig_convergence()
    if (DATA / 'flowfields.npz').exists():
        fig_flowfields()
