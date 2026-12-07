"""All data figures (Figs. 2-12) from figures/data/*.csv and results/*.npz."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "code"))
from common import read_csv, RESULTS  # noqa: E402

plt.rcParams.update({
    "font.size": 8, "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "mathtext.fontset": "stix", "font.family": "STIXGeneral", "lines.linewidth": 1.2,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
})
W1, W2 = 3.4, 7.0
# Okabe-Ito palette + line styles (greyscale-safe); one fixed style per parameter value in every figure
OI = ["#0072B2", "#E69F00", "#000000", "#009E73", "#D55E00", "#CC79A7", "#56B4E9"]
LS = ["-", "--", "-", "-.", ":", (0, (5, 1, 1, 1, 1, 1))]
CHI_STYLE = {"0.6": (OI[0], "-"), "0.8": (OI[6], "--"), "1": (OI[2], "-"), "1.25": (OI[1], "-."), "1.6": (OI[4], ":")}
ALPHA_STYLE = {"0": (OI[2], "-"), "0.5": (OI[0], "--"), "1": (OI[6], (0, (5, 1, 1, 1, 1, 1))),
               "2": (OI[3], "-."), "5": (OI[1], (0, (3, 1, 1, 1))), "10": (OI[5], (0, (8, 2))),
               "20": (OI[4], ":"), "3": (OI[3], "-."), "30": (OI[4], ":")}


def chi_label(key):
    v = key.split("=")[1]
    return rf"$\chi={v}$", CHI_STYLE[v]


def alpha_label(key):
    v = key.split("=")[1]
    return rf"$\alpha={v}$", ALPHA_STYLE[v]


def panel_label(ax, s):
    ax.set_title(s, loc="left", fontsize=8)


def plot_family(ax, stem, panel, labeller, logx=False):
    x, cols = read_csv(stem, panel)
    for key, y in cols.items():
        lab, (c, ls) = labeller(key)
        ax.plot(x, y, color=c, ls=ls, label=lab)
    if logx:
        ax.set_xscale("log")
    ax.set_xlim(x[0], x[-1])
    return x, cols


def save(fig, name):
    fig.savefig(HERE / f"{name}.pdf")
    plt.close(fig)
    print("wrote", name)


def fig04():
    fig, axs = plt.subplots(1, 2, figsize=(W2, 2.5))
    plot_family(axs[0], "fig04", "a", chi_label, logx=True)
    axs[0].set_xlabel(r"$\alpha$"); axs[0].set_ylabel(r"$U^*$"); axs[0].set_ylim(0, 1.12)
    plot_family(axs[1], "fig04", "b", chi_label, logx=True)
    axs[1].set_xlabel(r"$\alpha$"); axs[1].set_ylabel(r"$U^*/U^*_{\mathrm{sphere}}$")
    panel_label(axs[0], "(a)"); panel_label(axs[1], "(b)")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="center right", frameon=False)
    fig.tight_layout(rect=(0, 0, 0.88, 1))
    save(fig, "fig04")


def fig05():
    fig, axs = plt.subplots(1, 2, figsize=(W2, 2.5))
    plot_family(axs[0], "fig05", "a", alpha_label)
    axs[0].set_xlabel(r"$\chi=1+\varepsilon$"); axs[0].set_ylabel(r"$U^*$"); axs[0].set_ylim(bottom=0)
    plot_family(axs[1], "fig05", "b", alpha_label)
    axs[1].set_xlabel(r"$\chi=1+\varepsilon$"); axs[1].set_ylabel(r"$U^*/U^*_{\mathrm{sphere}}$")
    for ax in axs:
        ax.axvline(1, color="0.7", lw=0.5, zorder=0)
    panel_label(axs[0], "(a)"); panel_label(axs[1], "(b)")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="center right", frameon=False)
    fig.tight_layout(rect=(0, 0, 0.88, 1))
    save(fig, "fig05")


def two_panel(stem, labeller, xlabel, titles, logx=False, ylim0=True):
    fig, axs = plt.subplots(1, 2, figsize=(W2, 2.5), sharey=False)
    for ax, panel, t in zip(axs, ("a", "b"), titles):
        plot_family(ax, stem, panel, labeller, logx=logx)
        ax.set_xlabel(xlabel); ax.set_ylabel(r"$U^*$")
        if ylim0:
            ax.set_ylim(bottom=0)
        panel_label(ax, f"({panel}) {t}")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="center right", frameon=False)
    fig.tight_layout(rect=(0, 0, 0.88, 1))
    save(fig, stem)


def fig03():
    d = np.load(RESULTS / "fields.npz")
    fig, axs = plt.subplots(1, 4, figsize=(W2, 2.9))
    for ax, (chi, al, lab) in zip(axs, [(0.6, 0, "(a)"), (0.6, 5, "(b)"), (1.6, 0, "(c)"), (1.6, 5, "(d)")]):
        key = f"chi{chi:g}_a{al:g}"
        x, z, psi = d[key + "_x"], d[key + "_z"], d[key + "_psi"]
        X, Z = np.meshgrid(x, z)
        # speed |q| from psi: q_z = (1/x) dpsi/dx, q_x = -(1/x) dpsi/dz (cylindrical form of Eq. (streamfn))
        dpdz, dpdx = np.gradient(psi, z, x)
        with np.errstate(divide="ignore", invalid="ignore"):
            sp_ = np.hypot(dpdx, dpdz) / X
        sp_[:, 0] = sp_[:, 1]
        U = float(d[key + "_U"])
        lev = np.linspace(-3, 0, 13)
        cs = ax.contourf(X, Z, np.log10(np.clip(sp_ / U, 1e-3, 1)), levels=lev, cmap="Blues")
        ax.contourf(-X, Z, np.log10(np.clip(sp_ / U, 1e-3, 1)), levels=lev, cmap="Blues")
        m = np.nanmax(np.abs(psi))
        levels = np.sort(np.concatenate([-m * np.geomspace(1e-3, 1, 9), m * np.geomspace(1e-3, 1, 9)]))
        for sgn in (-1, 1):
            ax.contour(X, Z, psi, levels=[lv for lv in levels if np.sign(lv) == sgn], colors="k" if sgn > 0 else "0.45",
                       linewidths=0.6, linestyles="-" if sgn > 0 else "--")
            ax.contour(-X, Z, psi, levels=[lv for lv in levels if np.sign(lv) == sgn], colors="k" if sgn > 0 else "0.45",
                       linewidths=0.6, linestyles="-" if sgn > 0 else "--")
        th = np.linspace(0, 2 * np.pi, 300)
        ax.fill(chi * np.sin(th), np.cos(th), color="#f2e2c4", ec="k", lw=0.8)
        ax.set_aspect("equal"); ax.set_xlim(-2.5, 2.5); ax.set_ylim(-3, 3)
        ax.set_xlabel(r"$x$")
        if ax is axs[0]:
            ax.set_ylabel(r"$z$")
        else:
            ax.set_yticklabels([])
        ax.set_title(rf"{lab} $\chi={chi:g}$, $\alpha={al:g}$", fontsize=8)
    fig.tight_layout(rect=(0, 0, 0.92, 1))
    cax = fig.add_axes((0.93, 0.2, 0.012, 0.6))
    cb = fig.colorbar(cs, cax=cax, ticks=[-3, -2, -1, 0])
    cb.set_label(r"$\log_{10}(|\mathbf{q}|/U^*)$")
    save(fig, "fig03")


KSET_STYLE = {"creep only": (OI[2], "-"), "k=0.1": (OI[0], "--"), "k=1": (OI[3], "-."),
              "k=10": (OI[1], (0, (3, 1, 1, 1))), "k=100": (OI[4], ":")}
KSET_LABEL = {"creep only": r"$k^*=0$, creep only", "k=0.1": r"$k^*=0.1$", "k=1": r"$k^*=1$",
              "k=10": r"$k^*=10$", "k=100": r"$k^*=100$"}


def fig02():
    fig, axs = plt.subplots(1, 2, figsize=(W2, 2.6))
    x, cols = read_csv("fig02", "a")
    ax = axs[0]
    from matplotlib.lines import Line2D
    hs = []
    for al in ("0.5", "2", "10"):
        c, _ = ALPHA_STYLE[al]
        ax.plot(x, cols[f"pert2 alpha={al}"], color=c, ls="-")
        ax.plot(x, cols[f"pert1 alpha={al}"], color=c, ls=":", lw=0.9)
        ax.plot(x[::10], cols[f"colloc alpha={al}"][::10], "o", ms=3, mfc="none", mec=c, mew=0.8)
        hs.append(Line2D([], [], color=c, label=rf"$\alpha={al}$"))
    hs += [Line2D([], [], color="0.3", ls="-", label=r"$O(\varepsilon^2)$"),
           Line2D([], [], color="0.3", ls=":", label=r"$O(\varepsilon)$"),
           Line2D([], [], color="0.3", ls="none", marker="o", mfc="none", ms=3, label="collocation")]
    ax.axvline(1, color="0.7", lw=0.5, zorder=0)
    ax.set_xlim(x[0], x[-1]); ax.set_xlabel(r"$\chi=1+\varepsilon$"); ax.set_ylabel(r"$U^*$")
    panel_label(ax, "(a)")
    ax.legend(handles=hs, fontsize=6, frameon=False, loc="lower left", ncol=2)
    ax = axs[1]
    x, cols = read_csv("fig02", "b")
    ax.loglog(x, cols["err1"], color=OI[0], ls="-", label=r"$O(\varepsilon)$, both shapes")
    for name, mk in (("oblate", "-"), ("prolate", "--")):
        ax.loglog(x, cols[f"err2 {name}"], color=OI[4], ls=mk, label=rf"$O(\varepsilon^2)$, {name}")
    for p, y0, lab in ((2, 3e-6, "slope 2"), (3, 3e-11, "slope 3")):
        xx = np.array([0.012, 0.06])
        ax.loglog(xx, y0 * (xx / 0.012) ** p, color="0.5", lw=0.6)
        ax.text(0.065, y0 * 5 ** p, lab, fontsize=6, color="0.4", va="center", ha="left")
    from matplotlib.ticker import NullFormatter
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.set_xlim(x[0], x[-1]); ax.set_xlabel(r"$|\varepsilon|$"); ax.set_ylabel(r"$|U^*_{\mathrm{pert}}-U^*_{\mathrm{coll}}|$")
    ax.legend(fontsize=6, frameon=False, loc="lower right")
    panel_label(ax, r"(b) $\alpha=2$")
    fig.tight_layout()
    save(fig, "fig02")


def fig10():
    fig, axs = plt.subplots(1, 2, figsize=(W2, 2.5))
    for ax, panel, mk, lab in ((axs[0], "a", "markers1", r"$U_1^*$"), (axs[1], "b", "markers2", r"$U_2^*$")):
        x, cols = read_csv("fig10", panel)
        for key, y in cols.items():
            c, ls = KSET_STYLE[key]
            ax.plot(x, y, color=c, ls=ls, label=KSET_LABEL[key])
        dm = np.load(RESULTS / "fig10_markers.npz")
        for key in ("creep only", "k=10"):
            ax.plot(dm["alpha"], dm[f"u{1 if panel == 'a' else 2} {key}"], "o", ms=3.5, mfc="none",
                    mec=KSET_STYLE[key][0], mew=0.8)
        if panel == "a":  # asymptotes of the closed form (eq:U1hook), creep only
            xs = x[x <= 1.2]; ax.plot(xs, -4 * xs**2 / 15, ":", color="0.35", lw=1.1, label=r"$-4\alpha^2/15$")
        ax.set_xscale("log"); ax.set_xlim(x[0], x[-1]); ax.axhline(0, color="0.7", lw=0.5, zorder=0)
        ax.set_xlabel(r"$\alpha$"); ax.set_ylabel(lab)
        panel_label(ax, f"({panel})")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="center right", frameon=False)
    fig.tight_layout(rect=(0, 0, 0.82, 1))
    save(fig, "fig10")


def fig11():
    fig, axs = plt.subplots(1, 2, figsize=(W2, 2.7))
    for ax, tag, t in ((axs[0], "hook", r"(a) $k^*=0$, creep only"), (axs[1], "default", r"(b) $k^*=10$, $C_t^*=0.1$, $C_m^*=0.05$")):
        d = np.load(RESULTS / f"regime_{tag}.npz")
        a, c, G, s = d["alpha"], d["chi"], d["U"], d["Usph"]
        shape = 100 * (G / s[None, :] - 1)
        A, Cc = np.meshgrid(a, c)
        lev = [-60, -40, -20, -10, -5, -1, 1, 5, 10, 20, 40, 60, 80]
        cs = ax.contourf(A, Cc, shape, levels=[-100] + lev + [200], cmap="RdBu", vmin=-90, vmax=90)
        cs.set_edgecolor("face")
        cl = ax.contour(A, Cc, shape, levels=lev, colors="k", linewidths=0.4)
        ax.clabel(cl, fmt="%g", fontsize=5.5)
        e = np.load(RESULTS / f"regime_err_{tag}.npz")
        ce = ax.contour(A, Cc, 100 * e["err"], levels=[1], colors=OI[1], linewidths=1.4, linestyles="--")
        ax.set_xscale("log"); ax.set_xlabel(r"$\alpha$"); ax.set_ylabel(r"$\chi$")
        ax.axhline(1, color="k", lw=0.6)
        panel_label(ax, t)
    fig.tight_layout()
    save(fig, "fig11")


def fig12():
    fig, axs = plt.subplots(1, 2, figsize=(W2, 2.5), sharey=True)
    for ax, panel, t in ((axs[0], "a", r"(a) $\sqrt{K}=5\,\mu$m"), (axs[1], "b", r"(b) $\sqrt{K}=1\,\mu$m")):
        x, cols = read_csv("fig12", panel)
        for key, y in cols.items():
            if key.startswith("clear"):
                ax.plot(x, y, color="0.55", lw=0.8, ls=(0, (1, 1)), label=r"clear gas, $\chi=1$")
            else:
                v = key.split("=")[1]
                c, ls = CHI_STYLE[v]
                ax.plot(x, y, color=c, ls=ls, label=rf"$\chi={v}$")
        ax.set_xscale("log"); ax.set_xlim(x[0], x[-1]); ax.set_ylim(bottom=0)
        from matplotlib.ticker import FixedLocator, FixedFormatter, NullFormatter
        ax.xaxis.set_major_locator(FixedLocator([1, 2, 5, 10]))
        ax.xaxis.set_major_formatter(FixedFormatter(["1", "2", "5", "10"]))
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.set_xlabel(r"polar semi-axis $b$ ($\mu$m)")
        panel_label(ax, t)
    axs[0].set_ylabel(r"$|U|$ ($\mu$m s$^{-1}$)")
    h, l = axs[1].get_legend_handles_labels()
    fig.legend(h, l, loc="center right", frameon=False)
    fig.tight_layout(rect=(0, 0, 0.84, 1))
    save(fig, "fig12")


if __name__ == "__main__":
    which = sys.argv[1:] or ["fig02", "fig03", "fig04", "fig05", "fig06", "fig07", "fig08", "fig09", "fig10",
                             "fig11", "fig12"]
    for w in which:
        if w == "fig06":
            two_panel("fig06", chi_label, r"$k^*$", (r"$\alpha=0.5$", r"$\alpha=5$"), logx=True)
        elif w == "fig07":
            two_panel("fig07", alpha_label, r"$C_t^*$", (r"$\chi=0.6$", r"$\chi=1.6$"))
        elif w == "fig08":
            two_panel("fig08", chi_label, r"$C_m^*$", (r"$\alpha=0.5$", r"$\alpha=5$"))
        elif w == "fig09":
            two_panel("fig09", alpha_label, r"$C_h^*$", (r"$k^*=0.1$", r"$k^*=10$"))
        else:
            globals()[w]()
