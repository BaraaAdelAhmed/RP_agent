"""Streamlines of the translation parallel to the interface in the symmetry plane y = 0 (results/streamlines_par.npz)."""
import numpy as np
from matplotlib.patches import Circle, Rectangle
from matplotlib.colors import LogNorm
from common import plt, panel_label, savefig, HERE

D = np.load(HERE.parent / "results" / "streamlines_par.npz")
x, z = D["x"], D["z"]
fig, axs = plt.subplots(2, 2, figsize=(5.4, 5.0), sharex=True, sharey=True)
for k, ax in enumerate(axs.flat):
    ux, uz = D["ux"][k], D["uz"][k]
    sp = np.hypot(ux, uz)
    ax.add_patch(Rectangle((x[0], 0), x[-1] - x[0], z[-1], fc="#ececec", ec="none", zorder=0))
    strm = ax.streamplot(x, z, np.nan_to_num(ux), np.nan_to_num(uz), density=1.25, linewidth=0.6,
                         color=np.nan_to_num(sp, nan=1e-6), cmap="viridis_r", norm=LogNorm(1e-3, 1.0),
                         arrowsize=0.6, zorder=2)
    ax.add_patch(Circle((0, 0), 1.0, fc="white", ec="k", lw=1.0, zorder=3))
    ax.axhline(0.0, color="k", lw=0.8, zorder=1)
    ax.annotate("", xy=(0.75, 0.5), xytext=(-0.05, 0.5), arrowprops=dict(arrowstyle="-|>", color="#D55E00", lw=1.2),
                zorder=4)
    ax.set_xlim(x[0], x[-1])
    ax.set_ylim(z[0], z[-1])
    ax.set_aspect("equal")
    ax.text(0.97, 0.96, fr"$\alpha={D['alpha'][k]:g}$", transform=ax.transAxes, ha="right", va="top", fontsize=8,
            bbox=dict(fc="white", ec="none", pad=1.0, alpha=0.85), zorder=5)
    panel_label(ax, "abcd"[k])
    if k >= 2:
        ax.set_xlabel(r"$x$")
    if k % 2 == 0:
        ax.set_ylabel(r"$z$")
fig.tight_layout(h_pad=1.0, w_pad=0.6)
cb = fig.colorbar(strm.lines, ax=axs, shrink=0.75, pad=0.02)
cb.set_label(r"$|\boldsymbol{u}|$")
savefig(fig, "fig_streamlines_par")
