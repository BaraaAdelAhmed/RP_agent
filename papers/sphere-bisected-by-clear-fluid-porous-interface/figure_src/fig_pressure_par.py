"""Pressure of the translation parallel to the interface in the plane y = 0 (results/pressure_par.npz), each panel
scaled by the largest |p| on the sphere so that the shapes can be compared across alpha; contours at multiples of
0.1. Below: pressure on the interface, approached from the porous side, against the distance rho from the axis, on
the same scale."""
import numpy as np
from matplotlib.patches import Circle
from matplotlib.gridspec import GridSpec
from common import plt, panel_label, savefig, save_csv, style, HERE

D = np.load(HERE.parent / "results" / "pressure_par.npz")
x, z, al = D["x"], D["z"], D["alpha"]
fig = plt.figure(figsize=(5.4, 6.6))
gs = GridSpec(3, 2, height_ratios=[1, 1, 0.62], hspace=0.28, wspace=0.12)
levels = np.linspace(-1, 1, 21)
for k in range(4):
    ax = fig.add_subplot(gs[k // 2, k % 2])
    pmax = np.max(np.abs(D["p_sphere"][k]))
    P = D["p"][k] / pmax
    cf = ax.contourf(x, z, np.clip(P, -1, 1), levels=levels, cmap="RdBu_r", zorder=0)
    ax.contour(x, z, P, levels=levels[levels != 0], colors="k", linewidths=0.3, alpha=0.5, zorder=1)
    ax.contour(x, z, P, levels=[0.0], colors="k", linewidths=0.9, linestyles="--", zorder=1)
    ax.add_patch(Circle((0, 0), 1.0, fc="white", ec="k", lw=1.0, zorder=3))
    ax.axhline(0.0, color="k", lw=0.8, zorder=2)
    ax.text(-2.4, 2.35, "porous", fontsize=7, va="top", zorder=4)
    ax.text(-2.4, -2.35, "clear", fontsize=7, va="bottom", zorder=4)
    ax.annotate("", xy=(0.75, 0.5), xytext=(-0.05, 0.5), arrowprops=dict(arrowstyle="-|>", color="#D55E00", lw=1.2),
                zorder=4)
    ax.set_xlim(x[0], x[-1]); ax.set_ylim(z[0], z[-1]); ax.set_aspect("equal")
    ax.text(0.97, 0.96, fr"$\alpha={al[k]:g}$", transform=ax.transAxes, ha="right", va="top", fontsize=8,
            bbox=dict(fc="white", ec="none", pad=1.0, alpha=0.85), zorder=5)
    panel_label(ax, "abcd"[k])
    if k >= 2: ax.set_xlabel(r"$x$")
    else: ax.set_xticklabels([])
    if k % 2 == 0: ax.set_ylabel(r"$z$")
    else: ax.set_yticklabels([])
cax = fig.add_axes([0.93, 0.42, 0.02, 0.45])
cb = fig.colorbar(cf, cax=cax, ticks=[-1, -0.5, 0, 0.5, 1])
cb.set_label(r"$p/\max_{\mathrm{sphere}}|p|$")
ax = fig.add_subplot(gs[2, :])
curves = {}
for k in range(4):
    y = D["p_int_porous"][k] / np.max(np.abs(D["p_sphere"][k]))
    ax.plot(D["rho_i"], y, label=fr"$\alpha={al[k]:g}$", **style(k))
    curves[fr"$\alpha={al[k]:g}$"] = y
ax.axhline(0, color="0.6", lw=0.5)
ax.set_xlim(1, 4); ax.set_xlabel(r"distance from the axis on the interface, $|x|$")
ax.set_ylabel(r"$p/\max_{\mathrm{sphere}}|p|$ at $z = 0$")
ax.legend(loc="upper right", ncol=4, fontsize=7, frameon=False)
panel_label(ax, "e")
save_csv("fig_pressure_par", "e", D["rho_i"], curves, xscale="linear", yscale="linear", xname="rho")
savefig(fig, "fig_pressure_par")
