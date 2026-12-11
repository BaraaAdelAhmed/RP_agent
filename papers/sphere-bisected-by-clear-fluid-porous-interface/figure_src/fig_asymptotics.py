"""Porous-hemisphere translation coefficients scaled by the Darcy friction, f_P/(lam alpha^2), against 1/alpha for
alpha >= 3, extrapolating to the leading-order Darcy limits of code/asymptotics.py (stars at 1/alpha = 0):
(a) normal translation, with the two-term estimate 1/18 + 1/(2 alpha); (b) parallel translation. Grey dashes: the lambda = 1 fit in powers of 1/alpha extended to 1/alpha = 0."""
from common import *

A = np.load(HERE.parent / "results" / "asymptotics.npz")
al, lams = A['alpha'], A['lam']
m = al >= 3.0
x = 1 / al[m]
fig, axs = plt.subplots(1, 2, figsize=(FULL * 0.72, 2.5))
for ax, key, C, lab, name in ((axs[0], 'Knt_P', float(A['Cn']), 'a', r'$f_{n,P}/(\lambda\alpha^2)$'),
                              (axs[1], 'Kpt_P', float(A['Cp']), 'b', r'$f_{p,P}/(\lambda\alpha^2)$')):
    curves = {}
    for j, lam in enumerate(lams):
        y = A[f"{key}_{j}"][m]
        ax.plot(x, y, label=fr"$\lambda={lam:g}$", **style(j))
        curves[fr"$\lambda={lam:g}$"] = y
    c = A[f"{key}_fit_1"]                                   # lambda = 1 fit in powers of 1/alpha (alpha >= 3)
    xs = np.linspace(0, x.max(), 200)
    ax.plot(xs, sum(c[k] * xs ** k for k in range(len(c))), color="0.45", lw=0.7, ls=(0, (2, 2)),
            label=r"fit, $\lambda=1$")
    if key == 'Knt_P':
        ax.plot(xs, C + xs / 2, color="k", lw=0.8, ls=":", label=r"$1/18 + 1/(2\alpha)$")
    ax.plot([0], [C], marker="*", ms=9, color="k", ls="none", label="Darcy limit", clip_on=False, zorder=5)
    ax.set_xlim(0, 0.35); ax.set_ylim(0, None)
    ax.set_xlabel(r"$1/\alpha$"); ax.set_ylabel(name)
    panel_label(ax, lab)
    save_csv("fig_asymptotics", lab, x, curves, xscale="linear", yscale="linear", xname="1/alpha")
axs[0].legend(loc="upper left", handlelength=2.2, fontsize=7)
fig.tight_layout(w_pad=1.5)
savefig(fig, "fig_asymptotics")
