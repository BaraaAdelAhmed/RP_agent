"""Schematic: slip sphere bisected by the plane boundary between a clear liquid (z < 0) and a porous medium (z > 0),
drawn as an oblique cut-away block. Writes figures/fig1_schematic.pdf."""
import numpy as np
from matplotlib.patches import Polygon, Circle, Ellipse, FancyArrowPatch, Arc
from common import plt, savefig

ACC = "#D55E00"            # accent: motion of the particle
INK = "#222222"
rng = np.random.default_rng(7)

W, D = 4.4, 1.7            # block half-width and depth offset (oblique projection)
dx, dy = 0.62 * D, 0.38 * D
TOP, BOT = 1.95, -1.95


def P(x, z, d=0.0):
    """oblique projection: x right, z up, depth d (0 front, 1 back)"""
    return (x + d * dx, z + d * dy)


fig, ax = plt.subplots(figsize=(4.8, 3.6))
ax.set_aspect("equal")
ax.axis("off")

# --- porous block (z > 0): front face, top face, side face with grain texture
front_P = [P(-W, 0), P(W, 0), P(W, TOP), P(-W, TOP)]
side_P = [P(W, 0), P(W, 0, 1), P(W, TOP, 1), P(W, TOP)]
top_P = [P(-W, TOP), P(W, TOP), P(W, TOP, 1), P(-W, TOP, 1)]
for poly, fc in ((front_P, "#d9d9d9"), (side_P, "#bdbdbd"), (top_P, "#e6e6e6")):
    ax.add_patch(Polygon(poly, closed=True, fc=fc, ec=INK, lw=0.8, zorder=1))
# grains on the front face (avoid the sphere)
for _ in range(520):
    x, z = rng.uniform(-W + 0.08, W - 0.08), rng.uniform(0.06, TOP - 0.06)
    if x * x + z * z < 1.08:
        continue
    r = rng.uniform(0.035, 0.075)
    ax.add_patch(Circle(P(x, z), r, fc="#9e9e9e", ec="#7a7a7a", lw=0.25, zorder=2))
for _ in range(160):
    d, z = rng.uniform(0.05, 0.95), rng.uniform(0.06, TOP - 0.06)
    ax.add_patch(Circle(P(W, z, d), 0.04, fc="#8c8c8c", ec="none", zorder=2))

# --- clear liquid block (z < 0)
front_C = [P(-W, BOT), P(W, BOT), P(W, 0), P(-W, 0)]
side_C = [P(W, BOT), P(W, BOT, 1), P(W, 0, 1), P(W, 0)]
ax.add_patch(Polygon(front_C, closed=True, fc="#f4f7fa", ec=INK, lw=0.8, zorder=1))
ax.add_patch(Polygon(side_C, closed=True, fc="#e3e9ef", ec=INK, lw=0.8, zorder=1))
# faint flow hints in the clear liquid
for z0 in (-0.55, -1.0, -1.45):
    xs = np.linspace(-W + 0.3, W - 0.3, 200)
    zs = z0 - 0.18 * np.exp(-(xs / 1.4) ** 2) * (1 + z0 / 3)
    ax.plot(xs, zs, color="#9fb3c8", lw=0.5, zorder=2)

# --- interface plane edge (medium line weight)
ax.plot(*zip(P(-W, 0), P(W, 0)), color=INK, lw=1.3, zorder=3)
ax.plot(*zip(P(W, 0), P(W, 0, 1)), color=INK, lw=1.3, zorder=3)

# --- sphere: shaded disc, contact circle drawn as an ellipse in the plane z = 0
ns = 60
for i in range(ns):
    f = i / ns
    ax.add_patch(Circle((-0.22 * f, 0.22 * f), 1.0 * (1 - 0.92 * f),
                        fc=plt.cm.Greys(0.62 - 0.5 * f), ec="none", zorder=4))
ax.add_patch(Circle((0, 0), 1.0, fc="none", ec=INK, lw=1.4, zorder=5))
ax.add_patch(Ellipse((0, 0), 2.0, 2 * dy / dx * 0.62, fc="none", ec=INK, lw=0.6, ls=(0, (3, 2)), zorder=5))

# radius
ax.annotate("", xy=(0.707, -0.707), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", lw=0.6, color=INK, mutation_scale=7), zorder=6)
ax.text(0.44, -0.3, r"$a$", fontsize=10, zorder=6)
ax.plot([0], [0], "o", ms=2, color=INK, zorder=6)

# --- motion: translation U (two components) and rotation Omega (accent)
ax.add_patch(FancyArrowPatch((0, 0), (1.85, 0.0), arrowstyle="-|>", mutation_scale=10, lw=1.6, color=ACC,
                             zorder=7))
ax.add_patch(FancyArrowPatch((0, 0), (0.0, 1.75), arrowstyle="-|>", mutation_scale=10, lw=1.6, color=ACC,
                             zorder=7))
ax.text(1.9, -0.25, r"$U_x$", color=ACC, fontsize=10, zorder=7)
ax.text(0.12, 1.55, r"$U_z$", color=ACC, fontsize=10, zorder=7, bbox=dict(fc="white", ec="none", alpha=0.85, pad=0.8))
ax.add_patch(Arc((0, 0), 2.55, 2.55, theta1=110, theta2=200, color=ACC, lw=1.3, zorder=7))
ax.add_patch(FancyArrowPatch((-1.20, -0.42), (-1.12, -0.6), arrowstyle="-|>", mutation_scale=9, lw=1.3,
                             color=ACC, zorder=7))
ax.text(-1.78, 0.62, r"$\boldsymbol{\Omega}$", color=ACC, fontsize=10, zorder=7, bbox=dict(fc="white", ec="none", alpha=0.85, pad=0.8))

# --- coordinate triad (thin)
o = P(-W + 0.55, BOT + 0.45)
for v, lab in (((0.55, 0), "$x$"), ((0, 0.55), "$z$"), ((0.62 * 0.5, 0.38 * 0.5), "$y$")):
    ax.annotate("", xy=(o[0] + v[0], o[1] + v[1]), xytext=o,
                arrowprops=dict(arrowstyle="-|>", lw=0.6, color=INK, mutation_scale=6))
    ax.text(o[0] + 1.25 * v[0] + 0.02, o[1] + 1.25 * v[1] - 0.05, lab, fontsize=8)

# --- region labels (only the parameters that define each region)
ax.text(P(-W, TOP)[0] + 0.15, TOP - 0.38, r"$\mu_e,\ K$", fontsize=10, zorder=8,
        bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.2))
ax.text(-W + 0.15, BOT + 1.15, r"$\mu$", fontsize=10, zorder=8)

ax.set_xlim(-W - 0.1, W + dx + 0.1)
ax.set_ylim(BOT - 0.1, TOP + dy + 0.1)
savefig(fig, "fig1_schematic")
