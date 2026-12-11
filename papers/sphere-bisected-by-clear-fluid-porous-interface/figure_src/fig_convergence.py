"""Relative change of the four diagonal coefficients against the N_r = 24 result, for the six cases of the
convergence table (code/convergence.py), on log axes, with reference slopes."""
from common import *

d = np.load(HERE.parent / "results" / "convergence.npz", allow_pickle=True)
v, N = d['vals'], d['nrs'].astype(float)
fig, ax = plt.subplots(figsize=(COL, 2.5))
curves = {}
for i, c in enumerate("ABCDEF"):
    e = (np.abs(v[i, :3, :4] - v[i, 3, :4]) / np.abs(v[i, 3, :4])).max(1)
    e = np.maximum(e, 1e-12)
    ax.plot(N[:3], e, marker=MARKERS[i], ms=3.5, label=c, **style(i))
    curves[c] = e
x = np.array([12.0, 20.0])
ax.plot(x, 3e-3 * (x / 12) ** -3, color="0.5", lw=0.7)
ax.text(16.5, 2.6e-3, r"$N_r^{-3}$", fontsize=7.5, color="0.4")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xticks([12, 16, 20]); ax.set_xticklabels(["12", "16", "20"]); ax.minorticks_off()
ax.set_xlabel(r"$N_r$"); ax.set_ylabel("max relative change")
ax.legend(ncol=2, loc="center left", bbox_to_anchor=(1.0, 0.5), title="case", handlelength=2.2)
save_csv("fig_convergence", "a", N[:3], curves, xscale="log", yscale="log", xname="N_r")
savefig(fig, "fig_convergence")
