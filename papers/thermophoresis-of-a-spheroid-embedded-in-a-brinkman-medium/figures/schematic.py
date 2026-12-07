"""Fig. 1: oblate and prolate spheroid in a fibrous (Brinkman) medium under a far-field temperature gradient."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Ellipse, FancyArrowPatch

plt.rcParams.update({"font.size": 8, "mathtext.fontset": "stix", "font.family": "STIXGeneral"})
OUT = Path(__file__).resolve().parent / "schematic.pdf"

rng = np.random.default_rng(3)
fig, axes = plt.subplots(1, 2, figsize=(3.4, 2.05))
for ax, chi, lab in zip(axes, (1.45, 0.7), ("(a) oblate, $\\varepsilon>0$", "(b) prolate, $\\varepsilon<0$")):
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.0, 2.0); ax.set_aspect("equal"); ax.axis("off")
    # fibrous medium: random short fibres outside the particle
    for _ in range(140):
        x0, y0 = rng.uniform(-2.1, 2.1, 2)
        if (x0 / (chi + 0.25)) ** 2 + (y0 / 1.25) ** 2 < 1:
            continue
        t = rng.uniform(0, np.pi)
        L = 0.28
        ax.plot([x0 - L * np.cos(t), x0 + L * np.cos(t)], [y0 - L * np.sin(t), y0 + L * np.sin(t)],
                color="0.72", lw=0.7, zorder=1)
    ax.add_patch(Ellipse((0, 0), 2 * chi, 2.0, facecolor="#cfe3f2", edgecolor="k", lw=0.9, zorder=3))
    # axes
    ax.annotate("", xy=(0, 1.85), xytext=(0, -1.85), arrowprops=dict(arrowstyle="-|>", lw=0.6, color="k"), zorder=4)
    ax.text(0.08, 1.72, "$z$", zorder=5)
    # semi-axes
    ax.plot([0, chi], [0, 0], color="k", lw=0.6, ls="--", zorder=4)
    ax.text(chi + 0.08, 0.12, "$b(1+\\varepsilon)$", ha="left", fontsize=7, zorder=5,
            bbox=dict(fc="w", ec="none", pad=0.3))
    ax.text(0.08, 0.45, "$b$", zorder=5)
    ax.text(-0.25, -0.62, "$k_p$", fontsize=8, zorder=5)
    # velocity
    ax.add_patch(FancyArrowPatch((-chi - 0.35, 0.4), (-chi - 0.35, -0.5), arrowstyle="-|>",
                                 mutation_scale=7, color="#c0392b", lw=1.0, zorder=5))
    ax.text(-chi - 0.45, 0.5, "$U$", color="#c0392b", zorder=5)
    ax.text(0, -2.0, lab, ha="center", va="bottom", fontsize=8, bbox=dict(fc="w", ec="none", pad=0.5), zorder=6)
# temperature gradient arrow, shared
fig.text(0.5, 0.95, "$\\nabla T_\\infty = E_\\infty\\,\\mathbf{e}_z$   (hot $\\uparrow$)", ha="center", fontsize=8)
fig.text(0.5, 0.88, "medium: $K,\\ \\tilde\\mu,\\ k_A$", ha="center", fontsize=8, color="0.35")
fig.subplots_adjust(left=0.0, right=1.0, bottom=0.0, top=0.86, wspace=0.0)
fig.savefig(OUT)
print("wrote", OUT)
