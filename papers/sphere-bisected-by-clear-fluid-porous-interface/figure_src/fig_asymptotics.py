"""(a, b) Porous-hemisphere translation coefficients scaled by the Darcy friction, f_P/(lam alpha^2), against 1/alpha,
approaching the leading-order Darcy limits (dotted lines) of code/asymptotics.py; (c) regime map from code/regime.py."""
from common import *

A = np.load(HERE.parent / "results" / "asymptotics.npz")
R = np.load(HERE.parent / "results" / "regime.npz")
al, lams = A['alpha'], A['lam']
m = al >= 0.3
fig, axs = plt.subplots(1, 3, figsize=(FULL, 2.45))
for ax, key, C, lab, name in ((axs[0], 'Knt_P', float(A['Cn']), 'a', r'$f_{n,P}/(\lambda\alpha^2)$'),
                              (axs[1], 'Kpt_P', float(A['Cp']), 'b', r'$f_{p,P}/(\lambda\alpha^2)$')):
    curves = {}
    for j, lam in enumerate(lams):
        y = A[f"{key}_{j}"][m]
        ax.plot(1 / al[m], y, label=fr"$\lambda={lam:g}$", **style(j))
        curves[fr"$\lambda={lam:g}$"] = y
    ax.axhline(C, color="k", lw=0.8, ls=":", label="Darcy limit")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"$1/\alpha$"); ax.set_ylabel(name)
    ax.set_xlim(0.1, 1 / 0.3)
    panel_label(ax, lab)
    save_csv("fig_asymptotics", lab, 1 / al[m], curves, xscale="log", yscale="log", xname="1/alpha")
axs[0].legend(loc="upper left", handlelength=2.2)
ax = axs[2]
lam, ac, ad = R['lam'], R['alpha_c'], R['alpha_d']
k = np.isfinite(ac)
ax.fill_between(lam[k], 0.01, ac[k], color=COLORS[1], alpha=0.15, lw=0)
ax.plot(lam[k], ac[k], marker="o", ms=3, label=r"$K^c = 0$", **style(1))
kd = np.isfinite(ad)
ax.plot(lam[kd], ad[kd], marker="s", ms=3, label=r"porous share $0.9$", **style(0))
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(0.2, 5); ax.set_ylim(0.01, 10)
ax.set_xlabel(r"$\lambda$"); ax.set_ylabel(r"$\alpha$")
ax.text(0.25, 0.03, "rolls along\nclear liquid", fontsize=7.5, va="bottom")
ax.text(1.3, 0.08, "rolls along\nporous medium", fontsize=7.5, va="bottom")
ax.legend(loc="upper right", handlelength=2.2)
panel_label(ax, "c")
fig.tight_layout(w_pad=1.2)
savefig(fig, "fig_asymptotics")
