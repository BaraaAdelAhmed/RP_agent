"""Fig. 1: configuration (geometry, regions, material parameters, forcing). No boundary conditions, no equations."""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge, FancyArrowPatch

HERE = Path(__file__).resolve().parent
plt.rcParams.update({"font.size": 8, "font.family": "serif", "mathtext.fontset": "cm"})

fig, ax = plt.subplots(figsize=(3.4, 3.0))
rng = np.random.default_rng(3)
# Brinkman medium: sparse fixed fibres/obstacles
for _ in range(260):
    x, y = rng.uniform(-2.4, 2.4, 2)
    if np.hypot(x, y) > 1.12:
        ax.add_patch(Circle((x, y), 0.035, color="0.75", lw=0))
ax.add_patch(Circle((0, 0), 1.0, fc="#DDE6F0", ec="k", lw=0.9))
ax.add_patch(Wedge((0, 0), 1.0, 0, 180, width=0.07, fc="#E69F00", ec="k", lw=0.6))
# laser beam with modulated intensity
for x in np.linspace(-0.8, 0.8, 5):
    ax.add_patch(FancyArrowPatch((x, 2.55), (x, 1.25), arrowstyle="-|>", mutation_scale=7, color="#D55E00", lw=0.8))
t = np.linspace(0, 1, 200)
ax.plot(1.25 + 0.9 * t, 2.05 + 0.25 * (1 + np.cos(2 * np.pi * 2 * t)) / 2, color="#D55E00", lw=0.9)
ax.text(2.25, 2.25, r"$q(t)=\bar q\,(1+\cos\omega t)$", fontsize=7, ha="right", va="bottom", color="#D55E00")
# axes and labels
ax.add_patch(FancyArrowPatch((0, 0), (0, 0.75), arrowstyle="-|>", mutation_scale=8, color="k", lw=0.8))
ax.text(0.06, 0.62, r"$z$", fontsize=8)
ax.plot([0, 0.6], [0, 0.8 * 0.6 / 0.75 * 0.0], color="k", lw=0)
ax.plot([0, np.sin(0.6)], [0, np.cos(0.6)], color="k", lw=0.6, ls="--")
ax.text(0.12, 0.28, r"$\theta$", fontsize=8)
ax.annotate("", xy=(-1.0, -0.05), xytext=(0, -0.05), arrowprops=dict(arrowstyle="<->", lw=0.6))
ax.text(-0.55, -0.22, r"$a$", fontsize=8)
ax.text(0.0, -0.55, r"$k_p,\ \alpha_p,\ \rho_p$", ha="center", fontsize=7)
ax.text(1.05, 0.75, "gold cap", fontsize=7)
ax.add_patch(FancyArrowPatch((1.25, -0.2), (1.25, 0.45), arrowstyle="-|>", mutation_scale=9, color="#0072B2", lw=1.2))
ax.text(1.33, 0.05, r"$U(t)$", color="#0072B2", fontsize=8)
ax.text(-2.35, -2.2, r"Brinkman medium: $K,\ \mu,\ \tilde\mu,\ \varepsilon,\ \rho,\ k_e,\ \alpha_e$", fontsize=7)
ax.set_xlim(-2.4, 2.4)
ax.set_ylim(-2.4, 2.65)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig(HERE / "schematic.pdf", bbox_inches="tight", pad_inches=0.02)
