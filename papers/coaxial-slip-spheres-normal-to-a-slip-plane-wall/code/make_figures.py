"""Plot the parametric figures from figures/data/*.csv (written by compute_curves.py).

Run from code/:  python3 make_figures.py
"""
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import LogLocator, NullFormatter, FuncFormatter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from limits import fstar, slip_len  # noqa: E402

FIG = os.path.join(HERE, "..", "figures")
DATA = os.path.join(FIG, "data")
COL = ["#000000", "#0072B2", "#009E73", "#D55E00", "#AA3377"]
COL_LIGHT = ["#56B4E9", "#0072B2", "#009E73", "#D55E00", "#AA3377"]

plt.rcParams.update({"font.size": 10, "axes.labelsize": 11, "legend.fontsize": 9, "lines.linewidth": 1.8,
                     "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True, "ytick.right": True,
                     "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans"})


def load(name):
    path = os.path.join(DATA, name + ".csv")
    with open(path) as f:
        head = f.readline().strip().split(",")
    d = np.loadtxt(path, delimiter=",", skiprows=1)
    return head, d


def curves(name):
    head, d = load(name)
    x = d[:, 0]
    out = []
    for q in range(1, len(head), 2):
        lab = head[q].split(":")[0].split("=")[1]
        out.append((lab, d[:, q], d[:, q + 1]))
    return x, out


def nice(lab):
    return r"$\infty$" if lab == "inf" else lab


def legend(ax, title):
    ax.legend(title=title, ncol=5, loc="lower center", bbox_to_anchor=(0.5, 1.0), frameon=False,
              handlelength=1.4, columnspacing=0.9, handletextpad=0.4)


def panel_label(ax, s):
    ax.text(0.03, 0.95, s, transform=ax.transAxes, fontweight="bold", va="top")


def plain_log(ax, axis="y"):
    fmt = FuncFormatter(lambda v, _: f"{v:g}")
    getattr(ax, axis + "axis").set_major_formatter(fmt)


def two_panel(name, xlabel, title, ylab=(r"$F_1/F_1^{(0)}$", r"$F_2/F_2^{(0)}$"), logx=False, logy=(True, False),
              scale=None, xlim=None, cols=COL, out=None):
    x, cs = curves(name)
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.0))
    for k, ax in enumerate(axs):
        for c, (lab, F1, F2) in zip(cols, cs):
            y = (F1, F2)[k]
            if scale is not None:
                y = y * scale(lab, k)
            ax.plot(x, y, color=c, label=nice(lab))
        if logx:
            ax.set_xscale("log")
            plain_log(ax, "x")
        if logy[k]:
            ax.set_yscale("log")
            plain_log(ax, "y")
            ax.yaxis.set_minor_formatter(NullFormatter())
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylab[k])
        if xlim:
            ax.set_xlim(*xlim)
        legend(ax, title)
        panel_label(ax, "(a)" if k == 0 else "(b)")
    fig.tight_layout(w_pad=2.0)
    fig.savefig(os.path.join(FIG, (out or name) + ".pdf"))
    plt.close(fig)


def basset(lab):
    if lab == "inf":
        return 1.0
    b = float(lab)
    return (b + 2) / (b + 3)


