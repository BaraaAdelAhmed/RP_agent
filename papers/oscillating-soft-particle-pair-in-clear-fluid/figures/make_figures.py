"""Figures of the paper from data/*.npz (python3 make_figures.py [name ...])."""
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.size': 8.5, 'axes.labelsize': 9, 'legend.fontsize': 7.5, 'xtick.labelsize': 8,
                     'ytick.labelsize': 8, 'lines.linewidth': 1.3, 'font.family': 'serif', 'mathtext.fontset': 'cm',
                     'axes.linewidth': 0.7, 'legend.frameon': False, 'savefig.bbox': 'tight',
                     'savefig.pad_inches': 0.02})
OI = ['#0072B2', '#D55E00', '#009E73', '#CC79A7', '#E69F00', '#56B4E9', '#000000']
LS = ['-', '--', '-.', ':', (0, (5, 1.5, 1, 1.5, 1, 1.5))]
PHI = 0.9
W_FULL, W_COL = 6.5, 3.3


def label(ax, s, x=0.03, y=0.95):
    ax.text(x, y, s, transform=ax.transAxes, va='top', ha='left', fontsize=9)


def C(Z, Wo):
    return -9 * np.imag(Z) / Wo**2


def gamma_shade(ax, al, Wo_max, phi=PHI):
    """shade the region Gamma = phi Wo^2/al^2 > 1 (unsteady Brinkman model outside its range)."""
    w1 = al / np.sqrt(phi)
    if w1 < Wo_max:
        ax.axvspan(w1, Wo_max, color='0.88', zorder=0, lw=0)


def fig_isolated():
    d = np.load('data/isolated.npz'); Wo = d['Wo']
    fig, ax = plt.subplots(1, 2, figsize=(W_FULL, 2.5))
    for i, al in enumerate([3, 10, 30, 100]):
        Z = d['al%d' % al]; w1 = al / np.sqrt(PHI)
        ok = Wo <= w1
        for a, y in [(ax[0], Z.real), (ax[1], C(Z, Wo))]:
            a.plot(Wo[ok], y[ok], color=OI[i], ls=LS[i], label=r'$\hat\alpha_1=%d$' % al)
            a.plot(Wo[~ok], y[~ok], color=OI[i], ls=LS[i], lw=0.6, alpha=0.6)
            j = np.argmin(abs(Wo - w1))
            if w1 < Wo[-1]:
                a.plot(Wo[j], y[j], 'o', ms=3.5, mfc='white', mec=OI[i], zorder=5)
    Zr = d['solid']
    for a, y in [(ax[0], Zr.real), (ax[1], C(Zr, Wo))]:
        a.plot(Wo, y, color='k', lw=1.0, label='rigid sphere')
    lock = 1 + 2 * (1 - 0.5**3) / PHI
    ax[1].axhline(lock, color='0.5', lw=0.7, ls=(0, (2, 2)))
    ax[1].text(0.012, lock * 1.12, 'locked shell, potential limit', color='0.4', fontsize=7)
    ax[1].axhline(1, color='0.5', lw=0.7, ls=(0, (1, 2)))
    for a in ax:
        a.set_xscale('log'); a.set_yscale('log'); a.set_xlabel(r'$\mathrm{Wo}$'); a.set_xlim(1e-2, 1e2)
    ax[0].set_ylabel(r'$\mathrm{Re}\,\hat Z^\infty_1$'); ax[1].set_ylabel(r'$C^\infty_{11}$')
    ax[1].set_ylim(0.1, 800)
    label(ax[0], '(a)'); label(ax[1], '(b)', x=0.9)
    ax[0].legend(loc='upper left', bbox_to_anchor=(0.06, 0.93))
    fig.tight_layout(w_pad=1.5)
    fig.savefig('fig_isolated.pdf'); fig.savefig('render_isolated.png', dpi=150)


