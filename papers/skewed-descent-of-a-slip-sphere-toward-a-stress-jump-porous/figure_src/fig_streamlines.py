"""Fig. (streamlines): flow in the plane y = 0 around the reference drop (kappa = 1, beta* = 10) at eps = 0.1, in the
lab frame for the normal motion (a, b) and in the frame of the drop for the tangential motion (c, d), from the second solution (data/streamlines, made by code/streamlines.py; no new solves here).
(a) normal approach at an impermeable wall, (b) normal approach over a bed with alpha = 1, (c) tangential motion at
the wall, (d) tangential motion over a bed with alpha = 3 (eta = 1, sigma = 0.3). Colour: speed |u|/U (shared log
scale); the bed is shaded, the wall hatched."""
import pathlib
import numpy as np
from matplotlib.colors import LogNorm
from matplotlib.patches import Circle, Rectangle
from common import plt, FULL, panel_label, savefig, save_csv

D = pathlib.Path(__file__).resolve().parents[1] / "data" / "streamlines"
CASES = [("normal_wall", "a", "normal, impermeable wall"), ("normal_bed", "b", r"normal, bed $\alpha=1$"),
         ("tangential_wall", "c", "tangential, impermeable wall"), ("tangential_bed", "d", r"tangential, bed $\alpha=3$")]


def main():
    fig, axs = plt.subplots(2, 2, figsize=(FULL, 4.6), sharex=True, sharey=True)
    norm = LogNorm(1e-3, 1.0)
    cmap = plt.get_cmap("viridis")
    for ax, (case, lab, title) in zip(axs.flat, CASES):
        d = np.load(D / f"{case}.npz")
        x, z, ux, uz, h = d["x"], d["z"], d["ux"], d["uz"], float(d["h"])
        if case.startswith("tangential"):
            ux = ux - 1.0          # frame moving with the drop (U = 1 along x): the gap flow becomes visible
        sp = np.hypot(ux, uz)
        ax.pcolormesh(x, z, np.clip(sp, 1e-3, 1), norm=norm, cmap=cmap, shading="auto", rasterized=True)
        ax.streamplot(x, z, np.nan_to_num(ux), np.nan_to_num(uz), density=1.3, color="white", linewidth=0.55,
                      arrowsize=0.6, broken_streamlines=True)
        ax.add_patch(Circle((0, h), 1.0, fill=False, ec="k", lw=1.0, zorder=5))
        if "wall" in case:
            ax.add_patch(Rectangle((x[0], -0.35), x[-1] - x[0], 0.35, fc="0.6", ec="k", lw=0.8, hatch="////", zorder=4))
        else:
            ax.add_patch(Rectangle((x[0], -0.35), x[-1] - x[0], 0.35, fc="#d8c7a0", ec="k", lw=0.8, zorder=4))
        ax.set_xlim(x[0], x[-1]); ax.set_ylim(-0.35, z[-1]); ax.set_aspect("equal")
        ax.set_title(title, fontsize=8.5)
        panel_label(ax, lab)
        save_csv("fig15_streamlines", lab, z, {f"|u| at x={x[len(x)//2]:.3f}": sp[:, len(x) // 2]},
                 xscale="linear", yscale="log", xname="z")
    for ax in axs[1]:
        ax.set_xlabel(r"$x/a$")
    for ax in axs[:, 0]:
        ax.set_ylabel(r"$z/a$")
    fig.tight_layout(h_pad=0.8, w_pad=0.6)
    sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
    cb = fig.colorbar(sm, ax=axs, shrink=0.85, pad=0.015)
    cb.set_label(r"$|\boldsymbol{u}|/U$")
    savefig(fig, "fig15_streamlines")


if __name__ == "__main__":
    main()