def fig_contact():
    """(a) no-slip wall, (b) slip wall: drag on sphere 1 vs gap with lubrication asymptotes; (c) regime map."""
    fig = plt.figure(figsize=(7.0, 5.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05])
    axs = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1])]
    for k, (name, lw) in enumerate([("contact_noslip", 0.0), ("contact_slip", 1.0)]):
        ax = axs[k]
        x, cs = curves(name)
        for c, (lab, F1, F2) in zip(COL, cs):
            ax.plot(x, F1, color=c, label=nice(lab))
            ls = slip_len(np.inf if lab == "inf" else float(lab))
            f = basset(lab)
            dd = np.geomspace(1e-3, 3e-2, 30)
            if np.isfinite(lw) and lw > 0 and ls > 0:
                # logarithmic regime: slope of Eq. (lub_extensional), anchored at the smallest gap
                inv = (1 / ls if np.isfinite(ls) else 0.0) + 1 / lw
                rate = (inv / 6 + 1 / 3) / f
                y = F1[0] + rate * np.log(x[0] / dd)
            else:
                coef = 1.0 if (ls == 0 and lw == 0) else fstar(1e-6, ls, lw) / f
                y = coef / dd
            ax.plot(dd, y, color=c, ls="--", lw=1.0)
        ax.set_xscale("log"); ax.set_yscale("log")
        plain_log(ax, "x"); plain_log(ax, "y")
        ax.set_xlabel(r"$(z_0-a_1)/a_1$")
        ax.set_ylabel(r"$F_1/F_1^{(0)}$")
        ax.set_ylim(0.5, 2000)
        legend(ax, r"$\beta a/\eta$")
        panel_label(ax, "(a)" if k == 0 else "(b)")
    # (c) regime map from the lubrication theory
    ax = fig.add_subplot(gs[1, :])
    n = 61
    u = np.logspace(-2, 4.5, n)
    LS, LW = np.meshgrid(u, u, indexing="ij")
    d = 1e-3
    C = np.zeros_like(LS)
    P = np.zeros_like(LS)
    for i in range(n):
        for j in range(n):
            ls, lw = LS[i, j] * d, LW[i, j] * d
            F = lambda dd: fstar(dd, ls, lw) / dd + np.log(1 / dd) / 3
            C[i, j] = d * F(d)
            P[i, j] = -(np.log(F(d * 1.1)) - np.log(F(d / 1.1))) / (2 * np.log(1.1))
    im = ax.pcolormesh(LW, LS, C, cmap="cividis", shading="gouraud", vmin=0, vmax=1)
    cs = ax.contour(LW, LS, P, levels=[0.5], colors="w", linestyles="--", linewidths=1.2)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"$\ell_w/\delta$ (wall slip length / gap)")
    ax.set_ylabel(r"$\ell_s/\delta$")
    cb = fig.colorbar(im, ax=ax, pad=0.02)
    cb.set_label(r"$\delta F_1/(6\pi\eta a_1^2U_1)$")
    kw = dict(color="w", ha="center", va="center", fontsize=10)
    ax.text(0.06, 0.06, r"$1/\delta$", **kw)
    ax.text(3e3, 0.06, r"$1/(4\delta)$", **kw)
    ax.text(0.08, 1e3, r"$1/(4\delta)$", **kw)
    ax.text(8e3, 1e4, r"$\ln(1/\delta)$", **kw)
    # computed cases of panels (a)-(b) at delta = 1e-3 a1 (finite slip lengths only)
    for c, b in zip(COL[1:4], [0.1, 1.0, 10.0]):
        ax.plot([1e3 * 1.0], [1e3 / b], "o", mfc=c, mec="w", ms=6)
    panel_label(ax, "(c)")
    ax.texts[-1].set_color("w")
    fig.tight_layout(h_pad=1.2, w_pad=2.0)
    fig.savefig(os.path.join(FIG, "contact.pdf"))
    plt.close(fig)


def fig_cross():
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.0))
    x, cs = curves("slip1")
    for c, (lab, F1, F2) in zip(COL_LIGHT, cs):
        axs[0].plot(x, F2, color=c, label=nice(lab))          # sphere 2 no-slip: F2/F2^0 = -F2/(6 pi a2 U2)
    axs[0].set_xlabel(r"$\beta_1a_1/\eta$")
    axs[0].set_ylabel(r"$-F_2/(6\pi\eta a_2U_2)$")
    legend(axs[0], r"$a_1/z_0$")
    x, cs = curves("slip2")
    for c, (lab, F1, F2) in zip(COL, cs):
        axs[1].plot(x, F1, color=c, label=nice(lab))
    axs[1].set_xlabel(r"$\beta_2a_2/\eta$")
    axs[1].set_ylabel(r"$-F_1/(6\pi\eta a_1U_1)$")
    legend(axs[1], r"$(a_1+a_2)/d_{12}$")
    for k, ax in enumerate(axs):
        ax.set_xscale("log"); plain_log(ax, "x")
        panel_label(ax, "(a)" if k == 0 else "(b)")
    fig.tight_layout(w_pad=2.0)
    fig.savefig(os.path.join(FIG, "crossslip.pdf"))
    plt.close(fig)


