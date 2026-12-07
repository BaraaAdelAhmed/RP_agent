"""Three candidate schematics for Fig. 1 (geometry, regions, parameters, forcing only; no BCs or equations)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch, Arc, Polygon, Ellipse
from matplotlib.colors import LinearSegmentedColormap

plt.rcParams.update({"font.size": 9, "mathtext.fontset": "cm", "font.family": "serif"})
FLUID = "#eaf3fb"; DROP = "#f6c667"; DROPEDGE = "#b07a12"; POR = "#d9c9a8"; GRAIN = "#a88c5a"
INK = "#1b1b1b"; RED = "#c0392b"; BLUE = "#1f5fa8"; GREEN = "#2e7d32"
rng = np.random.default_rng(3)

def arrow(ax, p, q, color=INK, lw=1.2, ms=10, style="-|>", **kw):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, color=color, lw=lw, **kw))

def porous(ax, x0, x1, y0, y1, n=260, rmin=0.035, rmax=0.08):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=POR, ec="none", zorder=0))
    xs = rng.uniform(x0, x1, n); ys = rng.uniform(y0, y1 - 0.03, n); rs = rng.uniform(rmin, rmax, n)
    for x, y, r in zip(xs, ys, rs):
        if y + r < y1:
            ax.add_patch(Circle((x, y), r, fc=GRAIN, ec="none", alpha=0.75, zorder=1))
    ax.plot([x0, x1], [y1, y1], color=INK, lw=1.0, zorder=3)

def drop(ax, c, a, inner_swirl=True):
    ax.add_patch(Circle(c, a, fc=DROP, ec=DROPEDGE, lw=1.3, zorder=5))
    if inner_swirl:  # internal circulation hint (physical: the drop is fluid)
        for s in (0.55, 0.3):
            ax.add_patch(Arc(c, 2*a*s, 2*a*s*0.8, theta1=20, theta2=330, color=DROPEDGE, lw=0.7, ls=(0, (2, 2)), zorder=6))

# ---------------- Option A: classical side view ----------------
def option_a(fn):
    fig, ax = plt.subplots(figsize=(5.0, 3.6))
    ax.add_patch(Rectangle((-2.6, 0), 5.2, 3.2, fc=FLUID, ec="none", zorder=0))
    porous(ax, -2.6, 2.6, -1.25, 0)
    a = 0.8; c = (0.0, 1.55)
    drop(ax, c, a)
    # axes at the interface origin below the drop centre
    arrow(ax, (-2.3, 0), (-1.5, 0), lw=0.9); ax.text(-1.45, -0.03, "$x$", va="top")
    arrow(ax, (-2.3, 0), (-2.3, 0.8), lw=0.9); ax.text(-2.27, 0.82, "$z$", va="bottom")
    ax.text(-2.36, -0.04, "$O$", ha="right", va="top")
    # h and a
    ax.annotate("", xy=(-1.15, 0), xytext=(-1.15, c[1]), arrowprops=dict(arrowstyle="<->", lw=0.8, color=INK))
    ax.text(-1.27, c[1]/2, "$h$", va="center", ha="right")
    ax.plot([c[0], -1.2], [c[1], c[1]], color=INK, lw=0.5, ls=":")
    ax.plot([c[0], c[0] + a*np.cos(2.4)], [c[1], c[1] + a*np.sin(2.4)], color=INK, lw=0.8)
    ax.text(-0.38, 1.78, "$a$")
    ax.annotate("", xy=(0.0, 0.0), xytext=(0.0, c[1]-a), arrowprops=dict(arrowstyle="<->", lw=0.7, color=INK))
    ax.text(0.06, 0.37, r"$\varepsilon a$", fontsize=8)
    # force at angle theta below horizontal
    th = np.deg2rad(35); L = 1.35
    p0 = np.array(c); p1 = p0 + L*np.array([np.cos(th), -np.sin(th)])
    arrow(ax, p0 + 0.05*np.array([np.cos(th), -np.sin(th)]), p1 + np.array([0.9, -0.0]) * 0 + 0, color=RED, lw=1.8, ms=13)
    ax.text(*(p1 + [0.08, -0.12]), r"$\mathbf{F}$", color=RED, fontsize=10)
    ax.plot([c[0], c[0] + 1.6], [c[1], c[1]], color=RED, lw=0.5, ls="--")
    ax.add_patch(Arc(c, 1.5, 1.5, theta1=-35, theta2=0, color=RED, lw=0.8))
    ax.text(c[0] + 0.82, c[1] - 0.25, r"$\theta$", color=RED)
    # velocities and rotation
    arrow(ax, (c[0]-2.0, c[1]+1.15), (c[0]-1.3, c[1]+1.15), color=BLUE, lw=1.2); ax.text(c[0]-1.25, c[1]+1.15, "$U_x$", color=BLUE, va="center")
    arrow(ax, (c[0]-2.0, c[1]+1.15), (c[0]-2.0, c[1]+0.6), color=BLUE, lw=1.2); ax.text(c[0]-1.95, c[1]+0.55, "$U_z$", color=BLUE, va="top")
    ax.add_patch(Arc(c, 2*a+0.35, 2*a+0.35, theta1=60, theta2=125, color=GREEN, lw=1.2))
    arrow(ax, (c[0]+ (a+0.175)*np.cos(np.deg2rad(64)), c[1]+(a+0.175)*np.sin(np.deg2rad(64))), (c[0]+(a+0.175)*np.cos(np.deg2rad(55)), c[1]+(a+0.175)*np.sin(np.deg2rad(55))), color=GREEN, lw=1.2)
    ax.text(c[0]+0.15, c[1]+a+0.3, r"$\Omega_y$", color=GREEN)
    # region labels
    ax.text(1.55, 2.75, r"fluid: $\mu$", ha="left")
    ax.text(-0.33, 1.32, r"$\mu_i$", fontsize=9, color=DROPEDGE)
    ax.text(2.45, -0.62, r"porous: $K,\ \tilde\mu$", ha="right", bbox=dict(fc="white", ec="none", alpha=0.75, pad=1.5))
    ax.set_xlim(-2.6, 2.6); ax.set_ylim(-1.25, 3.2); ax.set_aspect("equal"); ax.axis("off")
    fig.savefig(fn + ".pdf", bbox_inches="tight"); fig.savefig(fn + ".png", dpi=220, bbox_inches="tight"); plt.close(fig)

# ---------------- Option B: perspective view with descent path ----------------
def option_b(fn):
    fig, ax = plt.subplots(figsize=(6.2, 3.7))
    # oblique (cabinet) projection: depth axis y drawn at 30 deg, scale 0.5
    k = 0.5*np.array([np.cos(np.deg2rad(30)), np.sin(np.deg2rad(30))])
    P = lambda x, y, z: np.array([x, z]) + y*k
    X0, X1, Y0, Y1, D = -3.0, 3.0, -1.4, 1.4, 0.9
    top = [P(X0, Y0, 0), P(X1, Y0, 0), P(X1, Y1, 0), P(X0, Y1, 0)]
    front = [P(X0, Y0, 0), P(X1, Y0, 0), P(X1, Y0, -D), P(X0, Y0, -D)]
    side = [P(X1, Y0, 0), P(X1, Y1, 0), P(X1, Y1, -D), P(X1, Y0, -D)]
    ax.add_patch(Polygon(top, fc="#e8dcc0", ec=INK, lw=0.9, zorder=1))
    ax.add_patch(Polygon(front, fc=POR, ec=INK, lw=0.9, zorder=1))
    ax.add_patch(Polygon(side, fc="#c7b48c", ec=INK, lw=0.9, zorder=1))
    for _ in range(140):  # grains on the front face
        x = rng.uniform(X0+0.05, X1-0.05); z = rng.uniform(-D+0.05, -0.06); r = rng.uniform(0.03, 0.07)
        ax.add_patch(Circle(P(x, Y0, z), r, fc=GRAIN, ec="none", alpha=0.8, zorder=2))
    for _ in range(170):  # grain texture on the top face
        x = rng.uniform(X0, X1); y = rng.uniform(Y0, Y1); r = rng.uniform(0.02, 0.05)
        q = P(x, y, 0); ax.add_patch(Ellipse(q, 2*r, 1.0*r, fc=GRAIN, ec="none", alpha=0.45, zorder=2))
    # descent path (illustrative curve; not a computed result)
    s = np.linspace(0, 1, 200)
    xs = -2.2 + 3.8*s; zs = 2.6*(1-s)**1.6 + 0.75
    pts = np.array([P(x, 0, z) for x, z in zip(xs, zs)])
    ax.plot(pts[:, 0], pts[:, 1], color=BLUE, lw=1.1, ls=(0, (4, 2)), zorder=3)
    for f in (0.15, 0.45):  # ghost positions
        i = int(f*199); ax.add_patch(Circle(pts[i], 0.42, fc=DROP, ec=DROPEDGE, lw=0.6, alpha=0.35, zorder=3))
    c = pts[-1] + [0, 0.0]; a = 0.5
    shadow = P(xs[-1], 0, 0); ax.add_patch(Ellipse(shadow, 1.0, 0.25, fc="k", alpha=0.18, zorder=2))
    ax.add_patch(Circle(c, a, fc=DROP, ec=DROPEDGE, lw=1.2, zorder=6))
    ax.add_patch(Circle(c + [-0.17, 0.17], 0.13, fc="white", alpha=0.55, ec="none", zorder=7))
    th = np.deg2rad(40); F = 1.1*np.array([np.cos(th), -np.sin(th)])
    arrow(ax, c, c + F, color=RED, lw=1.8, ms=13, zorder=8); ax.text(*(c + F + [0.05, -0.05]), r"$\mathbf{F}$", color=RED, fontsize=10, zorder=8)
    ax.plot([c[0], c[0]+1.25], [c[1], c[1]], color=RED, lw=0.5, ls="--", zorder=8)
    ax.add_patch(Arc(c, 1.3, 1.3, theta1=-40, theta2=0, color=RED, lw=0.8, zorder=8)); ax.text(c[0]+0.7, c[1]-0.3, r"$\theta$", color=RED, zorder=8)
    hx = c[0]-0.85; ax.plot([hx, c[0]], [c[1], c[1]], lw=0.5, ls=":", color=INK, zorder=8)
    ax.annotate("", xy=(hx, shadow[1]), xytext=(hx, c[1]), arrowprops=dict(arrowstyle="<->", lw=0.8), zorder=8)
    ax.text(hx-0.08, (c[1]+shadow[1])/2, "$h$", ha="right", va="center", zorder=8)
    ax.text(c[0]-0.52, c[1]+0.5, "$2a$", fontsize=8)
    o = P(X0+0.3, Y1-0.2, 0); arrow(ax, o, o+[0.7, 0], lw=0.8); arrow(ax, o, o+[0, 0.7], lw=0.8); arrow(ax, o, o+0.9*k, lw=0.8)
    ax.text(*(o+[0.72, -0.05]), "$x$", va="top"); ax.text(*(o+[0.03, 0.72]), "$z$"); ax.text(*(o+0.95*k), "$y$")
    ax.text(2.2, 3.1, r"fluid: $\mu$"); ax.text(*P(X0+0.25, Y0, -0.5), r"porous layer: $K,\ \tilde\mu$", bbox=dict(fc="white", ec="none", alpha=0.75, pad=1.2), zorder=9)
    ax.text(*(c + [0.35, 0.45]), r"drop: $\mu_i$", color=DROPEDGE)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-3.2, 3.9); ax.set_ylim(-1.1, 3.6)
    fig.savefig(fn + ".pdf", bbox_inches="tight"); fig.savefig(fn + ".png", dpi=220, bbox_inches="tight"); plt.close(fig)

# ---------------- Option C: two panels: (a) geometry close-up, (b) the oblique descent ----------------
def option_c(fn):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 3.0), gridspec_kw=dict(width_ratios=[1, 1.35]))
    # (a) close-up
    ax = ax1
    ax.add_patch(Rectangle((-1.8, 0), 3.6, 2.7, fc=FLUID, ec="none", zorder=0)); porous(ax, -1.8, 1.8, -0.9, 0, n=150)
    a = 0.75; c = (0, 1.25); drop(ax, c, a)
    ax.annotate("", xy=(1.0, 0), xytext=(1.0, c[1]), arrowprops=dict(arrowstyle="<->", lw=0.8)); ax.text(1.06, 0.62, "$h$")
    ax.plot([0, 1.05], [c[1], c[1]], lw=0.5, ls=":", color=INK)
    ax.plot([0, -a*np.cos(0.6)], [c[1], c[1]+a*np.sin(0.6)], lw=0.8, color=INK); ax.text(-0.42, 1.43, "$a$")
    arrow(ax, (-1.6, 0), (-1.0, 0), lw=0.8); arrow(ax, (-1.6, 0), (-1.6, 0.6), lw=0.8)
    ax.text(-0.98, -0.02, "$x$", va="top"); ax.text(-1.57, 0.62, "$z$", va="bottom")
    ax.add_patch(Arc(c, 2*a+0.3, 2*a+0.3, theta1=65, theta2=120, color=GREEN, lw=1.1))
    arrow(ax, (c[0]+(a+0.15)*np.cos(np.deg2rad(70)), c[1]+(a+0.15)*np.sin(np.deg2rad(70))), (c[0]+(a+0.15)*np.cos(np.deg2rad(60)), c[1]+(a+0.15)*np.sin(np.deg2rad(60))), color=GREEN)
    ax.text(0.12, c[1]+a+0.22, r"$\Omega_y$", color=GREEN)
    arrow(ax, c, (c[0]+0.6, c[1]), color=BLUE, zorder=9); ax.text(c[0]+0.45, c[1]+0.07, "$U_x$", color=BLUE, zorder=9)
    arrow(ax, c, (c[0], c[1]-0.55), color=BLUE, zorder=9); ax.text(c[0]+0.05, c[1]-0.5, "$U_z$", color=BLUE, va="top", zorder=9)
    ax.text(-1.7, 2.4, r"$\mu$"); ax.text(-0.45, 1.0, r"$\mu_i$", color=DROPEDGE)
    ax.text(0.55, -0.5, r"$K,\ \tilde\mu$", bbox=dict(fc="white", ec="none", alpha=0.75, pad=1.2))
    ax.text(-1.8, 2.75, "(a)", fontsize=9)
    ax.set_xlim(-1.8, 1.8); ax.set_ylim(-0.9, 2.85); ax.set_aspect("equal"); ax.axis("off")
    # (b) descent: drop at three positions along an illustrative path, force arrow at theta, approach angle phi
    ax = ax2
    ax.add_patch(Rectangle((-0.3, 0), 6.0, 3.2, fc=FLUID, ec="none", zorder=0)); porous(ax, -0.3, 5.7, -0.7, 0, n=200, rmin=0.03, rmax=0.06)
    s = np.linspace(0, 1, 200); xs = 0.4 + 4.1*s; zs = 0.32 + 2.4*(1 - s)**1.5
    ax.plot(xs, zs, color=BLUE, lw=1.0, ls=(0, (4, 2)))
    for f, al in ((0.0, 0.35), (0.45, 0.6), (1.0, 1.0)):
        i = int(f*199); ax.add_patch(Circle((xs[i], zs[i]), 0.3, fc=DROP, ec=DROPEDGE, lw=0.8, alpha=al, zorder=4))
    c = np.array([xs[0], zs[0]]); th = np.deg2rad(35)
    arrow(ax, c, c + 1.0*np.array([np.cos(th), -np.sin(th)]), color=RED, lw=1.6, ms=12, zorder=6)
    ax.plot([c[0], c[0]+1.1], [c[1], c[1]], color=RED, lw=0.5, ls="--"); ax.add_patch(Arc(c, 1.2, 1.2, theta1=-35, theta2=0, color=RED, lw=0.8))
    ax.text(c[0]+0.62, c[1]-0.3, r"$\theta$", color=RED); ax.text(c[0]+0.85, c[1]-0.75, r"$\mathbf{F}$", color=RED, fontsize=10)
    i = 175; tv = np.array([xs[i+5]-xs[i-5], zs[i+5]-zs[i-5]]); tv /= np.linalg.norm(tv); p = np.array([xs[i], zs[i]])
    ax.plot([p[0], p[0]+1.0], [p[1], p[1]], color=INK, lw=0.6, ls="--", zorder=5)
    ax.plot([p[0], p[0]+1.0*tv[0]], [p[1], p[1]+1.0*tv[1]], color=INK, lw=0.6, zorder=5)
    phi = np.degrees(np.arctan2(-tv[1], tv[0]))
    ax.add_patch(Arc(p, 1.6, 1.6, theta1=-phi, theta2=0, color=INK, lw=0.8, zorder=5))
    ax.text(p[0]+0.85, p[1]-0.05, r"$\varphi$", va="top")
    ax.annotate("", xy=(5.25, 0), xytext=(5.25, zs[0]), arrowprops=dict(arrowstyle="<->", lw=0.7)); ax.text(5.32, 1.4, "$h(t)$")
    ax.text(-0.25, 2.95, "(b)", fontsize=9)
    ax.set_xlim(-0.3, 5.7); ax.set_ylim(-0.7, 3.2); ax.set_aspect("equal"); ax.axis("off")
    fig.tight_layout(w_pad=0.6)
    fig.savefig(fn + ".pdf", bbox_inches="tight"); fig.savefig(fn + ".png", dpi=220, bbox_inches="tight"); plt.close(fig)

option_a("option_A_side_view"); option_b("option_B_perspective"); option_c("option_C_two_panel")
print("done")
