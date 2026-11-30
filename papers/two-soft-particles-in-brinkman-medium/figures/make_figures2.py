"""Second-draft figures: regime map of the interaction, Darcy-dipole asymptote overlay, Kozeny-Carman sensitivity.
Run from the project folder:  python3 figures/make_figures2.py [regime asym kc]
"""
import os, sys
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
import soft_pair as S
import make_figures as M
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE, DATA = M.HERE, M.DATA
COL, LS = M.COL, M.LS
THIN = 1/(1+1e-6)


def _w(args):
    d, kw = args
    try:
        return S.W(d, **kw)
    except Exception:
        return np.nan


def pmap(jobs):
    with Pool(4) as p:
        return np.array(p.map(_w, jobs, chunksize=4))


def regime():
    """1 - W (co-directional, delta=0.6, equal particles, sigma=2, xi=0, lambda=1) in the (alpha_s, alpha_3) plane."""
    name = "Fig_Regime_Map"
    f = os.path.join(DATA, name + ".npz")
    a_s = np.logspace(-1, 2, 31); a3 = np.logspace(-1, 2, 31)
    if not os.path.exists(f):
        jobs = [(0.6, dict(a1=0.5, b2=1.0, a2=0.5, al1=s, al2=s, al3=t, lam1=1, lam2=1, xi=0.0, Ur=1))
                for t in a3 for s in a_s]
        W = pmap(jobs).reshape(len(a3), len(a_s))
        # solid spheres reference (thin shells, no slip) at the same delta
        jobs = [(0.6, dict(a1=THIN, b2=1.0, a2=THIN, al1=1.0, al2=1.0, al3=t, lam1=0, lam2=0, xi=0.0, Ur=1, gamma=0.0))
                for t in a3]
        Ws = pmap(jobs)
        np.savez(f, a_s=a_s, a3=a3, W=W, Ws=Ws)
    D = np.load(f)
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.0), gridspec_kw=dict(width_ratios=[1.25, 1]))
    ax = axs[0]
    X, Y = np.meshgrid(D["a_s"], D["a3"])
    lev = [0.003, 0.01, 0.03, 0.06, 0.1, 0.15, 0.2, 0.25]
    I = np.clip(1 - D["W"], 1e-4, None)
    cs = ax.contourf(X, Y, I, levels=[1e-4] + lev + [0.4], cmap="Blues", norm=matplotlib.colors.LogNorm(1e-3, 0.4))
    cl = ax.contour(X, Y, I, levels=lev, colors="k", linewidths=0.5)
    ax.clabel(cl, fmt=lambda v: f"{v:g}", fontsize=7)
    # matched media: K_s = K_3  <=>  alpha_s/sqrt(phi_s) = alpha_3/sqrt(phi_3) with KC closure -> alpha_s = alpha_3
    ax.plot([0.1, 100], [0.1, 100], color=COL[1], lw=1.2, ls="--")
    ax.text(0.5, 0.75, "matched media", color=COL[1], fontsize=7.5, rotation=33, ha="left",
            bbox=dict(fc="w", ec="none", alpha=0.7, pad=0.5))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"shell screening $\alpha_1=\alpha_2$"); ax.set_ylabel(r"matrix screening $\alpha_3$")
    ax.text(0.0, 1.02, r"(a) interaction strength $1-W$, soft pair", transform=ax.transAxes, va="bottom")
    ax.text(0.13, 30, "shells more permeable than matrix:\ndecoupled", fontsize=7.5,
            bbox=dict(fc="w", ec="none", alpha=0.7, pad=0.5))
    ax.text(1.2, 0.13, "dense shells: solid-like coupling", fontsize=7.5, color="w")
    ax = axs[1]
    ax.semilogx(D["a3"], 1 - D["Ws"], color="k", lw=1.8, label="solid spheres")
    for j, s in enumerate([0.1, 1.0, 10.0, 100.0]):
        i = np.argmin(abs(D["a_s"] - s))
        ax.semilogx(D["a3"], 1 - D["W"][:, i], color=(COL + ["#CC79A7"])[j], ls="--" if s == 100 else "-",
                    label=rf"soft, $\alpha_1=\alpha_2={s:g}$")
    ax.axhline(3*(0.6/2)**3, color="0.4", ls=":", lw=1.0)
    ax.text(0.12, 3*(0.3)**3 + 0.006, r"Darcy dipole $3(b/h)^3$", fontsize=7.5, color="0.3")
    ax.set_xlabel(r"$\alpha_3$"); ax.set_ylabel(r"$1-W$")
    ax.text(0.0, 1.02, "(b) solid vs soft pairs", transform=ax.transAxes, va="bottom")
    ax.legend(fontsize=7, frameon=False, loc="upper right")
    ax.set_xlim(0.1, 100); ax.set_ylim(0, None)
    fig.tight_layout(); fig.savefig(os.path.join(HERE, name + ".pdf")); plt.close(fig)


