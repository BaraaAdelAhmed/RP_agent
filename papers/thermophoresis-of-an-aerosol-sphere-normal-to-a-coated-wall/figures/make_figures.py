"""Figs. 2-20 from figures/data (written by code/curves.py and code/fields.py)."""
import os, sys
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "code"))
from common import read_csv  # noqa: E402

DATA = os.path.join(HERE, "data")
plt.rcParams.update({"font.family": "DejaVu Serif", "mathtext.fontset": "cm", "font.size": 9, "axes.linewidth": 0.6,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 1.4,
                     "legend.frameon": False, "savefig.bbox": "tight", "savefig.pad_inches": 0.02})
ORANGE, GREY, COAT, SUB = "#d95f02", "#8c8c8c", "#e8b56f", "#9aa3ad"
STYLES = ["-", "--", "-.", ":", (0, (5, 1, 1, 1, 1, 1)), (0, (1, 1))]


def ordered(n):
    """Ordered series: one perceptual colormap (viridis, dark to light, CVD-safe), stopping before the pale yellow."""
    return [plt.cm.viridis(x) for x in np.linspace(0.0, 0.82, n)]


TEX = {"k*": r"$k^*$", "Ct*": r"$C_t^*$", "Cmw*": r"$C_{mw}^*$", "Ctw*": r"$C_{tw}^*$", "kc*": r"$k_c^*$",
       "sigma": r"$\sigma$", "d/a": r"$d/a$", "a/b": r"$a/b$"}


def label(s):
    if s == "uncoated":
        return "uncoated"
    if " " in s:   # e.g. "coated sigma=1"
        a, b = s.split(" ", 1)
        return f"{a}, {label(b)}"
    k, v = s.split("=")
    return f"{TEX.get(k, k)} = {v}"


def xlabel(name):
    return {"a/b": r"$a/b$", "k*": r"$k^*$", "Ct*": r"$C_t^*=2C_m^*$", "Cmw*": r"$C_{mw}^*$", "Ctw*": r"$C_{tw}^*$",
            "kc*": r"$k_c^*$", "sigma": r"$\sigma$", "d/a": r"$d/a$"}[name]


def two_panel(stem, unity=None, colors=None, styles=None):
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.75), gridspec_kw={"wspace": 0.25})
    for ax, pan in zip(axes, "ab"):
        cols, arr, head = read_csv(stem, pan)
        x = arr[:, 0]
        n = len(cols) - 1
        cc = colors or ordered(n)
        for i in range(n):
            ax.plot(x, arr[:, i + 1], color=cc[i], ls=(styles or STYLES)[i % 6], label=label(cols[i + 1]))
        if "xscale=log" in head:
            ax.set_xscale("log")
        ax.set_xlim(x.min(), x.max())
        if unity is None and cols[0] == "a/b":
            ax.axhline(1, color=GREY, lw=0.6, ls=":")
        ax.axhline(0, color=GREY, lw=0.4)
        ax.set_xlabel(xlabel(cols[0])); ax.set_ylabel(r"$U/U_0$")
        ax.text(0.0, 1.03, f"({pan})", transform=ax.transAxes, ha="left", va="bottom")
        ax.tick_params(direction="in", top=True, right=True)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", bbox_to_anchor=(0.5, 0.98), ncol=len(l), handlelength=2.4, columnspacing=1.2)
    fig.savefig(os.path.join(HERE, f"{stem}.pdf")); plt.close(fig)


for stem in ("fig02", "fig03", "fig04", "fig05", "fig06", "fig07", "fig09", "fig11", "fig12", "fig13", "fig14",
             "fig15", "fig16"):
    two_panel(stem)
# Fig. 8: isothermal wall in black, then coatings ordered by conductivity
two_panel("fig08", colors=["k"] + ordered(4), styles=[":", "-", "--", "-.", (0, (5, 1, 1, 1, 1, 1))])
# Fig. 17: colour = wall (uncoated grey, coated orange); line style = creep off/on
two_panel("fig17", colors=[GREY, GREY, ORANGE, ORANGE], styles=["--", "-", "--", "-"])

