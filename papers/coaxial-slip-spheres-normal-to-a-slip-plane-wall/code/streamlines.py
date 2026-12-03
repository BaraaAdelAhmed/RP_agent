"""Streamlines (laboratory frame) for four configurations, computed from the collocation solution.

(a) identical no-slip spheres, no-slip wall; (b) same, free surface; (c) a2/a1 = 0.5 and (d) a2/a1 = 2, no-slip wall.
a1/z0 = 0.5, (a1+a2)/d12 = 0.8, U1 = U2.  Writes figures/data/stream_<case>.npz and figures/streamlines.pdf.
"""
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from solver import solve, stream_function, INF  # noqa: E402

FIG = os.path.join(HERE, "..", "figures")
DATA = os.path.join(FIG, "data")
os.makedirs(DATA, exist_ok=True)
M = 40
Z0 = 2.0
CASES = {"a": (1.0, 0.0), "b": (1.0, INF), "c": (0.5, 0.0), "d": (2.0, 0.0)}   # a2/a1, wall slip length


def field(key):
    out = os.path.join(DATA, f"stream_{key}.npz")
    if os.path.exists(out):
        return dict(np.load(out))
    a2, lw = CASES[key]
    a = [1.0, a2]
    c = [0.0, (1.0 + a2) / 0.8]
    F, x = solve(a, c, [1.0, 1.0], [0.0, 0.0], Z0, lw, M)
    rho = np.linspace(0.0, 5.0, 101)
    z = np.linspace(-Z0, 6.5, 171)
    R, Zg = np.meshgrid(rho, z)
    psi = stream_function(a, c, x, Z0, lw, M, R, Zg).reshape(R.shape)
    for aj, cj in zip(a, c):
        psi[np.hypot(R, Zg - cj) < aj] = np.nan
    np.savez(out, rho=rho, z=z, psi=psi, a=np.array(a), c=np.array(c))
    return dict(np.load(out))


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Rectangle
    plt.rcParams.update({"font.size": 10, "xtick.direction": "in", "ytick.direction": "in"})
    fig, axs = plt.subplots(2, 2, figsize=(6.4, 6.2), sharex=True, sharey=True)
    lev = -np.concatenate([np.linspace(4.8, 0.3, 16), [0.18, 0.1, 0.04]])
    for ax, key in zip(axs.ravel(), "abcd"):
        d = field(key)
        R = np.concatenate([-d["rho"][:0:-1], d["rho"]])
        P = np.concatenate([d["psi"][:, :0:-1], d["psi"]], axis=1)
        ax.contour(R, d["z"], P, levels=lev, colors="#1f3b73", linewidths=0.8, linestyles="solid")
        for aj, cj in zip(d["a"], d["c"]):
            ax.add_patch(Circle((0, cj), aj, fc="0.8", ec="k", lw=1.0, zorder=3))
        wall_col = "0.45" if key != "b" else "#9ecae1"
        ax.add_patch(Rectangle((-5, -Z0 - 0.3), 10, 0.3, fc=wall_col, ec="none", zorder=3))
        ax.set_xlim(-5, 5)
        ax.set_ylim(-Z0 - 0.3, 6.5)
        ax.set_aspect("equal")
        ax.text(0.04, 0.96, f"({key})", transform=ax.transAxes, fontweight="bold", va="top",
                bbox=dict(fc="w", ec="none", pad=1))
    for ax in axs[1]:
        ax.set_xlabel(r"$\rho/a_1$")
    for ax in axs[:, 0]:
        ax.set_ylabel(r"$z/a_1$")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "streamlines.pdf"))


if __name__ == "__main__":
    for k in "abcd":
        field(k)
        print("field", k, flush=True)
    plot()