def fig_velratio():
    head, d = load("H_equal")
    x, H11, H12, H21, H22 = d.T
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.0))
    for c, r in zip(COL, [-1, -0.5, 0, 0.5, 1]):
        axs[0].plot(x, H11 + H12 * r, color=c, label=f"{r:g}")
        axs[1].plot(x, H21 + H22 * r, color=c, label=f"{r:g}")
    axs[0].set_yscale("log"); plain_log(axs[0], "y"); axs[0].yaxis.set_minor_formatter(NullFormatter())
    axs[0].set_ylabel(r"$-F_1/(6\pi\eta a_1U_1)$")
    axs[1].set_ylabel(r"$-F_2/(6\pi\eta a_2U_1)$")
    for k, ax in enumerate(axs):
        ax.set_xlabel(r"$a_1/z_0$")
        ax.set_xlim(0, 0.95)
        legend(ax, r"$U_2/U_1$")
        panel_label(ax, "(a)" if k == 0 else "(b)")
    fig.tight_layout(w_pad=2.0)
    fig.savefig(os.path.join(FIG, "velratio.pdf"))
    plt.close(fig)


def main(which=None):
    jobs = {
        "wall_equal": lambda: two_panel("wall_equal", r"$a_1/z_0$", r"$\beta_wa_1/\eta$", logy=(True, False), xlim=(0, 1)),
        "wallslip_equal": lambda: two_panel("wallslip_equal", r"$\beta_wa_1/\eta$", r"$a_1/z_0$", logx=True,
                                            logy=(True, False), cols=COL_LIGHT),
        "contact": fig_contact,
        "spacing_equal": lambda: two_panel("spacing_equal", r"$(a_1+a_2)/d_{12}$", r"$a_1/z_0$", logy=(True, False), xlim=(0, 1)),
        "spacing_unequal": lambda: two_panel("spacing_unequal", r"$(a_1+a_2)/d_{12}$", r"$a_2/a_1$", logy=(False, True), xlim=(0, 1)),
        "sizeratio": lambda: two_panel("sizeratio", r"$a_2/a_1$", r"$a_1/z_0$", logx=True, logy=(True, True)),
        "particleslip": lambda: two_panel("particleslip", r"$\beta a/\eta$", r"$a_1/z_0$", logx=True, logy=(True, False),
                                          ylab=(r"$-F_1/(6\pi\eta a_1U_1)$", r"$-F_2/(6\pi\eta a_2U_2)$"),
                                          scale=lambda lab, k: None, cols=COL_LIGHT),
        "crossslip": fig_cross,
        "velratio": fig_velratio,
    }
    for k, f in jobs.items():
        if which and k not in which:
            continue
        if k == "particleslip":
            _particleslip()
            continue
        try:
            f()
            print("figure", k)
        except FileNotFoundError as e:
            print("skip", k, "(no data)", e)


def _particleslip():
    x, cs = curves("particleslip")
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.0))
    f = (x + 2) / (x + 3)
    for c, (lab, F1, F2) in zip(COL_LIGHT, cs):
        axs[0].plot(x, F1 * f, color=c, label=nice(lab))
        axs[1].plot(x, F2 * f, color=c, label=nice(lab))
    axs[0].set_yscale("log"); plain_log(axs[0], "y"); axs[0].yaxis.set_minor_formatter(NullFormatter())
    axs[0].set_ylabel(r"$-F_1/(6\pi\eta a_1U_1)$")
    axs[1].set_ylabel(r"$-F_2/(6\pi\eta a_2U_2)$")
    for k, ax in enumerate(axs):
        ax.set_xscale("log"); plain_log(ax, "x")
        ax.set_xlabel(r"$\beta a/\eta$")
        legend(ax, r"$a_1/z_0$")
        panel_label(ax, "(a)" if k == 0 else "(b)")
    fig.tight_layout(w_pad=2.0)
    fig.savefig(os.path.join(FIG, "particleslip.pdf"))
    plt.close(fig)
    print("figure particleslip")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