def fig_delta():
    d = np.load('data/vs_delta.npz'); dl = d['delta']; Wos = d['Wos']
    fig, ax = plt.subplots(1, 2, figsize=(W_FULL, 2.5))
    for i, Wo in enumerate(Wos):
        for nm, lw, ls in [('soft', 1.3, '-'), ('solid', 0.8, '--')]:
            Z = d[nm][i]; Zi = d[nm + '_iso'][i]
            ok = dl <= (0.99 if nm == "soft" else 0.975)   # rigid pair converged to ~5e-4 only up to delta = 0.975
            lab = (r'$\mathrm{Wo}=%g$' % Wo) if nm == 'soft' else None
            ax[0].plot(dl[ok], -Z[ok, 0, 1].real / Zi.real, color=OI[i], lw=lw, ls=ls, label=lab)
            ax[1].plot(dl[ok], C(Z[ok, 0, 1], Wo) / C(Zi, Wo), color=OI[i], lw=lw, ls=ls, label=lab)
    ax[0].set_ylabel(r'$-\mathrm{Re}\,Z_{12}/\mathrm{Re}\,Z^\infty_1$'); ax[0].set_yscale('log'); ax[0].set_ylim(1e-3, 20)
    ax[1].set_ylabel(r'$C_{12}/C^\infty_{11}$')
    ax[1].axhline(0, color='0.6', lw=0.6)
    for a in ax:
        a.set_xlabel(r'$\delta$'); a.set_xlim(0, 1)
    label(ax[0], '(a)'); label(ax[1], '(b)')
    ax[0].legend(loc='upper left', bbox_to_anchor=(0.06, 0.93))
    fig.tight_layout(w_pad=1.5)
    fig.savefig('fig_delta.pdf'); fig.savefig('render_delta.png', dpi=150)


def fig_wo():
    d = np.load('data/vs_wo.npz'); Wo = d['Wo']
    fig, ax = plt.subplots(1, 3, figsize=(W_FULL, 2.3))
    for i, dl in enumerate(d['ds']):
        for nm, lw, ls in [('soft', 1.3, '-'), ('solid', 0.8, '--')]:
            Z = d[nm][i]
            lab = (r'$\delta=%g$' % dl) if nm == 'soft' else None
            ax[0].plot(Wo, -Z[:, 0, 1].real, color=OI[i], lw=lw, ls=ls, label=lab)
            ax[1].plot(Wo, C(Z[:, 0, 1], Wo), color=OI[i], lw=lw, ls=ls, label=lab)
    for a in ax[:2]:
        a.set_xscale('log'); a.set_xlabel(r'$\mathrm{Wo}$'); a.set_xlim(Wo[0], Wo[-1])
        gamma_shade(a, 10, Wo[-1])
    ax[1].set_yscale('symlog', linthresh=0.01); ax[1].axhline(0, color='0.6', lw=0.6)
    ax[0].set_yscale('log')
    ax[0].set_ylabel(r'$-\mathrm{Re}\,\hat Z_{12}$'); ax[1].set_ylabel(r'$C_{12}$')
    try:
        c = np.load('data/crossover.npz'); g = c['gap']
        for j, (nm, lab, col, al) in enumerate([('solid', 'rigid', 'k', None), ('soft30', r'$\hat\alpha=30$', OI[2], 30),
                                                ('soft', r'$\hat\alpha=10$', OI[1], 10)]):
            y = c[nm]
            thin = al is not None and np.all(PHI * y**2 / al**2 > 1)
            ok = g >= (0.03 if nm == 'solid' else 0)   # rigid near-contact crossover not converged below gap 0.03
            ax[2].plot(g[ok], y[ok], color=col, ls=LS[j % 4], lw=0.6 if thin else 1.3, alpha=0.6 if thin else 1, label=lab)
        ax[2].axhline(np.sqrt(3), color='0.5', lw=0.7, ls=(0, (2, 2)))
        ax[2].text(0.012, np.sqrt(3) + 0.05, r'$\sqrt{3}$', color='0.4', fontsize=7.5)
        ax[2].set_xscale('log'); ax[2].set_ylim(0.8, 2.4)
        ax[2].set_xlabel(r'gap $(h-b_1-b_2)/b_1$'); ax[2].set_ylabel(r'$\mathrm{Wo}_c$')
        ax[2].legend(loc='lower right', handlelength=2.0)
    except FileNotFoundError:
        ax[2].text(0.5, 0.5, 'crossover data pending', ha='center', transform=ax[2].transAxes)
    label(ax[0], '(a)', x=0.82); label(ax[1], '(b)', x=0.82); label(ax[2], '(c)')
    h, l = ax[0].get_legend_handles_labels()
    fig.legend(h, l, loc='upper center', ncol=3, bbox_to_anchor=(0.36, 1.08))
    fig.tight_layout(w_pad=0.8)
    fig.savefig('fig_wo.pdf'); fig.savefig('render_wo.png', dpi=150)