# Fig. 10: velocity change map, diverging about zero
fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.9), gridspec_kw={"wspace": 0.35})
for ax, pan in zip(axes, "ab"):
    z = np.load(os.path.join(DATA, f"fig10_{pan}.npz"))
    dU = z["dU"]; lim = np.abs(dU).max()
    norm = TwoSlopeNorm(0, vmin=min(dU.min(), -1e-3), vmax=max(dU.max(), 1e-3))
    cf = ax.contourf(z["kc"], z["d"], dU, levels=21, cmap="RdBu_r", norm=norm)
    cs = ax.contour(z["kc"], z["d"], dU, levels=cf.levels[::4], colors="k", linewidths=0.4, linestyles="solid")
    ax.clabel(cs, fmt="%.0f", fontsize=7)
    ax.contour(z["kc"], z["d"], dU, levels=[0], colors="k", linewidths=1.0)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"$k_c^*$"); ax.set_ylabel(r"$d/a$")
    ax.text(0.0, 1.03, f"({pan})", transform=ax.transAxes)
    fig.colorbar(cf, ax=ax, label=r"$\Delta U$ (%)", format="%.0f")
fig.savefig(os.path.join(HERE, "fig10.pdf")); plt.close(fig)


# ---- fields ----
def load(key):
    z = np.load(os.path.join(DATA, f"field_{key}.npz"))
    return {k: z[k] for k in z.files}


def mirror(rho, F):
    return np.concatenate([-rho[:0:-1], rho]), np.concatenate([F[:, :0:-1], F], axis=1)


def walls(ax, f):
    b, d = float(f["b"]), float(f["d"])
    if d > 0:
        ax.add_patch(Rectangle((-3, -b - d), 6, d, fc="none", ec="none"))
    ax.plot([-3, 3], [-b, -b], color="k", lw=1.6)
    if d > 0:
        ax.plot([-3, 3], [-b - d, -b - d], color="k", lw=0.6)
        ax.add_patch(Rectangle((-3, -b - d - 0.12), 6, 0.12, fc=SUB, ec="none"))
    else:
        ax.add_patch(Rectangle((-3, -b - 0.12), 6, 0.12, fc=SUB, ec="none"))


fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.6), gridspec_kw={"wspace": 0.12})
fields = [load("uncoated_ks10"), load("coated_ks10")]
gas = lambda f: np.where(f["z"][:, None] >= -f["b"], f["T"], np.nan)
vmin = min(np.nanmin(gas(f)) for f in fields); vmax = max(np.nanmax(gas(f)) for f in fields)
ylo = -max(float(f["b"]) + float(f["d"]) for f in fields) - 0.12
lv = np.arange(np.floor(vmin / 0.2) * 0.2, vmax + 0.2, 0.2)
for ax, f, pan in zip(axes, fields, "ab"):
    R, T = mirror(f["rho"], f["T"])
    b = float(f["b"]); zg = f["z"] >= -b - 1e-9; zc = f["z"] <= -b + 1e-9
    cf = ax.contourf(R, f["z"][zg], T[zg], levels=lv, cmap="RdBu_r", norm=TwoSlopeNorm(0, vmin, vmax), extend="both")
    ax.contour(R, f["z"][zg], T[zg], levels=lv, colors="k", linewidths=0.35)
    if float(f["d"]) > 0:   # coating: colour saturates; isotherms at intervals of 1
        Tc = T[zc]
        ax.contourf(R, f["z"][zc], Tc, levels=lv, cmap="RdBu_r", norm=TwoSlopeNorm(0, vmin, vmax), extend="both")
        ax.contour(R, f["z"][zc], Tc, levels=np.arange(np.floor(np.nanmin(Tc)), np.nanmax(Tc), 1.0), colors="k",
                   linewidths=0.35, linestyles="solid")
    ax.add_patch(Circle((0, 0), 1, fc="none", ec="k", lw=1.0))
    walls(ax, f)
    ax.add_patch(Rectangle((-3, ylo), 6, -b - float(f["d"]) - ylo, fc=SUB, ec="none"))
    ax.set_aspect("equal"); ax.set_xlim(-3, 3); ax.set_ylim(ylo, 3)
    ax.set_xlabel(r"$\rho/a$"); ax.text(0.0, 1.02, f"({pan})", transform=ax.transAxes)
