"""Schematic of the configuration: geometry, regions, parameters and motion only (no boundary conditions)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size": 9, "mathtext.fontset": "cm", "font.family": "serif"})

fig, ax = plt.subplots(figsize=(7.0, 3.1))
ax.set_xlim(-2.6, 9.4); ax.set_ylim(-2.6, 2.8); ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(plt.Rectangle((-2.6, -2.6), 12.0, 5.3, color="#EEF3F8", zorder=0))
ax.text(-2.45, 2.65, "Region 3: exterior Brinkman medium\n" + r"$K_3,\ \phi_3,\ \mu_3=\mu_f/\phi_3$, at rest far away",
        va="top", fontsize=8.5)

O1, O2 = np.array([0.0, 0.0]), np.array([6.0, 0.0])
a1, b1, a2, b2 = 0.75, 1.5, 1.0, 2.0
for O, a, b, k in [(O1, a1, b1, 1), (O2, a2, b2, 2)]:
    ax.add_patch(Circle(O, b, facecolor="#F6D9A8", edgecolor="#9C6B1E", lw=0.9, hatch="....", zorder=1))
    ax.add_patch(Circle(O, a, facecolor="#9AA3AD", edgecolor="#3C4650", lw=0.9, zorder=2))
    ax.plot(*O, "k.", ms=3, zorder=3)
    ax.text(O[0]-0.12, O[1]-0.3, f"$O_{k}$", ha="right", fontsize=8.5, zorder=3)
    # radii
    t = np.deg2rad(125)
    ax.annotate("", xy=O + a*np.array([np.cos(t), np.sin(t)]), xytext=O, arrowprops=dict(arrowstyle="->", lw=0.7), zorder=3)
    ax.text(*(O + 0.55*a*np.array([np.cos(t), np.sin(t)]) + np.array([-0.28, 0.0])), f"$a_{k}$", fontsize=8.5, zorder=3)
    t = np.deg2rad(-40)
    ax.annotate("", xy=O + b*np.array([np.cos(t), np.sin(t)]), xytext=O, arrowprops=dict(arrowstyle="->", lw=0.7), zorder=3)
    ax.text(*(O + 0.78*b*np.array([np.cos(t), np.sin(t)]) + np.array([0.1, -0.05])), f"$b_{k}$", fontsize=8.5, zorder=3)
    # velocity
    ax.add_patch(FancyArrowPatch(O + np.array([-0.45, b + 0.35]), O + np.array([0.75, b + 0.35]),
                                 arrowstyle="-|>", mutation_scale=10, lw=1.4, color="#B2182B"))
    ax.text(O[0] + 0.85, O[1] + b + 0.35, f"$U_{k}$", va="center", color="#B2182B")

# shell labels
# region labels with leader lines pointing into the shells
ax.annotate(r"Region 1 (shell): $K_1,\ \phi_1,\ \mu_1$", xy=(-1.05, -0.75), xytext=(-2.45, -2.3), fontsize=8.5,
            ha="left", va="center", arrowprops=dict(arrowstyle="-", lw=0.6, color="0.2", shrinkA=0, shrinkB=0), zorder=5)
ax.annotate(r"Region 2 (shell): $K_2,\ \phi_2,\ \mu_2$", xy=(4.75, -1.15), xytext=(2.6, -2.3), fontsize=8.5,
            ha="left", va="center", arrowprops=dict(arrowstyle="-", lw=0.6, color="0.2", shrinkA=0, shrinkB=0), zorder=5)
ax.plot([-1.05, 4.75], [-0.75, -1.15], "o", ms=2.0, color="0.2", zorder=5)
# axis (z along line of centres)
ax.add_patch(FancyArrowPatch((-2.4, 0), (9.2, 0), arrowstyle="-|>", mutation_scale=10, lw=0.7, color="k", zorder=4))
ax.text(9.15, 0.12, "$z$", fontsize=9)
# separation h
ax.annotate("", xy=(O2[0], -1.55), xytext=(O1[0], -1.55), arrowprops=dict(arrowstyle="<->", lw=0.7))
ax.text(3.0, -1.5, "$h$", ha="center", va="bottom")
# field point and local coordinates
Pp = np.array([3.0, 2.2])
ax.plot(*Pp, "ko", ms=2.5)
ax.text(Pp[0], Pp[1] + 0.15, r"$P\,(r_k,\theta_k,\varphi)$", fontsize=8.5, ha="center")
for O, k in [(O1, 1), (O2, 2)]:
    ax.plot([O[0], Pp[0]], [O[1], Pp[1]], color="0.35", lw=0.6, ls="--")
    mid = (O + Pp)/2
    ax.text(mid[0] + (-0.3 if k == 1 else 0.2), mid[1] + 0.2, f"$r_{k}$", fontsize=8.5, color="0.2")
for O, k, sgn in [(O1, 1, 1), (O2, 2, -1)]:
    ang = np.degrees(np.arctan2(Pp[1]-O[1], Pp[0]-O[0]))
    th = np.linspace(0, np.deg2rad(ang), 30)
    rr = 0.55 if k == 1 else 0.6
    ax.plot(O[0] + rr*np.cos(th), O[1] + rr*np.sin(th), color="0.35", lw=0.6)
    ax.text(O[0] + 0.62*np.cos(np.deg2rad(ang/2)) + (0.05 if k == 1 else 0.0), O[1] + 0.62*np.sin(np.deg2rad(ang/2)),
            rf"$\theta_{k}$", fontsize=8, color="0.2")
fig.tight_layout(pad=0.1)
fig.savefig(os.path.join(HERE, "Schematic_new.pdf"))
fig.savefig(os.path.join(HERE, "Schematic_new.png"), dpi=150)
