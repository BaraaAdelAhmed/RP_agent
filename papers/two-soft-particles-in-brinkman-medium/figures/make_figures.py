"""Generate every parametric figure, the convergence table and the error figure of the paper with soft_pair.py.
Run from the project folder:  python3 figures/make_figures.py [names...]
Data are cached in figures/data/<name>.npz; figures are written to figures/<name>.pdf.
"""
import os, sys, itertools
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
import soft_pair as S
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data"); os.makedirs(DATA, exist_ok=True)
plt.rcParams.update({"font.size": 8.5, "axes.labelsize": 9, "legend.fontsize": 8, "xtick.labelsize": 8,
                     "ytick.labelsize": 8, "mathtext.fontset": "cm", "font.family": "serif",
                     "axes.linewidth": 0.6, "lines.linewidth": 1.25, "xtick.direction": "in",
                     "ytick.direction": "in", "xtick.top": True, "ytick.right": True})
COL = ["#0072B2", "#D55E00", "#009E73"]          # Okabe-Ito: blue, vermillion, green
LS = ["-", "--", ":"]
CLEAR = 0.0                                      # clear exterior fluid: exact Stokes exterior (alpha_3 = 0)
NOSLIP, PERFECT = 1e-8, 1e8


def _w(args):
    d, kw = args
    try:
        return S.W(d, **kw)
    except Exception:
        return np.nan


_CUR = {"name": None, "key": 0}


def sweep(xs, make):
    """make(x) -> (delta, kwargs). Parallel evaluation of W, cached per curve in figures/data/."""
    _CUR["key"] += 1
    f = os.path.join(DATA, f"{_CUR['name']}__{_CUR['key']:02d}.npy")
    if os.path.exists(f):
        return np.load(f)
    with Pool(4) as p:
        y = np.array(p.map(_w, [make(x) for x in xs], chunksize=4))
    np.save(f, y)
    print(f"   {_CUR['name']} curve {_CUR['key']} done, nan={int(np.isnan(y).sum())}", flush=True)
    return y


def cached(name, compute):
    _CUR["name"] = name; _CUR["key"] = 0
    f = os.path.join(DATA, name + ".npz")
    if os.path.exists(f):
        return dict(np.load(f, allow_pickle=True))
    d = compute(); np.savez(f, **d); return d


def _lab(title, l):
    """title like r'$\alpha_1$', l like '5' or r'\to0' -> r'$\alpha_1=5$' or r'$\alpha_1\to0$'."""
    t = title.strip("$").rstrip("=")
    return f"${t}{l}$" if l.startswith("\\") else f"${t}={l}$"


def two_panel(name, x, curves, xlabel, colour_labels, style_labels, colour_title, style_title,
              logx=False, vline=None, ylabels=("$W$", "$W$"), shade=None):
    """curves[(panel, ci, si)] = y array."""
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.75))
    for p, ax in enumerate(axs):
        for (pp, ci, si), y in curves.items():
            if pp == p:
                ax.plot(x, y, color=COL[ci], ls=LS[si])
        if logx: ax.set_xscale("log")
        if vline is not None: ax.axvline(vline, color="0.5", lw=0.6, ls="-.")
        if shade is not None: ax.axvspan(shade, x[-1], color="0.9", lw=0, zorder=0)
        ax.set_xlabel(xlabel); ax.set_ylabel(ylabels[p])
        ax.set_xlim(x[0], x[-1])
        ax.text(0.0, 1.02, "(a) $U_r=1$" if p == 0 else "(b) $U_r=-1$", transform=ax.transAxes, va="bottom")
    hc = [Line2D([], [], color=COL[i], ls="-") for i in range(len(colour_labels))]
    hs = [Line2D([], [], color="k", ls=LS[i]) for i in range(len(style_labels))]
    fig.legend(hc + hs, [_lab(colour_title, l) for l in colour_labels] + [_lab(style_title, l) for l in style_labels],
               loc="upper center", ncol=len(hc) + len(hs), frameon=False, bbox_to_anchor=(0.5, 1.0),
               handlelength=2.2, columnspacing=1.2)
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    fig.savefig(os.path.join(HERE, name + ".pdf")); plt.close(fig)


