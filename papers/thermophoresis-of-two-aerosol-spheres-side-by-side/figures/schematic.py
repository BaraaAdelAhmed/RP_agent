"""Schematic of the configuration (geometry, coordinates, forcing only; no boundary conditions)."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Arc

plt.rcParams.update({'font.size': 8, 'font.family': 'serif', 'mathtext.fontset': 'cm'})
fig, ax = plt.subplots(figsize=(3.4, 2.2))
a1, a2, d = 0.8, 0.55, 2.4
arrow = dict(arrowstyle='-|>', mutation_scale=8, lw=0.8, color='k')
for (zc, a, lab) in ((0, a1, '1'), (d, a2, '2')):
    ax.add_patch(Circle((zc, 0), a, fc='#cfe0f0', ec='#0072B2', lw=0.9))
    ax.plot(zc, 0, 'k.', ms=3)
    ax.text(zc - 0.06, 0.07, rf'$O_{lab}$', ha='right')
    ax.text(zc + 0.45 * a, 0.42 * a, rf'$k_{lab}$', ha='center', color='#0072B2')
    ax.annotate('', xy=(zc + a * np.cos(np.radians(-35)), a * np.sin(np.radians(-35))), xytext=(zc, 0),
                arrowprops=dict(arrowstyle='-|>', mutation_scale=6, lw=0.6))
    ax.text(zc + 0.55 * a * np.cos(np.radians(-35)) + 0.02, 0.55 * a * np.sin(np.radians(-35)) + 0.05, rf'$a_{lab}$')
    # translation and rotation
    ax.add_patch(FancyArrowPatch((zc, a + 0.05), (zc, a + 0.45), **arrow))
    ax.text(zc + 0.07, a + 0.3, rf'$U_{lab}$')
    ax.add_patch(Arc((zc, 0), 0.5, 0.5, theta1=200, theta2=330, lw=0.7))
    ax.annotate('', xy=(zc + 0.25 * np.cos(np.radians(332)), 0.25 * np.sin(np.radians(332))),
                xytext=(zc + 0.25 * np.cos(np.radians(320)), 0.25 * np.sin(np.radians(320))),
                arrowprops=dict(arrowstyle='-|>', mutation_scale=5, lw=0.6))
    ax.text(zc - 0.12, -0.42, rf'$\Omega_{lab}$', fontsize=7, ha='right')
# axes
ax.add_patch(FancyArrowPatch((0, 0), (d + a2 + 0.6, 0), arrowstyle='-|>', mutation_scale=8, lw=0.6, color='0.3',
                             zorder=0))
ax.text(d + a2 + 0.62, -0.05, r'$z$', va='center')
ax.add_patch(FancyArrowPatch((-a1 - 0.45, -0.95), (-a1 - 0.45, -0.35), arrowstyle='-|>', mutation_scale=8, lw=0.6))
ax.text(-a1 - 0.38, -0.4, r'$x$')
ax.plot(-a1 - 0.45, -0.95, 'o', mfc='white', mec='k', ms=5); ax.plot(-a1 - 0.45, -0.95, 'k.', ms=1.5)
ax.text(-a1 - 0.37, -1.08, r'$y$')
# distance d
ax.annotate('', xy=(0, -a1 - 0.18), xytext=(d, -a1 - 0.18), arrowprops=dict(arrowstyle='<->', lw=0.6))
ax.text(d / 2, -a1 - 0.32, r'$d$', ha='center')
# temperature gradient
ax.add_patch(FancyArrowPatch((d + a2 + 0.45, 1.2), (d + a2 + 0.45, 0.45), **arrow))
ax.text(d + a2 + 0.52, 0.85, r'$\nabla T_\infty=-E_\infty\mathbf{e}_x$', fontsize=7)
ax.text(d / 2 + 0.1, 0.95, r'gas: $k,\ \mu,\ \rho,\ \ell$', fontsize=7, ha='center')
ax.set_xlim(-a1 - 0.6, d + a2 + 1.6); ax.set_ylim(-a1 - 0.45, 1.4)
ax.set_aspect('equal'); ax.axis('off')
fig.savefig('schematic.pdf', bbox_inches='tight', pad_inches=0.02)
