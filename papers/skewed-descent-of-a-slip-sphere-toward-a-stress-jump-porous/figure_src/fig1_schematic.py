"""Fig. 1: schematic of a slip droplet near a porous (Brinkman) layer.
Geometry, regions, parameters and motion only (paper-standards section 5). Author's choice: option C, panel (a)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch, Arc

plt.rcParams.update({"font.size": 9, "mathtext.fontset": "cm", "font.family": "serif"})
FLUID = "#eaf3fb"; DROP = "#f6c667"; DROPEDGE = "#b07a12"; POR = "#d9c9a8"; GRAIN = "#a88c5a"
INK = "#1b1b1b"; BLUE = "#1f5fa8"; GREEN = "#2e7d32"
rng = np.random.default_rng(3)

def arrow(ax, p, q, color=INK, lw=1.2, ms=10, **kw):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw, **kw))

fig, ax = plt.subplots(figsize=(3.4, 3.4))
ax.add_patch(Rectangle((-1.8, 0), 3.6, 2.7, fc=FLUID, ec="none", zorder=0))
ax.add_patch(Rectangle((-1.8, -0.9), 3.6, 0.9, fc=POR, ec="none", zorder=0))
for x, y, r in zip(rng.uniform(-1.8, 1.8, 170), rng.uniform(-0.9, -0.03, 170), rng.uniform(0.035, 0.08, 170)):
    if y + r < 0:
        ax.add_patch(Circle((x, y), r, fc=GRAIN, ec="none", alpha=0.75, zorder=1))
ax.plot([-1.8, 1.8], [0, 0], color=INK, lw=1.0, zorder=3)

a, c = 0.75, (0.0, 1.25)
ax.add_patch(Circle(c, a, fc=DROP, ec=DROPEDGE, lw=1.3, zorder=5))
for s in (0.55, 0.3):  # internal circulation of the drop
    ax.add_patch(Arc(c, 2*a*s, 2*a*s*0.8, theta1=20, theta2=330, color=DROPEDGE, lw=0.7, ls=(0, (2, 2)), zorder=6))
# lengths
ax.annotate("", xy=(1.0, 0), xytext=(1.0, c[1]), arrowprops=dict(arrowstyle="<->", lw=0.8))
ax.text(1.06, 0.62, "$h$")
ax.plot([0, 1.05], [c[1], c[1]], lw=0.5, ls=":", color=INK)
ax.plot([0, -a*np.cos(0.6)], [c[1], c[1] + a*np.sin(0.6)], lw=0.8, color=INK, zorder=7)
ax.text(-0.42, 1.43, "$a$", zorder=7)
# axes
arrow(ax, (-1.6, 0), (-1.0, 0), lw=0.8); arrow(ax, (-1.6, 0), (-1.6, 0.6), lw=0.8)
ax.text(-0.98, -0.02, "$x$", va="top"); ax.text(-1.57, 0.62, "$z$", va="bottom")
# motion
ax.add_patch(Arc(c, 2*a + 0.3, 2*a + 0.3, theta1=65, theta2=120, color=GREEN, lw=1.1))
r = a + 0.15
arrow(ax, (r*np.cos(np.deg2rad(70)), c[1] + r*np.sin(np.deg2rad(70))), (r*np.cos(np.deg2rad(60)), c[1] + r*np.sin(np.deg2rad(60))), color=GREEN)
ax.text(0.12, c[1] + a + 0.22, r"$\Omega_y$", color=GREEN)
arrow(ax, c, (c[0] + 0.6, c[1]), color=BLUE, zorder=9); ax.text(c[0] + 0.45, c[1] + 0.07, "$U_x$", color=BLUE, zorder=9)
arrow(ax, c, (c[0], c[1] - 0.55), color=BLUE, zorder=9); ax.text(c[0] + 0.05, c[1] - 0.5, "$U_z$", color=BLUE, va="top", zorder=9)
# regions
ax.text(-1.7, 2.4, r"$\mu$"); ax.text(-0.5, 0.88, r"$\mu_i$", color="#5a3c00", fontsize=10, zorder=7)
ax.text(0.55, -0.5, r"$K,\ \tilde\mu$", bbox=dict(fc="white", ec="none", alpha=0.75, pad=1.2), zorder=4)
ax.set_xlim(-1.8, 1.8); ax.set_ylim(-0.9, 2.7); ax.set_aspect("equal"); ax.axis("off")
fig.savefig("../figures/fig1_schematic.pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig("schematic_options/fig1_schematic_preview.png", dpi=200, bbox_inches="tight", pad_inches=0.02)