# ------------------------------------------------------------------------------------------------ figures
def fig_delta():
    name = "Fig_W_vs_delta"
    x = np.concatenate([np.linspace(0.001, 0.8, 120), np.linspace(0.8, 0.995, 100)[1:]])
    lams = [NOSLIP, 1.0, PERFECT]; als = [1, 5, 10]
    def compute():
        out = {"x": x}
        for p, Ur in enumerate([1, -1]):
            for ci, al1 in enumerate(als):
                for si, lam in enumerate(lams):
                    kw = dict(a1=0.5, b2=2.0, a2=1.0, al1=al1, al2=5, al3=5, lam1=lam, lam2=1, xi=-0.3, Ur=Ur)
                    out[f"{p}_{ci}_{si}"] = sweep(x, lambda d: (d, kw))
        return out
    D = cached(name, compute)
    curves = {tuple(map(int, k.split("_"))): v for k, v in D.items() if k != "x"}
    # gap (b1+b2)(1/delta-1) < 3 sqrt(K3) = 3 sqrt(phi3)/alpha3 (alpha3 = 5, phi3 = 0.8): Brinkman continuum questionable
    dmax = 1/(1 + 3*np.sqrt(0.8)/5/3.0)
    two_panel(name, D["x"], curves, r"$\delta$", ["1", "5", "10"], [r"\to0", "1", r"\to\infty"],
              r"$\alpha_1=$", r"$\lambda_1$", shade=dmax)
    _fix_math_legend(name)


def _fix_math_legend(name):
    pass   # labels are assembled with mathtext below where needed


def fig_alpha3():
    name = "Fig_W_vs_alpha3"
    x = np.logspace(-2, 2, 200)
    ds = [0.001, 0.5, 0.9]; xis = [-0.3, 0.0, 0.3]
    def compute():
        out = {"x": x}
        for p, Ur in enumerate([1, -1]):
            for ci, xi in enumerate(xis):
                for si, d in enumerate(ds):
                    out[f"{p}_{ci}_{si}"] = sweep(x, lambda a3: (d, dict(a1=0.5, b2=1.0, a2=0.5, al1=5, al2=5, al3=a3,
                                                                       lam1=1, lam2=1, xi=xi, Ur=Ur)))
        return out
    D = cached(name, compute)
    curves = {tuple(map(int, k.split("_"))): v for k, v in D.items() if k != "x"}
    two_panel(name, D["x"], curves, r"$\alpha_3$", ["-0.3", "0", "0.3"], ["0.001", "0.5", "0.9"],
              r"$\xi=$", r"$\delta=$", logx=True, vline=5.0)


def fig_xi():
    name = "Fig_W_vs_xi"
    x = np.linspace(-0.6, 0.6, 201)
    a3s = [CLEAR, 1.0, 5.0]; a1s = [1, 5, 20]
    def compute():
        out = {"x": x}
        for p, Ur in enumerate([1, -1]):
            for ci, al1 in enumerate(a1s):
                for si, a3 in enumerate(a3s):
                    out[f"{p}_{ci}_{si}"] = sweep(x, lambda xi: (0.6, dict(a1=0.5, b2=2.0, a2=1.0, al1=al1, al2=5,
                                                                         al3=a3, lam1=1, lam2=1, xi=xi, Ur=Ur)))
        return out
    D = cached(name, compute)
    curves = {tuple(map(int, k.split("_"))): v for k, v in D.items() if k != "x"}
    two_panel(name, D["x"], curves, r"$\xi$", ["1", "5", "20"], [r"\to0", "1", "5"], r"$\alpha_1=$", r"$\alpha_3$",
              vline=0.0)


def fig_core():
    name = "Fig_W_vs_a1b1"
    x = np.linspace(0.05, 0.98, 200)
    a3s = [CLEAR, 1.0, 5.0]; xis = [-0.5, 0.0, 0.5]
    def compute():
        out = {"x": x}
        for p, Ur in enumerate([1, -1]):
            for ci, xi in enumerate(xis):
                for si, a3 in enumerate(a3s):
                    out[f"{p}_{ci}_{si}"] = sweep(x, lambda r: (0.8, dict(a1=r, b2=1.0, a2=0.5, al1=2, al2=5, al3=a3,
                                                                        lam1=1, lam2=1, xi=xi, Ur=Ur)))
        return out
    D = cached(name, compute)
    curves = {tuple(map(int, k.split("_"))): v for k, v in D.items() if k != "x"}
    two_panel(name, D["x"], curves, r"$a_1/b_1$", ["-0.5", "0", "0.5"], [r"\to0", "1", "5"], r"$\xi=$", r"$\alpha_3$")


