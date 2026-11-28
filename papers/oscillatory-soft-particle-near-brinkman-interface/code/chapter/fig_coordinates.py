"""Coordinate systems of the chapter: Cartesian (x, z) with origin O on the layer surface below the particle,
spherical (r, theta) centred at the particle centre x0 = h e_z with polar axis along e, and unit vectors e_r, e_theta
at a surface point, illustrating e = cos(theta) e_r - sin(theta) e_theta. Geometry drawn to scale for eps = 1."""
import numpy as np
from matplotlib.patches import Circle, Rectangle, Arc, FancyArrowPatch
from common import plt, OUT, OI

b, h = 1.0, 2.0                      # radius and centre height (eps = 1)
th = np.deg2rad(50)                  # polar angle of the sample point P
fig, ax = plt.subplots(figsize=(3.8, 3.4))
ax.add_patch(Rectangle((-2.6, -1.0), 5.2, 1.0, facecolor='#E8D9BF', edgecolor='none'))
ax.plot([-2.6, 2.6], [0, 0], 'k', lw=0.8)
ax.add_patch(Circle((0, h), b, facecolor='#BFDDF2', edgecolor=OI[1], lw=0.9))

def arrow(p, q, c='k', lw=1.0, ms=8):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=ms, color=c, lw=lw, shrinkA=0, shrinkB=0))

# Cartesian axes at O
arrow((0, 0), (1.9, 0)); ax.text(1.95, -0.02, '$x$', va='center')
arrow((0, 0), (0, 3.55)); ax.text(0.06, 3.55, '$z$', va='center')
ax.plot(0, 0, 'ko', ms=2.5); ax.text(-0.17, -0.2, '$O$')
ax.text(-2.5, -0.55, 'porous layer, $z<0$', fontsize=7.5)
ax.text(-2.5, 0.12, '$z=0$', fontsize=7.5)
# Fourier mode along the interface
xs = np.linspace(-2.5, -0.6, 200)
ax.plot(xs, -0.25 + 0.07*np.cos(2*np.pi*xs/0.6), color=OI[3], lw=0.9)
ax.text(-1.95, -0.85, r'$e^{i\boldsymbol{k}\cdot\boldsymbol{x}_\parallel}$', color=OI[3], fontsize=8)
# centre, height and gap
ax.plot(0, h, 'ko', ms=2.5); ax.text(-0.42, h - 0.03, r'$\boldsymbol{x}_0$', va='center')
ax.annotate('', xy=(-1.55, h), xytext=(-1.55, 0), arrowprops=dict(arrowstyle='<->', lw=0.7))
ax.plot([-1.65, -0.05], [h, h], 'k:', lw=0.6)
ax.text(-1.5, 1.0, '$h$', va='center')
ax.annotate('', xy=(1.25, h - b), xytext=(1.25, 0), arrowprops=dict(arrowstyle='<->', lw=0.7))
ax.plot([0.0, 1.35], [h - b, h - b], 'k:', lw=0.6)
ax.text(1.32, 0.5, r'$\varepsilon b$', va='center')
# polar axis e (= e_z for normal motion) and radius to P
arrow((0, h), (0, h + 1.35), c=OI[2], lw=1.1)
ax.text(0.07, h + 1.33, r'$\boldsymbol{e}$', color=OI[2], va='center')
P = np.array([b*np.sin(th), h + b*np.cos(th)])
ax.plot([0, P[0]], [h, P[1]], 'k', lw=0.7); ax.text(0.28, h + 0.5, '$r$', fontsize=8)
ax.add_patch(Arc((0, h), 0.7, 0.7, theta1=90 - np.rad2deg(th), theta2=90, lw=0.7))
ax.text(0.1, h + 0.42, r'$\theta$', fontsize=8)
ax.plot(*P, 'ko', ms=2.5)
er = np.array([np.sin(th), np.cos(th)]); et = np.array([np.cos(th), -np.sin(th)])
L = 0.6
arrow(P, P + L*er, c=OI[1], lw=1.1); ax.text(*(P + L*er + [0.04, 0.03]), r'$\boldsymbol{e}_r$', color=OI[1])
arrow(P, P + L*et, c=OI[1], lw=1.1); ax.text(*(P + L*et + [0.05, -0.05]), r'$\boldsymbol{e}_\theta$', color=OI[1], va='top')
ax.text(-2.5, 3.3, r'$\boldsymbol{e}=\cos\theta\,\boldsymbol{e}_r-\sin\theta\,\boldsymbol{e}_\theta$', fontsize=8)
ax.set_xlim(-2.6, 2.6); ax.set_ylim(-1.0, 3.75); ax.set_aspect('equal'); ax.axis('off')
fig.savefig(OUT / 'fig_coordinates.pdf'); fig.savefig(OUT / 'fig_coordinates.png', dpi=200)
