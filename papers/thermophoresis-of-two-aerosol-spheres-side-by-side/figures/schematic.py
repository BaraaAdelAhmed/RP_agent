"""Schematic of the configuration: geometry, coordinates, regions and forcing only (no boundary conditions).
The imposed temperature T_inf = T0 - E_inf x is drawn as a hot (bottom) to cold (top) colour field with faint
isotherms; the spheres are shaded to read as three-dimensional bodies; gas molecules are drawn as small dots."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Arc
from matplotlib.colors import LinearSegmentedColormap, to_rgb

plt.rcParams.update({'font.size': 8, 'font.family': 'serif', 'mathtext.fontset': 'cm'})
a1, a2, d = 0.85, 0.6, 2.35
xmin, xmax, ymin, ymax = -1.75, d + a2 + 1.75, -1.45, 1.5
fig, ax = plt.subplots(figsize=(3.6, 2.45))

# imposed temperature field: hot at the bottom (-x), cold at the top (+x)
heat = LinearSegmentedColormap.from_list('heat', ['#f4a582', '#fbe3d6', '#f7f7f7', '#d6e6f2', '#92c5de'])
Y = np.linspace(ymin, ymax, 300)[:, None] * np.ones((1, 10))
ax.imshow(Y, extent=(xmin, xmax, ymin, ymax), origin='lower', cmap=heat, aspect='auto', zorder=0, alpha=0.9)
for yy in np.linspace(ymin + 0.15, ymax - 0.15, 9):
    ax.plot([xmin, xmax], [yy, yy], color='white', lw=0.5, alpha=0.8, zorder=0.5)
ax.text(xmax - 0.05, ymax - 0.1, 'cold', ha='right', va='top', fontsize=7, color='#2166ac')
ax.text(xmax - 0.05, ymin + 0.08, 'hot', ha='right', va='bottom', fontsize=7, color='#b2182b')

# gas molecules
rng = np.random.default_rng(3)
pts = rng.uniform([xmin, ymin], [xmax, ymax], size=(260, 2))
far = (np.hypot(pts[:, 0], pts[:, 1]) > a1 + 0.06) & (np.hypot(pts[:, 0] - d, pts[:, 1]) > a2 + 0.06)
ax.scatter(pts[far, 0], pts[far, 1], s=0.6, color='0.35', alpha=0.5, zorder=1, linewidths=0)


def shaded_sphere(zc, a, base):
    """Shading with an off-centre highlight so that the disc reads as a sphere."""
    n = 220
    g = np.linspace(-1, 1, n)
    X, Yg = np.meshgrid(g, g)
    R = np.hypot(X, Yg)
    light = np.clip(1 - np.hypot(X + 0.35, Yg - 0.4) / 1.5, 0, 1)
    rgb = np.array(to_rgb(base))
    img = np.ones((n, n, 4))
    img[..., :3] = np.clip(rgb * (0.55 + 0.45 * light[..., None]) + (1 - rgb) * 0.35 * light[..., None] ** 4, 0, 1)
    img[..., 3] = (R <= 1).astype(float)
    ax.imshow(img, extent=(zc - a, zc + a, -a, a), origin='lower', zorder=2, interpolation='bilinear')
    ax.add_patch(Circle((zc, 0), a, fill=False, ec='0.25', lw=0.6, zorder=3))


shaded_sphere(0, a1, '#4a7fb5')
shaded_sphere(d, a2, '#c27c3a')

arrow = dict(arrowstyle='-|>', mutation_scale=8, lw=0.9, color='k')
for (zc, a, lab) in ((0, a1, '1'), (d, a2, '2')):
    ax.plot(zc, 0, 'w.', ms=2.5, zorder=4)
    ax.text(zc - 0.05, 0.08, rf'$O_{lab}$', ha='right', zorder=4, color='white')
    ax.text(zc + 0.42 * a, 0.42 * a, rf'$k_{lab}$', ha='center', zorder=4, color='white')
    ang = np.radians(-35)
    ax.annotate('', xy=(zc + a * np.cos(ang), a * np.sin(ang)), xytext=(zc, 0),
                arrowprops=dict(arrowstyle='-|>', mutation_scale=6, lw=0.6, color='white'), zorder=4)
    ax.text(zc + 0.62 * a * np.cos(ang) + 0.03, 0.62 * a * np.sin(ang) + 0.06, rf'$a_{lab}$', color='white', zorder=4)
    ax.add_patch(FancyArrowPatch((zc, a + 0.04), (zc, a + 0.42), zorder=4, **arrow))
    ax.text(zc + 0.07, a + 0.25, rf'$U_{lab}$', zorder=4)
    ax.add_patch(Arc((zc, 0), 0.62 * a, 0.62 * a, theta1=205, theta2=330, lw=0.7, color='white', zorder=4))
    ax.annotate('', xy=(zc + 0.31 * a * np.cos(np.radians(333)), 0.31 * a * np.sin(np.radians(333))),
                xytext=(zc + 0.31 * a * np.cos(np.radians(320)), 0.31 * a * np.sin(np.radians(320))),
                arrowprops=dict(arrowstyle='-|>', mutation_scale=5, lw=0.6, color='white'), zorder=4)
    ax.text(zc - 0.1, -0.5 * a, rf'$\Omega_{lab}$', fontsize=7, ha='right', color='white', zorder=4)

# line of centres, coordinate triad, distance, forcing
ax.plot([a1, d - a2], [0, 0], color='0.2', lw=0.6, zorder=1.5)
ax.add_patch(FancyArrowPatch((d + a2, 0), (d + a2 + 0.65, 0), arrowstyle='-|>', mutation_scale=8, lw=0.6,
                             color='0.2', zorder=1.5))
ax.text(d + a2 + 0.68, -0.04, r'$z$', va='center')
ox, oy = -1.45, -1.1
ax.add_patch(FancyArrowPatch((ox, oy), (ox, oy + 0.55), arrowstyle='-|>', mutation_scale=7, lw=0.6))
ax.add_patch(FancyArrowPatch((ox, oy), (ox + 0.55, oy), arrowstyle='-|>', mutation_scale=7, lw=0.6))
ax.text(ox + 0.04, oy + 0.5, r'$x$'); ax.text(ox + 0.5, oy + 0.05, r'$z$')
ax.plot(ox, oy, 'o', mfc='white', mec='k', ms=4.5, zorder=5); ax.plot(ox, oy, 'k.', ms=1.2, zorder=6)
ax.text(ox - 0.12, oy - 0.2, r'$y$')
ax.annotate('', xy=(0, -a1 - 0.22), xytext=(d, -a1 - 0.22), arrowprops=dict(arrowstyle='<->', lw=0.6))
ax.plot([0, 0], [-0.05, -a1 - 0.27], color='0.3', lw=0.4, ls=':')
ax.plot([d, d], [-0.05, -a1 - 0.27], color='0.3', lw=0.4, ls=':')
ax.text(d / 2, -a1 - 0.4, r'$d$', ha='center')
gx = d + a2 + 1.3
ax.add_patch(FancyArrowPatch((gx, 1.0), (gx, 0.35), **arrow))
ax.text(gx - 0.08, 0.78, r'$\nabla T_\infty$', fontsize=7, ha='right')
ax.text(gx - 0.08, 0.5, r'$=-E_\infty\mathbf{e}_x$', fontsize=7, ha='right')
ax.text(xmin + 0.08, ymax - 0.1, 'gas', fontsize=7, ha='left', va='top')
ax.text(xmin + 0.08, ymax - 0.38, r'$k,\mu,\rho,\ell$', fontsize=7, ha='left', va='top')
ax.set_xlim(xmin, xmax); ax.set_ylim(ymin, ymax)
ax.set_aspect('equal'); ax.axis('off')
fig.savefig('schematic.pdf', bbox_inches='tight', pad_inches=0.01, dpi=400)
