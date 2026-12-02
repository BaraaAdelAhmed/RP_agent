"""Effect of the normalized surface coefficients C_m* = C_m l/a, C_t* = C_t l/a and C_hs = C_h/C_s on the
thermophoresis of a pair side by side (cf. the parametric figures of Faltas et al. 2025).
Identical spheres are computed with Kn = 1 and Ct = Ct*, Cm = Cm* (a1 = a2 = 1).  Run: python3 param_figures.py"""
import os, time
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import tp_pair as tp
from make_figures import CB, W2, cached, log, Nfor

CS = 1.17
CT0, CM0 = 2.18 * 0.05, 1.14 * 0.05          # default reduced coefficients (Kn = 0.05)
KS = [0, 1, 10]                               # conductivity ratios (as in Faltas et al. 2025)
CHS = [(0.0, '--'), (1.0, '-'), (3.0 / CS, ':')]  # C_h/C_s = 0, 1 and 2.56 (C_h = 3)
SP = 0.95                                      # separation parameter of the pair


def pair(k, ct, cm, chs, s=SP, k2=None, a2=1.0):
    k2 = k if k2 is None else k2
    p = tp.Pair(a2=a2, d=(1 + a2) / s, k=(k, k2), Kn=1.0, Ct=(ct, ct), Cm=(cm, cm), Cs=(CS, CS),
                Ch=(chs * CS, chs * CS), N=Nfor(s))
    return p.velocities()


def single(k, ct, cm, chs):
    return tp.U0_single(k=k, Kn=1.0, Ct=ct, Cm=cm, Cs=CS, Ch=chs * CS)


def sweep(name, xs, fun):
    def run():
        out = {'x': xs}
        for k in KS:
            for chs, _ in CHS:
                U, O, U0 = [], [], []
                for x in xs:
                    ct, cm = fun(x)
                    u, o = pair(k, ct, cm, chs); U.append(u[0]); O.append(o[0]); U0.append(single(k, ct, cm, chs))
                out[f'U_{k}_{chs:.3f}'] = np.array(U); out[f'O_{k}_{chs:.3f}'] = np.array(O)
                out[f'U0_{k}_{chs:.3f}'] = np.array(U0)
        return out
    return cached(name, run)


def plot_sweep(D, xlabel, fname, xmax):
    fig, ax = plt.subplots(1, 3, figsize=(W2, 2.35))
    for c, k in zip(CB, KS):
        for chs, ls in CHS:
            key = f'{k}_{chs:.3f}'
            lab = rf'$k^*={k:g}$' if chs == 1.0 else None
            ax[0].plot(D['x'], D['U_' + key], ls, color=c, label=lab)
            ax[1].plot(D['x'], D['U_' + key] - D['U0_' + key], ls, color=c)
            ax[2].plot(D['x'], D['O_' + key], ls, color=c)
    ax[0].axhline(0, color='0.6', lw=0.5)
    ax[0].set_ylabel(r'$U\,T_0/(\nu E_\infty)$'); ax[1].set_ylabel(r'$(U-U^{(0)})\,T_0/(\nu E_\infty)$')
    ax[2].set_ylabel(r'$\Omega_1 a\,T_0/(\nu E_\infty)$'); ax[2].axhline(0, color='0.6', lw=0.5)
    for a, l in zip(ax, 'abc'):
        a.set_xlabel(xlabel); a.set_xlim(0, xmax); a.text(0.04, 0.9, f'({l})', transform=a.transAxes)
    for chs, ls in CHS:
        ax[0].plot([], [], ls, color='k', label=rf'$C_h/C_s={chs:.2g}$')
    fig.legend(loc='upper center', ncol=6, bbox_to_anchor=(0.5, 1.08), frameon=False)
    fig.tight_layout(w_pad=1.2)
    fig.savefig(fname); plt.close(fig)


def fig_cm():
    xs = np.linspace(0, 0.3, 121)
    D = sweep('param_cm', xs, lambda x: (CT0, x))
    plot_sweep(D, r'$C_m^*=C_m\ell/a$', 'fig_cm.pdf', 0.3)


def fig_ct():
    xs = np.linspace(0, 0.5, 121)
    D = sweep('param_ct', xs, lambda x: (x, CM0))
    plot_sweep(D, r'$C_t^*=C_t\ell/a$', 'fig_ct.pdf', 0.5)


def fig_ch():
    xs = np.linspace(0, 4, 121)

    def run():
        out = {'x': xs}
        for k in (0, 1, 10, 100):
            U, U0 = [], []
            for x in xs:
                u, _ = pair(k, CT0, CM0, x); U.append(u[0]); U0.append(single(k, CT0, CM0, x))
            out[f'U_{k}'] = np.array(U); out[f'U0_{k}'] = np.array(U0)
        for k2 in (100, 1000):
            U1, U2 = [], []
            for x in xs:
                u, _ = pair(1, CT0, CM0, x, k2=k2); U1.append(u[0]); U2.append(u[1])
            out[f'P1_{k2}'] = np.array(U1); out[f'P2_{k2}'] = np.array(U2)
        return out
    D = cached('param_ch', run)
    fig, ax = plt.subplots(1, 3, figsize=(W2, 2.35))
    for c, k in zip(CB, (0, 1, 10, 100)):
        ax[0].plot(D['x'], D[f'U_{k}'], '-', color=c, label=rf'$k^*={k:g}$')
        ax[0].plot(D['x'], D[f'U0_{k}'], ':', color=c, lw=0.8)
        if k != 100:  # U/U0 diverges where U0 changes sign (k* = 100), so it is shown in panel (a) only
            ax[1].plot(D['x'], D[f'U_{k}'] / D[f'U0_{k}'], '-', color=c)
    for c, k2 in zip(CB[4:], (100, 1000)):
        ax[2].plot(D['x'], D[f'P1_{k2}'], '-', color=c, label=rf'$k_2^*={k2:g}$: sphere 1')
        ax[2].plot(D['x'], D[f'P2_{k2}'], '--', color=c, label=rf'$k_2^*={k2:g}$: sphere 2')
    for a in (ax[0], ax[2]):
        a.axhline(0, color='0.6', lw=0.5)
    ax[1].set_ylim(0.8, 1.05)
    ax[0].set_ylabel(r'$U\,T_0/(\nu E_\infty)$'); ax[1].set_ylabel(r'$U/U^{(0)}$')
    ax[2].set_ylabel(r'$U_i\,T_0/(\nu E_\infty)$')
    for a, l in zip(ax, 'abc'):
        a.set_xlabel(r'$C_h/C_s$'); a.set_xlim(0, 4); a.text(0.04, 0.06, f'({l})', transform=a.transAxes)
    h0, l0 = ax[0].get_legend_handles_labels(); h2, l2 = ax[2].get_legend_handles_labels()
    fig.legend(h0 + h2, l0 + l2, loc='upper center', ncol=4, bbox_to_anchor=(0.5, 1.13), frameon=False)
    fig.tight_layout(w_pad=1.2)
    fig.savefig('fig_ch.pdf'); plt.close(fig)


if __name__ == '__main__':
    import sys
    for t in sys.argv[1:] or ['ch', 'cm', 'ct']:
        t0 = time.time(); {'cm': fig_cm, 'ct': fig_ct, 'ch': fig_ch}[t](); log(f'param {t} done in {time.time() - t0:.1f} s')