def asym():
    """W vs alpha_3 for solid and soft pairs with the Darcy point-dipole asymptote, co and counter, delta = 0.5, 0.8."""
    name = "Fig_Darcy_Asymptote"
    f = os.path.join(DATA, name + ".npz")
    x = np.logspace(-1, 2.5, 150)
    if not os.path.exists(f):
        out = {"x": x}
        for p, Ur in enumerate([1, -1]):
            for di, d in enumerate([0.5, 0.8]):
                out[f"solid_{p}_{di}"] = pmap([(d, dict(a1=THIN, b2=1.0, a2=THIN, al1=1.0, al2=1.0, al3=t, lam1=0, lam2=0,
                                                         xi=0.0, Ur=Ur, gamma=0.0)) for t in x])
                out[f"soft_{p}_{di}"] = pmap([(d, dict(a1=0.5, b2=1.0, a2=0.5, al1=2.0, al2=2.0, al3=t, lam1=1, lam2=1,
                                                        xi=0.0, Ur=Ur)) for t in x])
        np.savez(f, **out)
    D = np.load(f)
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.75))
    for p, ax in enumerate(axs):
        Ur = 1 if p == 0 else -1
        for di, d in enumerate([0.5, 0.8]):
            ax.semilogx(D["x"], D[f"solid_{p}_{di}"], color=COL[di], ls="-")
            ax.semilogx(D["x"], D[f"soft_{p}_{di}"], color=COL[di], ls="--")
            ax.axhline(1 - 3*Ur*(d/2)**3, color=COL[di], ls=":", lw=0.9)
        ax.axhline(1, color="0.6", lw=0.5)
        ax.set_xlabel(r"$\alpha_3$"); ax.set_ylabel("$W$"); ax.set_xlim(D["x"][0], D["x"][-1])
        ax.text(0.0, 1.02, "(a) $U_r=1$" if p == 0 else "(b) $U_r=-1$", transform=ax.transAxes, va="bottom")
    h = [Line2D([], [], color=COL[0]), Line2D([], [], color=COL[1]), Line2D([], [], color="k"),
         Line2D([], [], color="k", ls="--"), Line2D([], [], color="k", ls=":")]
    fig.legend(h, [r"$\delta=0.5$", r"$\delta=0.8$", "solid spheres", r"soft ($\alpha_1=\alpha_2=2$)",
                   r"Darcy dipole $1-3U_r(\delta/2)^3$"], loc="upper center", ncol=5, frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 0.88)); fig.savefig(os.path.join(HERE, name + ".pdf")); plt.close(fig)


def kc():
    """Sensitivity of W to the Kozeny-Carman constant (gamma = 0.05 used in the paper vs 0.005 and 0.0)."""
    cases = [("delta fig", 0.9, dict(a1=0.5, b2=2.0, a2=1.0, al1=1, al2=5, al3=5, lam1=1, lam2=1, xi=-0.3, Ur=1)),
             ("alpha3 fig", 0.9, dict(a1=0.5, b2=1.0, a2=0.5, al1=5, al2=5, al3=20, lam1=1, lam2=1, xi=0.3, Ur=-1)),
             ("xi fig", 0.6, dict(a1=0.5, b2=2.0, a2=1.0, al1=20, al2=5, al3=5, lam1=1, lam2=1, xi=0.6, Ur=1)),
             ("core fig", 0.8, dict(a1=0.75, b2=1.0, a2=0.5, al1=2, al2=5, al3=5, lam1=1, lam2=1, xi=0.5, Ur=-1))]
    lines = []
    for lab, d, kw in cases:
        vals = []
        for g in [0.05, 0.005, 0.0]:
            k = dict(kw); k["gamma"] = g
            vals.append(S.W(d, **k))
        lines.append(f"{lab:12s} gamma=0.05: {vals[0]:.4f}  0.005: {vals[1]:.4f}  0: {vals[2]:.4f}  "
                     f"max rel. change {max(abs(v-vals[0]) for v in vals)/vals[0]*100:.1f}%")
    out = "\n".join(lines)
    print(out)
    open(os.path.join(HERE, "..", "notes", "checks", "check_kc_sensitivity_output.txt"), "w").write(out + "\n")


if __name__ == "__main__":
    for n in (sys.argv[1:] or ["kc", "asym", "regime"]):
        print("->", n, flush=True); dict(regime=regime, asym=asym, kc=kc)[n]()
