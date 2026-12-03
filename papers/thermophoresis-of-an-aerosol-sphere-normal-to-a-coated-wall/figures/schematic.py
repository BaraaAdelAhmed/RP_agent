"""Fig. 1: geometry of the problem (redrawn; labels of the manuscript's version overlapped)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, FancyArrowPatch
plt.rcParams.update({"font.family": "DejaVu Serif", "mathtext.fontset": "cm", "font.size": 9})
COAT, SUB, PART, ORANGE, BLUE = "#e8b56f", "#9aa3ad", "#c9dcef", "#d95f02", "#1f78b4"
fig, (A, B) = plt.subplots(1, 2, figsize=(7.0, 3.3), gridspec_kw={"wspace": 0.08})

# (a) three-dimensional view
A.set_xlim(-2.2, 3.6); A.set_ylim(-2.4, 2.4); A.set_aspect("equal"); A.axis("off")
def slab(y0, h, color):
    top = [(-1.9, y0), (1.1, y0), (2.2, y0 + 0.55), (-0.8, y0 + 0.55)]
    front = [(-1.9, y0), (1.1, y0), (1.1, y0 - h), (-1.9, y0 - h)]
    side = [(1.1, y0), (2.2, y0 + 0.55), (2.2, y0 + 0.55 - h), (1.1, y0 - h)]
    for poly, f in ((front, 0.85), (side, 0.7), (top, 1.0)):
        c = np.array(matplotlib.colors.to_rgb(color)) * f
        A.add_patch(Polygon(poly, closed=True, fc=c, ec="k", lw=0.6))
slab(-1.75, 0.25, SUB); slab(-1.4, 0.35, COAT)
for r, c in zip(np.linspace(0.75, 0.05, 25), np.linspace(0, 1, 25)):
    A.add_patch(Circle((0.1 - 0.25 * (0.75 - r), 0.6 + 0.25 * (0.75 - r)), r,
                       fc=plt.cm.Blues(0.85 - 0.6 * c), ec="none"))
A.plot([0.1, 0.1], [1.35, 2.25], "k", lw=0.8); A.text(0.17, 2.2, "$z$")
A.add_artist(FancyArrowPatch((-0.9, 1.0), (-0.9, 2.0), arrowstyle="-|>", mutation_scale=10, color=ORANGE, lw=1.4))
A.text(-1.75, 1.85, r"$E\,\mathbf{e}_z$", color=ORANGE)
A.add_artist(FancyArrowPatch((0.1, -0.2), (0.1, -0.95), arrowstyle="-|>", mutation_scale=10, color=BLUE, lw=1.4))
A.text(0.22, -0.7, r"$U\mathbf{e}_z$", color=BLUE)
A.text(0.95, 1.1, r"particle ($a$, $k_p$)"); A.text(1.0, 1.9, r"gas ($k$, $\eta$)")
A.text(2.3, -0.95, r"coating ($k_c$)", ha="left"); A.text(-0.4, -2.35, r"substrate ($T_s$)", ha="center")
A.text(-2.15, 2.25, "(a)")

# (b) meridian section
B.set_xlim(-2.2, 2.6); B.set_ylim(-2.4, 2.4); B.set_aspect("equal"); B.axis("off")
b, d = 1.45, 0.45
B.add_patch(Rectangle((-2.0, -b - d), 4.2, d, fc=COAT, ec="k", lw=0.6))
B.add_patch(Rectangle((-2.0, -b - d - 0.25), 4.2, 0.25, fc=SUB, ec="k", lw=0.6, hatch="////"))
B.add_patch(Circle((0, 0), 1.0, fc=PART, ec="k", lw=0.8))
B.annotate("", (0, 2.3), (0, -b), arrowprops=dict(arrowstyle="-|>", lw=0.7)); B.text(0.08, 2.2, "$z$")
B.annotate("", (2.45, 0), (-1.9, 0), arrowprops=dict(arrowstyle="-|>", lw=0.7)); B.text(2.38, 0.1, r"$\rho$")
t = np.deg2rad(35); B.plot([0, np.sin(t)], [0, np.cos(t)], "k", lw=0.7)
B.text(0.18, 0.65, "$a$"); B.text(0.03, 0.3, r"$\theta$", fontsize=8)
B.text(-0.45, -0.5, "$k_p$")
B.annotate("", (-1.3, 0), (-1.3, -b), arrowprops=dict(arrowstyle="<|-|>", lw=0.7)); B.text(-1.5, -0.8, "$b$")
B.plot([-1.4, -0.05], [0, 0], "k:", lw=0.6)
B.annotate("", (-1.8, -b), (-1.8, -b - d), arrowprops=dict(arrowstyle="<|-|>", lw=0.6, mutation_scale=6))
B.text(-1.7, -b - d / 2 - 0.08, "$d$", fontsize=8)
B.text(1.05, -b - d / 2 - 0.08, r"coating, $k_c$", fontsize=8)
B.text(1.05, -b - d - 0.5, r"substrate, $T_s$", fontsize=8)
B.add_artist(FancyArrowPatch((1.9, 0.8), (1.9, 1.8), arrowstyle="-|>", mutation_scale=10, color=ORANGE, lw=1.4))
B.text(1.45, 1.95, r"$E\,\mathbf{e}_z$", color=ORANGE)
B.add_artist(FancyArrowPatch((1.4, -0.3), (1.4, -1.0), arrowstyle="-|>", mutation_scale=10, color=BLUE, lw=1.4))
B.text(1.5, -0.75, r"$U\mathbf{e}_z$", color=BLUE)
B.text(-1.95, 1.9, r"gas: $k$, $\eta$"); B.text(-2.15, 2.25, "(b)")
fig.savefig("schematic.pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig("/tmp/claude-0/-home-user/2219ec0a-34dd-5a2f-af57-ca2c4c580f4d/scratchpad/schematic.png", dpi=110, bbox_inches="tight")