def fig_size():
    name = "Fig_W_vs_b2b1"
    x = np.logspace(-2, 2, 200)
    a3s = [0.1, 5.0, 10.0]; xis = [-0.5, 0.0, 0.5]
    def compute():
        out = {"x": x}
        for p, Ur in enumerate([1, -1]):
            for ci, xi in enumerate(xis):
                for si, a3 in enumerate(a3s):
                    out[f"{p}_{ci}_{si}"] = sweep(x, lambda r: (0.5, dict(a1=0.5, b2=r, a2=0.5*r, al1=5, al2=5, al3=a3,
                                                                        lam1=1, lam2=1, xi=xi, Ur=Ur)))
        return out
    D = cached(name, compute)
    curves = {tuple(map(int, k.split("_"))): v for k, v in D.items() if k != "x"}
    two_panel(name, D["x"], curves, r"$b_2/b_1$", ["-0.5", "0", "0.5"], ["0.1", "5", "10"], r"$\xi=$", r"$\alpha_3=$",
              logx=True, vline=1.0)


def fig_lambda():
    name = "Fig_W_vs_lambda1"
    x = np.logspace(-3, 2, 200)
    a1s = [0.5, 0.75, 0.9]; a3s = [CLEAR, 1.0, 5.0]
    def compute():
        out = {"x": x}
        for p, Ur in enumerate([1, -1]):
            for ci, a3 in enumerate(a3s):
                for si, a1 in enumerate(a1s):
                    out[f"{p}_{ci}_{si}"] = sweep(x, lambda lam: (0.9, dict(a1=a1, b2=1.0, a2=0.5, al1=1, al2=5, al3=a3,
                                                                          lam1=lam, lam2=1, xi=-0.1, Ur=Ur)))
        return out
    D = cached(name, compute)
    curves = {tuple(map(int, k.split("_"))): v for k, v in D.items() if k != "x"}
    two_panel(name, D["x"], curves, r"$\lambda_1$", [r"\to0", "1", "5"], ["0.5", "0.75", "0.9"], r"$\alpha_3$",
              r"$a_1/b_1=$", logx=True)


def fig_eta():
    name = "Fig_W_vs_eta1"
    x = np.logspace(0, 2, 200)
    a3s = [CLEAR, 1.0, 5.0]; xis = [-0.5, 0.0, 0.5]
    def compute():
        out = {"x": x}
        for p, Ur in enumerate([1, -1]):
            for ci, xi in enumerate(xis):
                for si, a3 in enumerate(a3s):
                    p3 = 1/(1+0.05*a3)
                    out[f"{p}_{ci}_{si}"] = sweep(x, lambda e: (0.8, dict(a1=0.5, b2=2.0, a2=1.0, al1=2, al2=5, al3=a3,
                                                                        lam1=1, lam2=1, xi=xi, Ur=Ur, phi1=p3/e)))
        return out
    D = cached(name, compute)
    curves = {tuple(map(int, k.split("_"))): v for k, v in D.items() if k != "x"}
    two_panel(name, D["x"], curves, r"$\eta_1=\phi_3/\phi_1$", ["-0.5", "0", "0.5"], [r"\to0", "1", "5"],
              r"$\xi=$", r"$\alpha_3$", logx=True)


BASE4 = dict(a1=0.5, b2=2.0, a2=1.0, al1=10, al2=5, al3=1, lam1=1, lam2=1, xi=-0.1)


def _wN(args):
    d, N, Ur = args
    return S.W(d, N=N, Ur=Ur, **BASE4)


