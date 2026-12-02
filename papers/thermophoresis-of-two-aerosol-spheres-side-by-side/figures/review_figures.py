"""Second-draft figures: (1) convergence of the collocation solution with the truncation N (error analysis);
(2) regime map of the direction of motion of the two spheres of a pair in the (k1*, k2*) plane.
Run: python3 review_figures.py [conv] [regime]"""
import time
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import tp_pair as tp
from make_figures import CB, W1, W2, cached, log, Nfor, CH


def fig_convergence():
    Ns = np.arange(6, 131, 4)
    cases = [(0.9, 'C0'), (0.99, 'C1'), (0.995, 'C2'), (0.999, 'C3')]

    def run():
        out = {'N': Ns}
        for s, _ in cases:
            cl = 1.0 if s > 0.98 else 0.0
            ref = tp.Pair(d=2 / s, k=(10, 10), Ch=(CH, CH), N=170, cluster=cl)
            Uref, Oref = ref.velocities(); Sref = ref.Tcoef[0]
            eU, eO, eS = [], [], []
            for N in Ns:
                p = tp.Pair(d=2 / s, k=(10, 10), Ch=(CH, CH), N=int(N), cluster=cl)
                U, O = p.velocities()
                eU.append(abs(U[0] / Uref[0] - 1)); eO.append(abs(O[0] / Oref[0] - 1)); eS.append(abs(p.Tcoef[0] / Sref - 1))
            out[f'U_{s}'] = np.array(eU); out[f'O_{s}'] = np.array(eO); out[f'S_{s}'] = np.array(eS)
        return out
    D = cached('convergence_N', run)
    fig, ax = plt.subplots(1, 2, figsize=(W2, 2.4))
    for c, (s, _) in zip(CB, cases):
        for a, key in zip(ax, ('U', 'O')):
            y = np.maximum(D[f'{key}_{s}'], 1e-16)
            a.semilogy(D['N'], y, '-o', color=c, ms=2.2, lw=0.9, label=rf'$s={s}$' if key == 'U' else None)
            if key == 'U':
                ys = np.maximum(D[f'S_{s}'], 1e-16)
                a.semilogy(D['N'], ys, ':', color=c, lw=0.9)
    for a in ax:
        a.axhline(1e-6, color='0.5', lw=0.6, ls='--'); a.set_xlabel(r'truncation $N$'); a.set_ylim(1e-16, 1)
    ax[0].set_ylabel(r'relative error in $U$ (solid), $S_{11}$ (dotted)')
    ax[1].set_ylabel(r'relative error in $\Omega_1$')
    for a, l in zip(ax, 'ab'):
        a.text(0.9, 0.9, f'({l})', transform=a.transAxes)
    fig.legend(loc='upper center', ncol=4, bbox_to_anchor=(0.5, 1.07), frameon=False)
    fig.tight_layout(w_pad=1.5)
    fig.savefig('fig_convergence.pdf'); plt.close(fig)
    return D


def fig_regime():
    ks = np.logspace(-1, 4, 31)

    def run():
        n = len(ks); U1 = np.full((n, n), np.nan); U2 = np.full((n, n), np.nan)
        for i, k1 in enumerate(ks):
            for j, k2 in enumerate(ks):
                if j < i:
                    U1[i, j], U2[i, j] = U2[j, i], U1[j, i]   # equal radii: swap symmetry
                    continue
                u, _ = tp.Pair(d=2 / 0.95, k=(k1, k2), Ch=(CH, CH), N=80).velocities()
                U1[i, j], U2[i, j] = u
        return {'k': ks, 'U1': U1, 'U2': U2}
    return cached('regime', run)


if __name__ == '__main__':
    import sys
    for t in sys.argv[1:] or ['conv', 'regime']:
        t0 = time.time(); {'conv': fig_convergence, 'regime': fig_regime}[t](); log(f'review {t} done in {time.time() - t0:.1f} s')
