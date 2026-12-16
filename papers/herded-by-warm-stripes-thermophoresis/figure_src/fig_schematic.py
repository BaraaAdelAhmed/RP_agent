"""Figure 1: schematic of the sphere above the heater array (oblique cut-away view; symbols only)."""
from common import *
from matplotlib.patches import Polygon, Circle, FancyArrowPatch
from matplotlib.colors import to_rgb

C_OB, S_OB = 0.42, 0.30                   # oblique projection of the depth axis y


def P(x, y, z):
    return x + C_OB * y, z + S_OB * y


LAM = 4.0                                 # heater period in drawing units
k = 2 * np.pi / LAM
X0, X1, D, TH = -LAM, 1.5 * LAM, 3.2, 0.7
HOT, COLD = np.array(to_rgb("#D55E00")), np.array(to_rgb("#9aa3ad"))
plt.rcParams["hatch.color"] = "0.72"; plt.rcParams["hatch.linewidth"] = 0.35
fig, ax = plt.subplots(figsize=(FULL, 3.0))
ax.set_aspect("equal"); ax.axis("off")

# top face of the wall, painted by the wall temperature T_w = T0 + A sin(kx)
xs = np.linspace(X0, X1, 241)
for xa, xb in zip(xs[:-1], xs[1:]):
    s = 0.5 * (1 + np.sin(k * 0.5 * (xa + xb)))
    col = COLD + (HOT - COLD) * s
    col = 0.55 * col + 0.45                 # pale tint
    ax.add_patch(Polygon([P(xa, 0, 0), P(xb, 0, 0), P(xb, D, 0), P(xa, D, 0)], closed=True, fc=col, ec=col,
                         lw=0.3, zorder=1))
# front and side faces of the substrate, hatched
ax.add_patch(Polygon([P(X0, 0, 0), P(X1, 0, 0), P(X1, 0, -TH), P(X0, 0, -TH)], closed=True, fc="0.93",
                     ec="0.25", lw=1.1, hatch="///", zorder=2))
ax.add_patch(Polygon([P(X1, 0, 0), P(X1, D, 0), P(X1, D, -TH), P(X1, 0, -TH)], closed=True, fc="0.82",
                     ec="0.25", lw=1.1, hatch="///", zorder=2))
ax.plot(*zip(P(X0, 0, 0), P(X0, D, 0), P(X1, D, 0)), color="0.25", lw=1.1, zorder=3)

# wall temperature profile on the front edge
xt = np.linspace(X0, X1, 400)
Aplt = 0.32
ax.plot(*P(xt, 0, -TH / 2 + Aplt * np.sin(k * xt) * 0.75), color="#D55E00", lw=0.9, zorder=4)
xA = LAM / 4
ax.annotate("", xy=P(xA, 0, -TH / 2 + 0.75 * Aplt), xytext=P(xA, 0, -TH / 2), zorder=5,
            arrowprops=dict(arrowstyle="<->", lw=0.6, color="k", shrinkA=0, shrinkB=0))
ax.text(*P(xA + 0.1, 0, -TH / 2 + 0.03), r"$A$", fontsize=9, zorder=5,
        bbox=dict(fc="0.93", ec="none", pad=0.5))
ax.text(*P(X0, 0, -TH - 0.32), r"$T_w=T_0+A\sin kx$", fontsize=8.5, zorder=5)

# creep cells in the mid plane y = D/2 (faint streamlines psi = z exp(-kz) cos kx)
yc = D / 2
xg = np.linspace(X0, X1, 300); zg = np.linspace(0.01, 2.6, 200)
XX, ZZ = np.meshgrid(xg, zg)
PSI = ZZ * np.exp(-k * ZZ) * np.cos(k * XX)
PX, PZ = P(XX, yc, ZZ)
pm = np.exp(-1) / k
ax.contour(PX, PZ, PSI, levels=pm * np.array([-0.9, -0.6, 0.6, 0.9]), colors="#0072B2",
           linewidths=0.5, linestyles="solid", alpha=0.55, zorder=4)
# direction marks on the cells: along the wall the creep runs from cold to hot (u_w ~ cos kx)
for xm in (0.0, LAM / 2, LAM):
    sgn = np.cos(k * xm)
    ax.annotate("", xy=P(xm + 0.25 * sgn, yc, 0.12), xytext=P(xm - 0.25 * sgn, yc, 0.12), zorder=5,
                arrowprops=dict(arrowstyle="-|>", lw=0.7, color="#0072B2", mutation_scale=7))

