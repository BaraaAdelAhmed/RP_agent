"""Shared figure style, data export and access to the computed curves."""
import pathlib, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
DATA = HERE / "data"
sys.path.insert(0, str(HERE.parent / "code"))

FULL, COL = 7.0, 3.4          # printed widths (in)
# Okabe-Ito palette, also separated by line style in greyscale
COLORS = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#000000"]
STYLES = ["-", "--", "-.", ":", (0, (5, 1, 1, 1, 1, 1)), (0, (1, 1)), "-"]
MARKERS = ["o", "s", "^", "D", "v", "P", "X"]

plt.rcParams.update({
    "font.size": 8.5, "axes.labelsize": 9, "legend.fontsize": 7.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "font.family": "serif", "mathtext.fontset": "cm", "axes.linewidth": 0.6, "lines.linewidth": 1.2,
    "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True, "ytick.right": True,
    "legend.frameon": False, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def style(i):
    return dict(color=COLORS[i % len(COLORS)], ls=STYLES[i % len(STYLES)])


def panel_label(ax, s, x=-0.01, y=1.015):
    ax.text(x, y, f"({s})", transform=ax.transAxes, va="bottom", ha="right", fontsize=9)


def save_csv(stem, panel, x, curves, xscale="log", yscale="linear", xname="x"):
    """curves: dict label -> y array on the common x grid"""
    DATA.mkdir(parents=True, exist_ok=True)
    f = DATA / f"{stem}__{panel}.csv"
    labels = list(curves)
    with open(f, "w") as fh:
        fh.write(f"# xscale={xscale} yscale={yscale}\n")
        fh.write(",".join([xname] + [l.replace(",", ";") for l in labels]) + "\n")
        for i in range(len(x)):
            fh.write(",".join([f"{x[i]:.8g}"] + [f"{curves[l][i]:.8g}" for l in labels]) + "\n")


def savefig(fig, stem):
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{stem}.pdf")
    plt.close(fig)


def plain_log_ticks(ax, axis="y"):
    """readable tick labels (0.8, 1, 2, ...) on a log axis that spans less than two decades"""
    from matplotlib.ticker import FuncFormatter, LogLocator
    a = ax.yaxis if axis == "y" else ax.xaxis
    a.set_major_locator(LogLocator(subs=(1.0, 1.5, 2.0, 3.0, 5.0, 8.0)))
    a.set_minor_locator(LogLocator(subs=np.arange(1, 10)))
    a.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    a.set_minor_formatter(FuncFormatter(lambda v, _: ""))


def fmt_inf(v):
    return r"\infty" if v is None or (isinstance(v, float) and np.isinf(v)) else f"{v:g}"