def fig_error():
    name = "Fig_Error_Analysis"
    Ns = np.array([4, 6, 8, 10, 12, 16, 20, 24, 28, 32, 40, 48, 56, 64, 72, 80])
    ds = [0.3, 0.7, 0.9, 0.99]
    def compute():
        out = {"N": Ns}
        with Pool(4) as p:
            for pi, Ur in enumerate([1, -1]):
                for di, d in enumerate(ds):
                    ref = S.W(d, Ur=Ur, **BASE4)
                    w = np.array(p.map(_wN, [(d, int(N), Ur) for N in Ns]))
                    out[f"{pi}_{di}"] = np.abs(w - ref)
        return out
    D = cached(name, compute)
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.75))
    mk = ["o", "s", "^", "D"]
    for p, ax in enumerate(axs):
        ax.axhspan(1e-17, 1e-13, color="0.9", lw=0)
        ax.axhline(1e-6, color="0.4", lw=0.6, ls="--")
        for di in range(4):
            e = np.maximum(D[f"{p}_{di}"], 1e-17)
            ax.loglog(D["N"], e, color=(COL + ["#CC79A7"])[di], marker=mk[di], ms=3.5, mfc="none", lw=1.0)
        ax.set_ylim(1e-17, 1); ax.set_xlim(4, 80)
        ax.set_xticks([4, 8, 16, 32, 64]); ax.set_xticklabels(["4", "8", "16", "32", "64"])
        ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        ax.set_xlabel("$N$"); ax.set_ylabel(r"$E=|W(N)-W_{\mathrm{ref}}|$")
        ax.text(0.97, 0.96, "(a) $U_r=1$" if p == 0 else "(b) $U_r=-1$", transform=ax.transAxes, va="top", ha="right")
    h = [Line2D([], [], color=(COL + ["#CC79A7"])[i], marker=mk[i], mfc="none", ms=3.5) for i in range(4)]
    fig.legend(h, [rf"$\delta={d}$" for d in ds], loc="upper center", ncol=4, frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 0.9)); fig.savefig(os.path.join(HERE, name + ".pdf")); plt.close(fig)


def table_convergence():
    Ns = [4, 6, 8, 12, 16, 20, 24, 28, 32, 40, 48, 56, 64, 72]
    ds = [0.01, 0.2, 0.4, 0.6, 0.8, 0.9, 0.95, 0.99, 0.999]
    lines = []
    with Pool(4) as p:
        for Ur, lab in [(1, "(a) Co-directional motion ($U_r=1$)"), (-1, "(b) Counter-directional motion ($U_r=-1$)")]:
            refs = [S.W(d, Ur=Ur, **BASE4) for d in ds]
            vals = {N: p.map(_wN, [(d, N, Ur) for d in ds]) for N in Ns}
            lines.append(r"\midrule" + "\n" + rf"\multicolumn{{10}}{{@{{}}l}}{{{lab}}} \\" + "\n" + r"\midrule")
            done = [False]*len(ds)
            for N in Ns:
                row = []
                for i, d in enumerate(ds):
                    v = vals[N][i]
                    conv_here = all(abs(vals[M][i]-refs[i]) < 5e-7 for M in Ns if M >= N)
                    if done[i]:
                        row.append(r"$\cdots$")
                    else:
                        row.append(f"{v:.6f}")
                        if conv_here: done[i] = True
                if not all(r == r"$\cdots$" for r in row):
                    lines.append(f"{N} & " + " & ".join(row) + r" \\")
    with open(os.path.join(HERE, "table_convergence.tex"), "w") as f:
        f.write("% generated by figures/make_figures.py\n" + "\n".join(lines) + "\n")
    return refs


def table_darcy():
    """Two solid no-slip spheres (thin shells) in a dense medium vs the Darcy point-dipole estimate 1 -/+ 3 (b/h)^3."""
    kw = dict(a1=1/(1+1e-6), b2=1.0, a2=1/(1+1e-6), al1=1.0, al2=1.0, lam1=0, lam2=0, xi=0.0, gamma=0.0)
    rows = []
    for d in [0.3, 0.5, 0.7, 0.9]:
        est = 3*(d/2)**3
        r = [d]
        for Ur in [1, -1]:
            r += [S.W(d, Ur=Ur, al3=a3, **kw) for a3 in [1.0, 10.0, 100.0]] + [1 - Ur*est]
        rows.append(r)
    with open(os.path.join(HERE, "table_darcy.tex"), "w") as f:
        f.write("% generated by figures/make_figures.py\n")
        for r in rows:
            f.write(f"{r[0]:.1f} & " + " & ".join(f"{v:.4f}" for v in r[1:]) + r" \\" + "\n")
    return rows


ALL = dict(delta=fig_delta, alpha3=fig_alpha3, xi=fig_xi, core=fig_core, size=fig_size, lam=fig_lambda,
           eta=fig_eta, error=fig_error, table=table_convergence, darcy=table_darcy)

if __name__ == "__main__":
    for n in (sys.argv[1:] or ALL):
        print("->", n, flush=True); ALL[n]()