ALL = dict(isolated=fig_isolated, delta=fig_delta, wo=fig_wo)


def fig_shell():
    d = np.load('data/shell.npz'); Wo = d['Wo']
    fig, ax = plt.subplots(1, 2, figsize=(W_FULL, 2.5))
    sets = [('al3', r'$\hat\alpha=3$', OI[0], '-'), ('al10', r'$\hat\alpha=10$', OI[1], '--'),
            ('al30', r'$\hat\alpha=30$', OI[2], '-.'), ('al100', r'$\hat\alpha=100$', OI[3], ':')]
    for nm, lab, col, ls in sets:
        al = float(nm[2:]); Z = d[nm][:, 0, 1]; ok = Wo <= al / np.sqrt(PHI)
        for a, y in [(ax[0], -Z.real), (ax[1], C(Z, Wo))]:
            a.plot(Wo[ok], y[ok], color=col, ls=ls, label=lab)
            a.plot(Wo[~ok], y[~ok], color=col, ls=ls, lw=0.6, alpha=0.6)
    for nm, lab, col, ls in [('ab03', r'$a/b=0.3$', OI[4], '-'), ('ab09', r'$a/b=0.9$', OI[5], '--')]:
        Z = d[nm][:, 0, 1]; ok = Wo <= 10 / np.sqrt(PHI)
        for a, y in [(ax[0], -Z.real), (ax[1], C(Z, Wo))]:
            a.plot(Wo[ok], y[ok], color=col, ls=ls, lw=1.0, label=lab + r', $\hat\alpha=10$')
    for a in ax:
        a.set_xscale('log'); a.set_xlabel(r'$\mathrm{Wo}$'); a.set_xlim(Wo[0], Wo[-1])
    ax[0].set_yscale('log'); ax[0].set_ylabel(r'$-\mathrm{Re}\,\hat Z_{12}$')
    ax[1].set_yscale('symlog', linthresh=0.01); ax[1].axhline(0, color='0.6', lw=0.6); ax[1].set_ylabel(r'$C_{12}$')
    label(ax[0], '(a)'); label(ax[1], '(b)', x=0.88)
    h, l = ax[0].get_legend_handles_labels()
    fig.legend(h, l, loc='upper center', ncol=6, bbox_to_anchor=(0.5, 1.07), handlelength=2.2, columnspacing=1.0)
    fig.tight_layout(w_pad=1.5)
    fig.savefig('fig_shell.pdf'); fig.savefig('render_shell.png', dpi=150)


