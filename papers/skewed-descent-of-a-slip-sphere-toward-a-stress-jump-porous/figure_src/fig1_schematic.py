"""Fig. 1: schematic of a slip droplet above a Brinkman porous bed.
Two colours plus black (blue: drop; sand: bed), shaded sphere and a perspective slab for a three-dimensional feel.
Geometry, regions, parameters and motion only (paper-standards section 5)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Ellipse, FancyArrowPatch, Arc
from matplotlib.colors import LinearSegmentedColormap, to_rgb

plt.rcParams.update({"font.size": 9, "mathtext.fontset": "cm", "font.family": "serif"})
INK = "#111111"
DROPC = np.array(to_rgb("#e6e6e6"))         # the drop: neutral grey shading (no colour)
SAND = np.array(to_rgb("#c8a96a"))          # colour 2: the bed
tone = lambda c, f: tuple(np.clip(c * f + (1 - f) * (f > 1) * 0, 0, 1)) if f <= 1 else tuple(c + (1 - c) * (f - 1))
rng = np.random.default_rng(7)
k, m = 0.55, 0.32                           # oblique projection of the y axis
P = lambda x, y, z: (x + k * y, z + m * y)

def arrow(ax, p, q, lw=1.1, ms=9, z=10):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, color=INK, lw=lw, zorder=z,
                                 shrinkA=0, shrinkB=0, joinstyle="miter", capstyle="butt"))

fig, ax = plt.subplots(figsize=(3.5, 3.4))
X, Y, D = 1.9, 1.1, 0.75                    # half-width, half-depth and thickness of the slab
top = [P(-X, -Y, 0), P(X, -Y, 0), P(X, Y, 0), P(-X, Y, 0)]
front = [P(-X, -Y, 0), P(X, -Y, 0), P(X, -Y, -D), P(-X, -Y, -D)]
side = [P(X, -Y, 0), P(X, Y, 0), P(X, Y, -D), P(X, -Y, -D)]
ax.add_patch(Polygon(top, fc=tone(SAND, 1.45), ec=INK, lw=0.8, zorder=1))
ax.add_patch(Polygon(front, fc=tone(SAND, 1.0), ec=INK, lw=0.8, zorder=1))
ax.add_patch(Polygon(side, fc=tone(SAND, 0.78), ec=INK, lw=0.8, zorder=1))
# pores: flattened on the top face, round on the front face, sheared on the side face
for _ in range(140):
    x, y = rng.uniform(-X + 0.08, X - 0.08), rng.uniform(-Y + 0.08, Y - 0.08)
    if x * x / 0.75 + y * y / 0.3 < 1:      # keep the area under the drop clear for the shadow
        continue
    ax.add_patch(Ellipse(P(x, y, 0), 0.07, 0.03, fc=tone(SAND, 0.75), ec="none", zorder=2))
for _ in range(120):
    x, z = rng.uniform(-X + 0.06, X - 0.06), rng.uniform(-D + 0.06, -0.06)
    ax.add_patch(Ellipse(P(x, -Y, z), 0.075, 0.06, fc=tone(SAND, 0.68), ec="none", zorder=2))
for _ in range(40):
    y, z = rng.uniform(-Y + 0.08, Y - 0.08), rng.uniform(-D + 0.06, -0.06)
    ax.add_patch(Ellipse(P(X, y, z), 0.05, 0.07, angle=30, fc=tone(SAND, 0.55), ec="none", zorder=2))

# soft shadow of the drop on the bed surface
for s, al in ((1.0, 0.10), (0.8, 0.12), (0.6, 0.14)):
    ax.add_patch(Ellipse(P(0.12, 0.05, 0), 1.5 * s, 0.42 * s, fc=tone(SAND, 0.45), ec="none", alpha=al * 2.2, zorder=2))

# shaded sphere: Lambertian shading of colour 1 with a specular highlight
a, h = 0.72, 1.55
c = P(0, 0, h)
n = 500
u, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n))
r2 = u * u + v * v
w = np.sqrt(np.clip(1 - r2, 0, 1))
L = np.array([-0.5, 0.55, 0.67]); L /= np.linalg.norm(L)
lam = np.clip(u * L[0] + v * L[1] + w * L[2], 0, 1)
spec = np.clip(u * L[0] + v * L[1] + w * L[2], 0, 1) ** 40
img = np.zeros((n, n, 4))
for i in range(3):
    img[..., i] = np.clip(DROPC[i] * (0.45 + 0.6 * lam) + 0.35 * spec, 0, 1)
img[..., 3] = (r2 <= 1).astype(float)
ax.imshow(img, extent=(c[0] - a, c[0] + a, c[1] - a, c[1] + a), origin="lower", zorder=5, interpolation="bilinear")
ax.add_patch(Circle(c, a, fc="none", ec=INK, lw=0.9, zorder=6))
ax.add_patch(Ellipse(c, 2 * a, 2 * a * 0.28, fc="none", ec=INK, lw=0.5, ls=(0, (3, 2)), zorder=6))   # equator

# height and radius
base = P(0, 0, 0)
ax.plot([c[0], base[0]], [c[1], base[1]], color=INK, lw=0.5, ls=":", zorder=4)
ax.plot(*c, "o", ms=2.2, color=INK, zorder=10)   # centre, where the radius and the velocity arrows meet
xh = c[0] + a + 1.05
ax.annotate("", xy=(xh, base[1]), xytext=(xh, c[1]), arrowprops=dict(arrowstyle="<->", lw=0.8), zorder=7)
ax.plot([c[0], xh + 0.05], [c[1], c[1]], color=INK, lw=0.4, ls=":", zorder=7)
ax.plot([base[0], xh + 0.05], [base[1], base[1]], color=INK, lw=0.4, ls=":", zorder=3)
ax.text(xh + 0.06, 0.5 * (c[1] + base[1]), "$h$", va="center")
ang = np.deg2rad(140)
ax.plot([c[0], c[0] + a * np.cos(ang)], [c[1], c[1] + a * np.sin(ang)], color=INK, lw=0.8, zorder=7)
ax.text(c[0] - 0.66, c[1] + 0.16, "$a$", fontsize=10, zorder=8)

# motion of the drop
arrow(ax, c, (c[0] + a + 0.45, c[1]), z=9); ax.text(c[0] + a + 0.47, c[1], "$U_x$", va="center", zorder=9)
arrow(ax, c, (c[0], c[1] - a - 0.4), z=9); ax.text(c[0] + 0.07, c[1] - a - 0.12, "$U_z$", va="top", zorder=9)
R = a + 0.17
ax.add_patch(Arc(c, 2 * R, 2 * R, theta1=62, theta2=122, color=INK, lw=1.0, zorder=7))
arrow(ax, (R * np.cos(np.deg2rad(70)), c[1] + R * np.sin(np.deg2rad(70))),
      (R * np.cos(np.deg2rad(59)), c[1] + R * np.sin(np.deg2rad(59))), z=7)
ax.text(-0.12, c[1] + R + 0.07, r"$\Omega_y$")

# axes triad
o = (-2.3, 0.55)
arrow(ax, o, (o[0] + 0.5, o[1]), lw=0.9, ms=7); ax.text(o[0] + 0.55, o[1], "$x$", va="center")
arrow(ax, o, (o[0], o[1] + 0.5), lw=0.9, ms=7); ax.text(o[0] + 0.03, o[1] + 0.52, "$z$", va="bottom")
arrow(ax, o, (o[0] + 0.5 * k, o[1] + 0.5 * m), lw=0.9, ms=7); ax.text(o[0] + 0.5 * k + 0.02, o[1] + 0.5 * m + 0.02, "$y$")

# regions
ax.text(-2.3, 2.45, r"liquid, $\mu$")
ax.text(c[0] - 0.42, c[1] - 0.42, r"$\mu_i$", fontsize=10, zorder=9)
fr = P(0.9, -Y, -0.42)
ax.text(fr[0], fr[1], r"$K,\ \tilde\mu$", ha="center", va="center", zorder=4,
        bbox=dict(fc=tone(SAND, 1.6), ec="none", pad=1.2))

ax.set_xlim(-2.45, 2.75); ax.set_ylim(-1.2, 2.7); ax.set_aspect("equal"); ax.axis("off")
fig.savefig("../figures/fig1_schematic.pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig("schematic_options/fig1_schematic_preview.png", dpi=220, bbox_inches="tight", pad_inches=0.02)
