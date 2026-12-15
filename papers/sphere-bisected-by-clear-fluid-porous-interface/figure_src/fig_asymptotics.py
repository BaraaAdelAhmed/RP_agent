"""Approach of the translation coefficients to the Darcy limits of code/asymptotics.py, against 1/alpha for
alpha >= 2: whole-sphere coefficient f/(lam alpha^2) for four viscosity ratios (the clear hemisphere adds
O(1/(lam alpha^2)), which separates the curves), the porous-hemisphere part for lambda = 1 (its lambda dependence
is below 2.4 %), and the Darcy limits (stars at 1/alpha = 0). (a) normal translation, with 1/18 + 1/(2 alpha);
(b) parallel translation."""
from common import *

A = np.load(HERE.parent / "results" / "asymptotics.npz")
al, lams = A['alpha'], A['lam']
m = al >= 2.0
x = 1 / al[m]
fig, axs = plt.subplots(1, 2, figsize=(FULL * 0.8, 2.6))
for ax, key, C, lab, name in ((axs[0], 'Knt', float(A['Cn']), 'a', r'$f_n/(\lambda\alpha^2)$'),
                              (axs[1], 'Kpt', float(A['Cp']), 'b', r'$f_p/(\lambda\alpha^2)$')):
    curves = {}
    for j, lam in enumerate(lams):
        y = A[f"{key}_{j}"][m]
        ax.plot(x, y, label=fr"$\lambda={lam:g}$", **style(j))
        curves[fr"$\lambda={lam:g}$"] = y
    yP = A[f"{key}_P_1"][m]
    ax.plot(x, yP, color="0.3", lw=1.6, alpha=0.55, label=r"porous half, $\lambda=1$")
    curves["porous, lambda=1"] = yP
    xs = np.linspace(0, x.max(), 200)
    if key == 'Knt':
        ax.plot(xs, C + xs / 2, color="k", lw=0.8, ls=":", label=r"$1/18 + 1/(2\alpha)$")
    c = A[f"{key}_P_fit_1"]
    xe = np.linspace(0, x.min(), 50)
    ax.plot(xe, sum(c[k] * xe ** k for k in range(len(c))), color="0.3", lw=0.8, ls=(0, (2, 2)))
    ax.plot([0], [C], marker="*", ms=10, color="k", ls="none", label="Darcy limit", clip_on=False, zorder=5)
    ax.set_xlim(0, 0.5); ax.set_ylim(0, None)
    ax.set_xlabel(r"$1/\alpha$"); ax.set_ylabel(name)
    panel_label(ax, lab)
    save_csv("fig_asymptotics", lab, x, curves, xscale="linear", yscale="linear", xname="1/alpha")
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper center", ncol=4, fontsize=7, handlelength=2.2, frameon=False, bbox_to_anchor=(0.5, 1.12))
fig.tight_layout(w_pad=1.5)
savefig(fig, "fig_asymptotics")
