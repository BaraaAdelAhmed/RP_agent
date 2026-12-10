"""Dissipation budget and exchange flow across the interface (results/creative.npz)."""
import numpy as np
from common import plt, style, panel_label, save_csv, savefig, FULL, HERE, MARKERS

D = np.load(HERE.parent / "results" / "creative.npz")
res, terms, al = D["res"], list(D["terms"]), D["alpha"]
work = res[..., 0]


def share(t, ib, case):
    return res[:, ib, case, 1 + terms.index(t)] / work[:, ib, case]


fig, axs = plt.subplots(1, 3, figsize=(FULL, 2.45))
labels = {'visc_C': 'viscous, clear', 'visc_P': 'viscous, porous', 'darcy': 'Darcy friction', 'slip': 'slip',
          'far': r'beyond $r=8$'}
for k, ib in enumerate((0, 1)):
    ax = axs[k]
    cur = {}
    for case, ls in ((0, '-'), (1, '--')):
        for i, t in enumerate(['visc_C', 'visc_P', 'darcy', 'slip', 'far']):
            if t == 'far':
                y = 1 - share('total', ib, case)
            elif t == 'slip':
                if ib == 0:
                    continue
                y = share('slip_C', ib, case) + share('slip_P', ib, case)
            else:
                y = share(t, ib, case)
            st = style(i)
            ax.plot(al, y, color=st["color"], ls=ls, marker=MARKERS[i], ms=3,
                    label=labels[t] if case == 0 else None)
            cur[f"{labels[t]} ({'normal' if case == 0 else 'parallel'})"] = y
    ax.set_xscale("log")
    ax.set_xlim(al[0] * 0.9, al[-1] * 1.1)
    ax.set_ylim(0, 0.8)
    ax.set_xlabel(r"$\alpha$")
    ax.set_ylabel(fr"share of the work  ($\beta={'\\infty' if ib == 0 else '1'}$)")
    panel_label(ax, "ab"[k])
    save_csv("fig_creative", "ab"[k], al, cur, xscale="log", yscale="linear", xname="alpha")
h, l = axs[1].get_legend_handles_labels()
fig.legend(h, l, loc="upper center", ncol=5, bbox_to_anchor=(0.36, 1.08), fontsize=7)
ax = axs[2]
Qn, Qs = res[:, 0, 0, -1] / np.pi, res[:, 1, 0, -1] / np.pi
rn, rs = res[:, 0, 0, -2], res[:, 1, 0, -2]
ax.plot(al, Qn, marker="o", ms=3, label=r"$Q/\pi$, $\beta=\infty$", **style(0))
ax.plot(al, Qs, marker="s", ms=3, label=r"$Q/\pi$, $\beta=1$", **style(1))
ax.plot(al, rn, marker="^", ms=3, label=r"$\rho_0$, $\beta=\infty$", **style(2))
ax.plot(al, rs, marker="v", ms=3, label=r"$\rho_0$, $\beta=1$", **style(3))
ax.set_xscale("log")
ax.set_xlim(al[0] * 0.9, al[-1] * 1.1)
ax.set_xlabel(r"$\alpha$")
ax.set_ylabel(r"collar flux, reversal radius")
ax.legend(loc="upper right", ncol=1, fontsize=7)
panel_label(ax, "c")
save_csv("fig_creative", "c", al, {"Q/pi noslip": Qn, "Q/pi beta1": Qs, "rho0 noslip": rn, "rho0 beta1": rs}, xscale="log", yscale="linear", xname="alpha")
fig.tight_layout(w_pad=1.2)
savefig(fig, "fig_creative")