def fig_slipjump():
    d = np.load('data/slipjump.npz'); Wo = d['Wo']
    fig, ax = plt.subplots(1, 2, figsize=(W_FULL, 2.5))
    ref = d['lam0']; refi = d['lam0_iso']; ok = Wo <= 3 / np.sqrt(PHI)
    for i, (nm, lab) in enumerate([('lam0.1', r'$\lambda=0.1$'), ('lam1', r'$\lambda=1$'), ('lam1e+06', r'$\lambda\to\infty$')]):
        r1 = d[nm + '_iso'].real / refi.real - 1
        r2 = d[nm][:, 0, 1].real / ref[:, 0, 1].real - 1
        ax[0].plot(Wo[ok], r1[ok], color=OI[i], ls='-', label=lab + r', $Z^\infty_1$')
        ax[0].plot(Wo[ok], r2[ok], color=OI[i], ls='--', label=lab + r', $Z_{12}$')
    ref = d['xi0']; refi = d['xi0_iso']; ok = Wo <= 10 / np.sqrt(PHI)
    for i, (nm, lab) in enumerate([('xi-0.3', r'$\xi=-0.3$'), ('xi0.3', r'$\xi=0.3$')]):
        r1 = d[nm + '_iso'].real / refi.real - 1
        r2 = d[nm][:, 0, 1].real / ref[:, 0, 1].real - 1
        r3 = C(d[nm][:, 0, 1], Wo) - C(ref[:, 0, 1], Wo)
        ax[1].plot(Wo[ok], r1[ok], color=OI[3 + i], ls='-', label=lab + r', $Z^\infty_1$')
        ax[1].plot(Wo[ok], r2[ok], color=OI[3 + i], ls='--', label=lab + r', $Z_{12}$')
    for a in ax:
        a.set_xscale('log'); a.set_xlabel(r'$\mathrm{Wo}$'); a.axhline(0, color='0.6', lw=0.6)
        a.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), fontsize=6.8, ncol=2, columnspacing=1.0)
    ax[0].set_xlim(Wo[0], 3 / np.sqrt(PHI)); ax[1].set_xlim(Wo[0], 10 / np.sqrt(PHI))
    ax[0].set_ylabel(r'$\mathrm{Re}\,Z/\mathrm{Re}\,Z|_{\lambda=0}-1$')
    ax[1].set_ylabel(r'$\mathrm{Re}\,Z/\mathrm{Re}\,Z|_{\xi=0}-1$')
    label(ax[0], '(a)', x=0.88); label(ax[1], '(b)', x=0.88)
    fig.tight_layout(w_pad=1.5)
    fig.savefig('fig_slipjump.pdf'); fig.savefig('render_slipjump.png', dpi=150)


def fig_energy():
    d = np.load('data/vs_wo.npz'); Wo = d['Wo']
    fig, ax = plt.subplots(1, 3, figsize=(W_FULL, 2.3))
    i95 = list(d['ds']).index(0.95)
    ph = np.linspace(0, 2 * np.pi, 361)
    for j, w in enumerate([0.1, 1, 3, 6]):
        k = np.argmin(abs(Wo - w))
        for nm, ls, lw in [('soft', '-', 1.3), ('solid', '--', 0.8)]:
            Z = d[nm][i95, k]; Zi = d[nm + '_iso'][k]
            P1 = (Z[0, 0].real + (Z[0, 1].real * np.cos(ph) - Z[0, 1].imag * np.sin(ph))) / Zi.real
            ax[0].plot(ph / np.pi, P1, color=OI[j], ls=ls, lw=lw, label=(r'$\mathrm{Wo}=%g$' % w) if nm == 'soft' else None)
    ax[0].axhline(0, color='0.6', lw=0.6)
    ax[0].set_xlabel(r'$\varphi_r/\pi$'); ax[0].set_ylabel(r'$\langle P_1\rangle/\langle P^\infty_1\rangle$')
    ax[0].set_xlim(0, 2); ax[0].legend(loc='upper left', fontsize=6.8)
    for i, dl in enumerate(d['ds']):
        for nm, ls, lw in [('soft', '-', 1.3), ('solid', '--', 0.8)]:
            Z = d[nm][i]
            phs = np.mod(np.pi - np.angle(Z[:, 0, 1]), 2 * np.pi)
            phs = np.where(phs > 1.5 * np.pi, phs - 2 * np.pi, phs)
            ax[1].plot(Wo, phs / np.pi, color=OI[i], ls=ls, lw=lw, label=(r'$\delta=%g$' % dl) if nm == 'soft' else None)
            ax[2].plot(Wo, Z[:, 0, 0].real / abs(Z[:, 0, 1]), color=OI[i], ls=ls, lw=lw)
    for a in ax[1:]:
        a.set_xscale('log'); a.set_xlabel(r'$\mathrm{Wo}$'); a.set_xlim(Wo[0], Wo[-1]); gamma_shade(a, 10, Wo[-1])
    ax[1].set_ylabel(r'$\varphi_r^\star/\pi$'); ax[1].legend(loc='upper left', fontsize=6.8)
    ax[2].set_yscale('log'); ax[2].axhline(1, color='0.6', lw=0.6)
    ax[2].set_ylabel(r'$|U_r|^\star=\mathrm{Re}\,Z_{11}/|Z_{12}|$')
    label(ax[0], '(a)', x=0.85); label(ax[1], '(b)', x=0.85); label(ax[2], '(c)', x=0.85)
    fig.tight_layout(w_pad=0.6)
    fig.savefig('fig_energy.pdf'); fig.savefig('render_energy.png', dpi=150)