axes[0].set_ylabel(r"$z/a$"); axes[1].set_yticklabels([])
fig.colorbar(cf, ax=axes, label=r"$(T-T_0)/Ea$", shrink=0.85, pad=0.02)
fig.savefig(os.path.join(HERE, "fig18.pdf")); plt.close(fig)


def stream_panel(ax, f, pan, ylo):
    rho, z, P = f["rho"], f["z"], f["psi"]
    R, PM = mirror(rho, P)
    U = float(f["U"])
    # velocity from Psi on the right half; sign fixed so that v_z just below the particle on the axis equals U
    dPdr = np.gradient(P, rho, axis=1); dPdz = np.gradient(P, z, axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        vz = dPdr / rho[None, :]; vr = -dPdz / rho[None, :]
    j = np.argmin(np.abs(z + 1.05)); sgn = np.sign(U / vz[j, 2]) if vz[j, 2] != 0 else 1.0
    vz, vr = sgn * vz, sgn * vr
    m = np.nanmax(np.abs(P))
    g = m * np.geomspace(2e-3, 1, 9)
    lv = np.concatenate([-g[::-1], g])
    ax.contour(R, z, PM, levels=lv, colors="k", linewidths=0.5, linestyles="solid")
    ax.contour(R, z, PM, levels=[0], colors="k", linewidths=0.9, linestyles="--")
    # direction arrows on a sparse set of points lying on streamlines
    for zz in np.linspace(z[0] + 0.15, 2.8, 9):
        for rr in (0.6, 1.4, 2.3):
            i = np.argmin(np.abs(z - zz)); k = np.argmin(np.abs(rho - rr))
            if not (np.isfinite(vz[i, k]) and np.isfinite(vr[i, k])) or np.hypot(rr, zz) < 1.15:
                continue
            n = np.hypot(vz[i, k], vr[i, k])
            if n == 0:
                continue
            for s in (1, -1):
                ax.annotate("", xy=(s * rr + s * 0.12 * vr[i, k] / n, zz + 0.12 * vz[i, k] / n), xytext=(s * rr, zz),
                            arrowprops=dict(arrowstyle="-|>", color="#3b6ea5", lw=0.6, mutation_scale=6))
    ax.add_patch(Circle((0, 0), 1, fc="#dbe7f3", ec="k", lw=1.0, zorder=3))
    ax.add_artist(FancyArrowPatch((0, -0.3 * np.sign(U)), (0, 0.6 * np.sign(U)), arrowstyle="-|>", mutation_scale=10,
                                  color=ORANGE, lw=1.6, zorder=4))   # particle velocity (U < 0: toward the wall)
    if float(f["d"]) > 0:
        b, d = float(f["b"]), float(f["d"])
        ax.add_patch(Rectangle((-3, -b - d), 6, d, fc=COAT, ec="none", alpha=0.6))
    walls(ax, f)
    ax.add_patch(Rectangle((-3, ylo), 6, -float(f["b"]) - float(f["d"]) - ylo, fc=SUB, ec="none"))
    ax.set_aspect("equal"); ax.set_xlim(-3, 3); ax.set_ylim(ylo, 3)
    ax.set_xlabel(r"$\rho/a$"); ax.text(0.0, 1.02, f"({pan})", transform=ax.transAxes)


for stem, keys in (("fig19", ("uncoated_ks10", "coated_ks10")), ("fig20", ("coated_ks0.1", "coated_ks100"))):
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.6), gridspec_kw={"wspace": 0.12})
    ff = [load(k) for k in keys]
    ylo = -max(float(f["b"]) + float(f["d"]) for f in ff) - 0.12
    for ax, f, pan in zip(axes, ff, "ab"):
        stream_panel(ax, f, pan, ylo)
    axes[0].set_ylabel(r"$z/a$"); axes[1].set_yticklabels([])
    fig.savefig(os.path.join(HERE, f"{stem}.pdf")); plt.close(fig)
print("figures written")
