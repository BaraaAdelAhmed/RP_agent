"""Half-sum estimate: ratio of each diagonal coefficient to the mean of the two unbounded media (results/derived.npz)."""
import numpy as np
from common import plt, style, panel_label, save_csv, savefig, FULL, HERE

D = np.load(HERE.parent / "results" / "derived.npz")
al, lams = D["alpha"], list(D["lam"])
j1 = lams.index(1.0)
fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.6))
cur_a = {r"$K_n^t$": D["half_Knt"][j1, :, 0], r"$K_p^t$": D["half_Kpt"][j1, :, 0],
         r"$K_n^r$": D["half_Knr"][j1, :, 0], r"$K_p^r$": D["half_Kpr"][j1, :, 0]}
cur_b = {fr"$\lambda={l:g}$": D["half_Knt"][j, :, 0] for j, l in enumerate(lams)}
for k, (ax, cur) in enumerate(zip(axs, (cur_a, cur_b))):
    for i, (lab, y) in enumerate(cur.items()):
        ax.plot(al, y, label=lab, **style(i))
    ax.axhline(1.0, color="0.6", lw=0.5, ls=":")
    ax.set_xscale("log")
    ax.set_xlim(al[0], al[-1])
    ax.set_xlabel(r"$\alpha$")
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=4, fontsize=7, handlelength=1.8, columnspacing=1.0)
    panel_label(ax, "ab"[k])
    save_csv("fig_halfsum", "ab"[k], al, cur, xscale="log", yscale="linear", xname="alpha")
axs[0].set_ylabel(r"$K/K_{\mathrm{half}}$  ($\lambda=1$, $\beta=\infty$)")
axs[1].set_ylabel(r"$K_n^t/K_{n,\mathrm{half}}^t$  ($\beta=\infty$)")
fig.tight_layout(w_pad=2.0)
savefig(fig, "fig_halfsum")