def fig_map():
    d = np.load('data/map.npz'); Wo = d['Wo']; al = d['al']; Z = d['Z']
    fig, ax = plt.subplots(1, 2, figsize=(W_FULL, 2.6))
    S = np.log10(abs(Z[:, :, 0, 1]) / Z[:, :, 0, 0].real)
    Cm = -9 * Z[:, :, 0, 1].imag / Wo[None, :]**2
    cs = ax[0].contourf(Wo, al, S, levels=np.linspace(-2.5, 0.5, 13), cmap='viridis')
    fig.colorbar(cs, ax=ax[0], label=r'$\log_{10}(|Z_{12}|/\mathrm{Re}\,Z_{11})$')
    cs2 = ax[1].contourf(Wo, al, np.sign(Cm) * np.log10(1 + abs(Cm) / 0.01), levels=13, cmap='RdBu_r')
    ax[1].contour(Wo, al, Cm, levels=[0], colors='k', linewidths=1.0)
    cb = fig.colorbar(cs2, ax=ax[1]); cb.set_label(r'$\mathrm{sgn}(C_{12})\log_{10}(1+|C_{12}|/0.01)$')
    for a in ax:
        a.set_xscale('log'); a.set_yscale('log'); a.set_xlabel(r'$\mathrm{Wo}$'); a.set_ylabel(r'$\hat\alpha$')
        a.plot(Wo, Wo * np.sqrt(PHI), color='w', ls='--', lw=1.0)
        a.text(25, 12, r'$\Gamma=1$', color='w', fontsize=8, rotation=33)
        a.set_ylim(al[0], al[-1])
    label(ax[0], '(a)', x=0.04, y=0.97); label(ax[1], '(b)', x=0.04, y=0.97)
    fig.tight_layout(w_pad=1.0)
    fig.savefig('fig_map.pdf'); fig.savefig('render_map.png', dpi=150)


def fig_convergence():
    d = np.load('data/convergence.npz'); Ns = d['Ns']
    fig, ax = plt.subplots(1, 2, figsize=(W_FULL, 2.4), sharey=True)
    for p, Wo in enumerate([1, 10]):
        for i, dl in enumerate([0.5, 0.8, 0.95, 0.99]):
            Z = d['Wo%g_d%g' % (Wo, dl)]
            E = np.max(abs(Z - Z[-1]).reshape(len(Ns), -1), axis=1)[:-1]
            ax[p].semilogy(Ns[:-1], np.maximum(E, 1e-16), 'o-', ms=2.5, color=OI[i], label=r'$\delta=%g$' % dl)
        ax[p].axhline(1e-7, color='0.5', ls='--', lw=0.7); ax[p].set_xlabel(r'$N$')
        label(ax[p], '(%s) $\\mathrm{Wo}=%d$' % ('ab'[p], Wo), x=0.55)
    ax[0].set_ylabel(r'$E(N)$'); ax[0].legend(loc='lower left'); ax[0].set_ylim(1e-15, 1)
    fig.tight_layout(w_pad=0.8)
    fig.savefig('fig_convergence.pdf'); fig.savefig('render_convergence.png', dpi=150)


def fig_stream():
    d = np.load('data/stream.npz'); X = d['X']; Zc = d['Z']; h = float(d['h'])
    cases = d['cases']
    fig, ax = plt.subplots(1, 4, figsize=(W_FULL, 3.6), sharey=True)
    for i in range(4):
        psi = d['psi%d' % i].real
        a = ax[i]
        lv = np.linspace(-np.max(abs(psi)), np.max(abs(psi)), 41)
        for sgn in [1, -1]:
            a.contour(sgn * X, Zc, psi, levels=lv, colors='k', linewidths=0.5, linestyles='solid')
        for k, c in enumerate([0.0, h]):
            a.add_patch(plt.Circle((0, c), 1.0, color=OI[5], alpha=0.35, lw=0))
            a.add_patch(plt.Circle((0, c), 0.5, color='0.35', lw=0))
        a.set_aspect('equal'); a.set_xlim(-2.6, 2.6); a.set_ylim(-2.2, h + 2.2)
        a.set_xlabel(r'$x/b_1$')
        Wo, U2 = cases[i]
        label(a, '(%s)' % 'abcd'[i], x=0.04, y=0.995)
        a.set_title(r'$\mathrm{Wo}=%g$, %s' % (Wo, 'in phase' if U2 > 0 else 'anti-phase'), fontsize=8)
    ax[0].set_ylabel(r'$z/b_1$')
    fig.tight_layout(w_pad=0.3)
    fig.savefig('fig_stream.pdf'); fig.savefig('render_stream.png', dpi=150)


