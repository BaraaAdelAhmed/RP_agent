"""Fig. 1: schematic of the configuration (oblique cut-away view). Geometry, regions, parameters and forcing only."""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt                       # noqa: E402
from matplotlib.patches import Polygon, Circle, FancyArrowPatch   # noqa: E402
import numpy as np                                    # noqa: E402

OUT = Path(__file__).resolve().parents[1] / 'figures'
plt.rcParams.update({'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 8.5})

ACC = '#c0392b'          # accent: the particle and its motion
G1, G2, G3 = '#4d4d4d', '#9a9a9a', '#d9d9d9'
ox, oy = 0.42, 0.26      # oblique projection of the depth axis y


def P(x, y, z):
    return (x + ox * y, z + oy * y)


def face(ax, pts, **kw):
    ax.add_patch(Polygon([P(*p) for p in pts], closed=True, **kw))


def main():
    h1, h2, h, H, D, wt, bd = 2.0, 3.0, 2.0, 5.2, 3.0, 0.9, 1.5
    xl, xr = -h1 - wt, h2 + wt
    fig, ax = plt.subplots(figsize=(3.4, 2.9))
    ax.set_aspect('equal')
    ax.axis('off')

    # bed block (front face, top face, right face), fibrous texture
    face(ax, [(xl, 0, 0), (xr, 0, 0), (xr, D, 0), (xl, D, 0)], fc='#e6e1d6', ec=G1, lw=0.6, zorder=1)
    face(ax, [(xr, 0, 0), (xr, D, 0), (xr, D, -bd), (xr, 0, -bd)], fc='#cfc8b8', ec=G1, lw=0.6, zorder=1)
    face(ax, [(xl, 0, -bd), (xr, 0, -bd), (xr, 0, 0), (xl, 0, 0)], fc='#ddd6c6', ec=G1, lw=0.6, zorder=2)
    rng = np.random.default_rng(3)
    for _ in range(170):
        x0, z0 = rng.uniform(xl + 0.1, xr - 0.1), rng.uniform(-bd + 0.08, -0.08)
        th = rng.uniform(0, np.pi)
        L = rng.uniform(0.25, 0.6)
        dx, dz = 0.5 * L * np.cos(th), 0.5 * L * np.sin(th) * 0.35
        ax.plot([x0 - dx, x0 + dx], [max(z0 - dz, -bd + 0.03), min(z0 + dz, -0.03)], color='#8c8270', lw=0.45,
                alpha=0.8, zorder=3, solid_capstyle='round')

    # back wall edges (depth) and the walls: left and right solid blocks resting on the bed
    for xa, xb in ((xl, -h1), (h2, xr)):
        face(ax, [(xa, 0, 0), (xb, 0, 0), (xb, D, 0), (xa, D, 0)], fc='#bdbdbd', ec=G1, lw=0.5, zorder=4)
        face(ax, [(xa, 0, H), (xb, 0, H), (xb, D, H), (xa, D, H)], fc='#e3e3e3', ec=G1, lw=0.6, zorder=6)
        face(ax, [(xa, 0, 0), (xb, 0, 0), (xb, 0, H), (xa, 0, H)], fc='#cfcfcf', ec=G1, lw=0.6, zorder=7)
    face(ax, [(-h1, 0, 0), (-h1, D, 0), (-h1, D, H), (-h1, 0, H)], fc='#b0b0b0', ec=G1, lw=0.5, zorder=5)
    face(ax, [(xr, 0, 0), (xr, D, 0), (xr, D, H), (xr, 0, H)], fc='#a8a8a8', ec=G1, lw=0.6, zorder=6)
    # far wall inner face (right wall, seen from inside the channel) as a faint plane
    face(ax, [(h2, 0, 0), (h2, D, 0), (h2, D, H), (h2, 0, H)], fc='#f2f2f2', ec=G2, lw=0.4, zorder=4.5)

    # gas: faint hot-top / cold-bottom shading in the channel (back plane y = D)
    n = 40
    for i in range(n):
        z0, z1 = H * i / n, H * (i + 1) / n
        t = (i + 0.5) / n
        col = (0.97 - 0.06 * (1 - t), 0.95 - 0.05 * (1 - t), 0.95 + 0.03 * (1 - t))
        col = (1.0 - 0.10 * (1 - t) * 0.6, 0.97 - 0.02 * (1 - t), 0.93 + 0.06 * (1 - t))
        face(ax, [(-h1, D, z0), (h2, D, z0), (h2, D, z1), (-h1, D, z1)], fc=col, ec='none', zorder=3.5)

    # sphere (accent, shaded), centred at (0, D/2, h)
    cx, cz = P(0.0, D / 2, h)
    for r, a in zip(np.linspace(1.0, 0.15, 14), np.linspace(0.0, 1.0, 14)):
        c = np.array(matplotlib.colors.to_rgb(ACC)) * (0.75 + 0.25 * a) + 0.25 * a * (1 - np.array(
            matplotlib.colors.to_rgb(ACC)))
        ax.add_patch(Circle((cx - 0.28 * (1 - r), cz + 0.28 * (1 - r)), r, fc=np.clip(c, 0, 1), ec='none',
                            zorder=9))
    ax.add_patch(Circle((cx, cz), 1.0, fc='none', ec='#7b241c', lw=0.7, zorder=10))
    # velocity arrow U toward the bed
    ax.add_patch(FancyArrowPatch((cx + 1.25, cz + 0.55), (cx + 1.25, cz - 0.75), arrowstyle='-|>',
                                 mutation_scale=9, color=ACC, lw=1.2, zorder=11))
    ax.text(cx + 1.42, cz - 0.15, r'$U$', color=ACC, zorder=11)

    # dimensions: d1, d2 (from the sphere axis to the walls), z0 (centre to bed surface), a
    yb = D / 2
    for xa, xb, lab, zz in ((-h1, 0.0, r'$d_1$', h + 1.4), (0.0, h2, r'$d_2$', h + 1.4)):
        p0, p1 = P(xa, yb, zz), P(xb, yb, zz)
        ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle='<|-|>', mutation_scale=6, color=G1, lw=0.6, zorder=12))
        ax.text(0.5 * (p0[0] + p1[0]), p0[1] + 0.12, lab, ha='center', va='bottom', zorder=12)
    ax.plot(*zip(P(0, yb, h - 1.0), P(0, yb, h + 1.65)), color=G1, lw=0.4, ls=(0, (3, 2)), zorder=11)
    p0, p1 = P(-0.0, yb, 0.0), P(0.0, yb, h)
    q0, q1 = (p0[0] - 1.35, p0[1]), (p1[0] - 1.35, p1[1])
    ax.add_patch(FancyArrowPatch(q0, q1, arrowstyle='<|-|>', mutation_scale=6, color=G1, lw=0.6, zorder=12))
    ax.plot([q1[0], p1[0] - 1.0], [q1[1], q1[1]], color=G1, lw=0.4, ls=(0, (3, 2)), zorder=11)
    ax.text(q0[0] - 0.1, 0.5 * (q0[1] + q1[1]), r'$z_0$', ha='right', va='center', zorder=12)
    ax.plot([cx, cx + 0.71], [cz, cz + 0.71], color='white', lw=0.7, zorder=12)
    ax.text(cx + 0.18, cz + 0.42, r'$a$', color='white', fontsize=8, zorder=12)

    # temperature gradient (hot above, cold bed below)
    gx = xr + ox * D + 0.9
    ax.add_patch(FancyArrowPatch(P(gx, 0, 0.6), P(gx, 0, H - 0.2), arrowstyle='-|>', mutation_scale=9,
                                 color=G1, lw=1.0, zorder=12))
    ax.text(*P(gx + 0.15, 0, 0.5 * H), r'$\nabla T_\infty$', ha='left', va='center')
    ax.text(*P(gx, 0, H - 0.05), 'hot', ha='center', va='bottom', fontsize=7.5, color=G1)
    ax.text(*P(gx, 0, 0.45), 'cold', ha='center', va='top', fontsize=7.5, color=G1)

    # region labels (parameters that define each region only)
    ax.text(*P(xl + 0.15, 0, -bd + 0.22), r'Brinkman bed $\;K,\ \mu_e,\ k_b$', fontsize=7.5, va='bottom',
            zorder=13, bbox=dict(fc='#ddd6c6', ec='none', pad=0.6))
    ax.text(*P(-h1 + 0.25, D, H - 0.25), r'gas $\;\mu,\ k$', fontsize=7.5, va='top', zorder=13)
    ax.text(cx - 1.25, cz + 0.75, r'$k_p$', fontsize=8, color=ACC, zorder=13)
    ax.text(*P(xl + 0.45 * wt, 0, H * 0.5), 'wall', rotation=90, ha='center', va='center', fontsize=7,
            color=G1, zorder=13)
    ax.text(*P(h2 + 0.55 * wt, 0, H * 0.5), 'wall', rotation=90, ha='center', va='center', fontsize=7,
            color=G1, zorder=13)

    # axes at the origin on the bed surface below the sphere axis
    o = P(0.0, 0.0, 0.0)
    for (dx, dz), lab in (((0.9, 0.0), r'$x$'), ((0.0, 0.9), r'$z$'), ((ox * 0.9, oy * 0.9), r'$y$')):
        ax.add_patch(FancyArrowPatch(o, (o[0] + dx, o[1] + dz), arrowstyle='-|>', mutation_scale=6, color='k',
                                     lw=0.7, zorder=14))
        ax.text(o[0] + dx * 1.18 + (0.05 if lab == r'$y$' else 0), o[1] + dz * 1.18, lab, ha='center',
                va='center', fontsize=8, zorder=14)
    ax.plot(*o, 'o', ms=2.0, color='k', zorder=14)
    ax.text(o[0] - 0.12, o[1] - 0.12, r'$O$', ha='right', va='top', fontsize=7.5, zorder=14)

    x0, z0 = P(xl, 0, -bd)
    x1, z1 = P(gx + 1.1, 0, H)
    z1 = max(z1, P(0, D, H)[1])
    ax.set_xlim(x0 - 0.35, x1 + 0.1)
    ax.set_ylim(z0 - 0.1, z1 + 0.15)
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / 'schematic.pdf', bbox_inches='tight', pad_inches=0.02)
    fig.savefig(OUT / 'schematic.png', dpi=300, bbox_inches='tight', pad_inches=0.02)


if __name__ == '__main__':
    main()