# the sphere, shaded (heavy outline, light from the upper left), with a soft shadow on the wall
xs_, hs, a = 0.0, 0.95, 0.36
cx, cz = P(xs_, yc, hs)
sx, sz = P(xs_ + 0.25, yc, 0)
ax.add_patch(matplotlib.patches.Ellipse((sx, sz), 2.0 * a, 0.45 * a, fc="0.3", alpha=0.18, lw=0, zorder=5))
for i, r in enumerate(np.linspace(a, 0.05 * a, 18)):
    g = 0.55 + 0.42 * (i / 17) ** 0.8
    off = (a - r) * 0.45
    ax.add_patch(Circle((cx - off, cz + off), r, fc=(g, g, g), ec="none", zorder=6))
ax.add_patch(Circle((cx, cz), a, fc="none", ec="0.1", lw=1.3, zorder=7))
# radius and height
ax.plot([cx, cx + a * 0.707], [cz, cz - a * 0.707], color="k", lw=0.6, zorder=8)
ax.text(cx + 0.8 * a, cz - 1.05 * a, r"$a$", fontsize=9, zorder=8)
bx, bz = P(xs_ - 0.85, yc, 0)
tx, tz = P(xs_ - 0.85, yc, hs)
ax.annotate("", xy=(tx, tz), xytext=(bx, bz), arrowprops=dict(arrowstyle="<->", lw=0.6, shrinkA=0, shrinkB=0),
            zorder=8)
ax.plot([tx, cx], [tz, cz], color="k", lw=0.4, ls=(0, (2, 2)), zorder=8)
ax.text(tx - 0.3, 0.5 * (bz + tz), r"$h$", fontsize=9, zorder=8)
# gravity and drift
ax.annotate("", xy=(cx + 1.2, cz - 0.75), xytext=(cx + 1.2, cz + 0.05),
            arrowprops=dict(arrowstyle="-|>", lw=0.8, color="k", mutation_scale=8), zorder=8)
ax.text(cx + 1.3, cz - 0.4, r"$\boldsymbol{g}$", fontsize=9)
ax.annotate("", xy=(cx + 0.65, cz + 0.55), xytext=(cx + 0.15, cz + 0.2),
            arrowprops=dict(arrowstyle="-|>", lw=1.0, color="#D55E00", mutation_scale=8), zorder=8)
ax.text(cx + 0.7, cz + 0.55, r"$\boldsymbol{U}$", fontsize=9, color="#D55E00")
ax.annotate("", xy=(cx + 0.1, cz + 0.6), xytext=(cx - 0.4, cz + 0.5), zorder=8,
            arrowprops=dict(arrowstyle="-|>", lw=0.8, color="0.2", connectionstyle="arc3,rad=-0.5",
                            mutation_scale=7))
ax.text(cx - 0.68, cz + 0.55, r"$\Omega$", fontsize=9)

# period of the array on the back edge
pb0, pb1 = P(LAM / 4, D, 0.0), P(LAM / 4 + LAM, D, 0.0)
ax.annotate("", xy=(pb1[0], pb1[1] + 0.25), xytext=(pb0[0], pb0[1] + 0.25),
            arrowprops=dict(arrowstyle="<->", lw=0.6, shrinkA=0, shrinkB=0))
ax.text(0.5 * (pb0[0] + pb1[0]) - 0.5, pb0[1] + 0.35, r"$2\pi/k$", fontsize=9)

# coordinate triad
o = P(X1 + 1.0, 0.0, 1.3)
for (dx, dy, dz), lab in (((0.7, 0, 0), "$x$"), ((0, 0, 0.7), "$z$"), ((0, 1.0, 0), "$y$")):
    e = P(X1 + 1.0 + dx, dy * 0.8, 1.3 + dz)
    ax.annotate("", xy=e, xytext=o, arrowprops=dict(arrowstyle="-|>", lw=0.7, mutation_scale=7))
    ax.text(e[0] + 0.05, e[1] + 0.02, lab, fontsize=9)
ax.text(*P(X1 - 0.9, D, 1.6), r"$T_0,\ \mu,\ \ell$", fontsize=9)

xmin, _ = P(X0, 0, 0); xmax, _ = P(X1 + 2.0, D, 0)
ax.set_xlim(xmin - 0.2, xmax); ax.set_ylim(-TH - 0.42, P(0, D, 2.2)[1])
savefig(fig, "fig1_schematic")