def fig_schematic():
    fig, a = plt.subplots(figsize=(5.4, 2.7))
    for c, b, aa, lab in [(0, 1.0, 0.5, '1'), (3.7, 1.25, 0.6, '2')]:
        a.add_patch(plt.Circle((c, 0), b, color=OI[5], alpha=0.35, lw=0))
        a.add_patch(plt.Circle((c, 0), b, fill=False, color=OI[0], lw=0.8))
        a.add_patch(plt.Circle((c, 0), aa, color='0.45', lw=0))
        a.plot([c], [0], 'k.', ms=3)
        a.text(c, 0.12, r'$O_%s$' % lab, fontsize=9, color='w', ha='center')
        a.annotate('', xy=(c, -aa), xytext=(c, 0), arrowprops=dict(arrowstyle='->', lw=0.7, color='w'))
        a.text(c + 0.06, -0.45 * aa, r'$a_%s$' % lab, fontsize=9, color='w')
        a.annotate('', xy=(c + b * np.cos(-0.75), b * np.sin(-0.75)), xytext=(c, 0),
                   arrowprops=dict(arrowstyle='->', lw=0.7))
        a.text(c + 0.78 * b * np.cos(-0.75) + 0.06, 0.78 * b * np.sin(-0.75) - 0.02, r'$b_%s$' % lab, fontsize=9)
        a.annotate('', xy=(c + 0.45, b + 0.3), xytext=(c - 0.45, b + 0.3),
                   arrowprops=dict(arrowstyle='<->', lw=1.2, color=OI[1]))
        a.text(c, b + 0.42, r'$\mathrm{Re}[U_%s\,e^{-\mathrm{i}\omega t}]\,\boldsymbol{e}_z$' % lab, fontsize=8.5,
               color=OI[1], ha='center')
        a.text(c - 0.72 * b, -0.95 * b, r'$\phi_%s,\,K_%s$' % (lab, lab), fontsize=8.5, color=OI[0], ha='right')
    a.annotate('', xy=(3.7, -1.65), xytext=(0, -1.65), arrowprops=dict(arrowstyle='<->', lw=0.7))
    a.text(1.85, -1.57, r'$h$', ha='center', fontsize=9)
    a.annotate('', xy=(5.75, 0), xytext=(-1.6, 0), arrowprops=dict(arrowstyle='->', lw=0.6, color='0.4'), zorder=0)
    a.text(5.8, -0.05, r'$z$', fontsize=9)
    P = (2.05, 1.35); a.plot(*P, 'k.', ms=3); a.text(P[0] - 0.05, P[1] + 0.1, r'$P$', fontsize=9, ha='center')
    a.plot([0, P[0]], [0, P[1]], color='0.5', lw=0.5); a.plot([3.7, P[0]], [0, P[1]], color='0.5', lw=0.5)
    a.text(1.05, 0.38, r'$r_1$', fontsize=8.5); a.text(2.75, 0.45, r'$r_2$', fontsize=8.5)
    a.text(1.85, 1.95, r'viscous fluid: $\rho,\ \mu$', fontsize=8.5, ha='center')
    a.set_xlim(-1.8, 6.0); a.set_ylim(-1.85, 2.2); a.set_aspect('equal'); a.axis('off')
    fig.savefig('schematic.pdf'); fig.savefig('render_schematic.png', dpi=150)


ALL.update(shell=fig_shell, slipjump=fig_slipjump, energy=fig_energy, map=fig_map, convergence=fig_convergence,
           stream=fig_stream, schematic=fig_schematic)

if __name__ == '__main__':
    for n in (sys.argv[1:] or list(ALL)):
        ALL[n]()


