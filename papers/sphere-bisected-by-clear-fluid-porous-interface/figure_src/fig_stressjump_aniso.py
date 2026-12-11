"""Diffusion anisotropy against the stress-jump coefficient (results/sweep_stressjump_fine.npz), lam = 1, no slip:
(a) D_n/D_p for four alpha; (b) the normal and parallel translation coefficients relative to beta_s = 0, showing that
the stress jump acts on the parallel motion."""
import numpy as np
from common import plt, panel_label, savefig, save_csv, style, FULL, HERE

S = np.load(HERE.parent / "results" / "sweep_stressjump_fine.npz")
bs, al = S["beta_s"], S["alpha"]
fig, axs = plt.subplots(1, 2, figsize=(FULL * 0.8, 2.5))
ca, cb = {}, {}
for k, a in enumerate(al):
    axs[0].plot(bs, S["anis"][k], label=fr"$\alpha={a:g}$", **style(k))
    ca[fr"$\alpha={a:g}$"] = S["anis"][k]
    st = style(k)
    axs[1].plot(bs, S["Kpt_rel"][k], **st)
    axs[1].plot(bs, S["Knt_rel"][k], color=st.get("color"), lw=0.8, alpha=0.6, ls=":")
    cb[fr"Kp alpha={a:g}"] = S["Kpt_rel"][k]
axs[0].axhline(1.0, color="0.5", lw=0.6, ls="--")
axs[0].set_xlabel(r"$\beta_s$"); axs[0].set_ylabel(r"$D_n/D_p$")
axs[1].set_xlabel(r"$\beta_s$"); axs[1].set_ylabel(r"$K^t(\beta_s)/K^t(0)$")
axs[1].text(0.04, 0.95, r"solid: $K_p^t$;  dotted: $K_n^t$", transform=axs[1].transAxes, fontsize=7, va="top")
for a, l in zip(axs, "ab"):
    a.set_xlim(-1, 1); panel_label(a, l)
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper center", ncol=4, fontsize=7, frameon=False, bbox_to_anchor=(0.5, 1.07))
fig.tight_layout(w_pad=1.5)
save_csv("fig_stressjump_aniso", "a", bs, ca, xscale="linear", yscale="linear", xname="beta_s")
save_csv("fig_stressjump_aniso", "b", bs, cb, xscale="linear", yscale="linear", xname="beta_s")
savefig(fig, "fig_stressjump_aniso")
