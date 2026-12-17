"""Shared figure style, data export and access to the computed mobility tables."""
import pathlib, sys
import numpy as np
import matplotlib
import matplotlib.ticker
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
FIG = ROOT / "figures"
DATA = HERE / "data"
RES = ROOT / "results"
sys.path.insert(0, str(ROOT / "code"))

FULL, COL = 7.0, 3.4          # printed widths (in)
# Okabe-Ito palette, also separated by line style in greyscale
COLORS = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#000000"]
STYLES = ["-", "--", "-.", ":", (0, (5, 1, 1, 1, 1, 1)), (0, (1, 1)), "-"]
MARKERS = ["o", "s", "^", "D", "v", "P", "X"]
# the same conductivity keeps the same colour in every figure
KAPPA_STYLE = {0.5: 0, 2.0: 3, 5.7: 1, 53.0: 2, 1000.0: 6}
KAPPA_NAME = {0.5: "0.5", 2.0: "2", 5.7: "5.7 (PSL)", 53.0: "53 (silica)", 1000.0: "1000 (alumina)"}


def kappa_label(kap):
    """Legend text: the value in mathematics, the material name in roman type."""
    num, _, name = KAPPA_NAME[kap].partition(" ")
    return fr"$\kappa={num}$" + (f" {name}" if name else "")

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


# ------------------------------------------------------------------ mobility tables
_MOB = None


def mob():
    global _MOB
    if _MOB is None:
        _MOB = dict(np.load(RES / "mobility.npz"))
    return _MOB


def rows(tag, **fix):
    """Rows of table `tag` with fixed parameters (ka, H, kappa, Kn, Ch); returns (par, val) sorted by H."""
    d = mob()
    names = dict(ka=0, H=1, kappa=2, Kn=3, Ch=4)
    sel = d["tag"] == tag
    for k, v in fix.items():
        sel &= np.isclose(d["par"][:, names[k]], v, rtol=1e-9, atol=1e-12)
    par, val = d["par"][sel], d["val"][sel]
    return par, val


def m_of(H, Kn):
    """Settling mobility m(H) (Brenner's correction for the slip sphere) at the tabulated heights."""
    d = mob()
    Hg = d["H_GRID"]
    m = d[f"m_{Kn}"]
    return np.interp(H, Hg, m)


def mobility(ka, kappa, Kn, Ch=3.0, tag=None):
    """dynamics.Mobility for one (ka, kappa, Kn) from the tables (trap table T, else table A)."""
    from dynamics import Mobility
    for t in ([tag] if tag else ["T", "A"]):
        par, val = rows(t, ka=ka, kappa=kappa, Kn=Kn, Ch=Ch)
        if len(par) >= 6:
            break
    o = np.argsort(par[:, 1])
    H = par[o, 1]
    return Mobility(ka, H, val[o, 0], val[o, 1], val[o, 2], m_of(H, Kn))


def spline_log(x, y, xf):
    """Cubic spline through (ln x, y), evaluated at xf (for dense plotting of smooth tabulated functions)."""
    from scipy.interpolate import CubicSpline
    return CubicSpline(np.log(x), y)(np.log(xf))
