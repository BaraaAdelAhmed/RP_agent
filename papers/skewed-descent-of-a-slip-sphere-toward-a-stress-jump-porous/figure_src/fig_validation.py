"""Figs. 2-3: validation and convergence (data cached by code/validation.py; no new solves).
Fig. 2 (a) normal resistance of a slip solid (beta*=5, sigma=0.1) against delta=a/h: present methods I and II
(lines and filled markers) and the values tabulated by Faltas et al. (2021) (open markers);
(b) excess of method II over the tabulated values, in per cent.
Fig. 3 (a) convergence of f_n and f_t with truncation N (method II, default bed) at four gaps;
(b) relative difference between methods I and II at the finest common truncation."""
import numpy as np
from common import plt, FULL, style, panel_label, save_csv, savefig, MARKERS, COLORS
import validation as V
import benchmarks as B

FINF = 0.875  # unbounded slip solid, beta*=5


def one(**m):
    r = V.results(**m)
    assert len(r) == 1, (m, len(r))
    return r[0]


def fig2():
    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.6))
    sel = [((0.5, 1.0), r"$\eta=0.5,\ \alpha=1$"), ((0.5, 10.0), r"$\eta=0.5,\ \alpha=10$"),
           ((0.5, 100.0), r"$\eta=0.5,\ \alpha=100$"), ((0.5, None), r"rigid wall"),
           ((0.9, 10.0), r"$\eta=0.9,\ \alpha=10$")]
    ca, cb, cpts = {}, {}, {}
    for i, ((eta, a), lab) in enumerate(sel):
        row = B.FALTAS2021_TABLE2[(eta, a)]
        d = np.array(sorted(row))
        alpha = 10.0 if a is None else a
        kw = dict(table=3, src="T2", eta=eta, alpha=alpha, wall=("noslip" if a is None else None))
        I = np.array([one(method="I", h=1 / x, **kw)['f_n'] / FINF for x in d])
        kwd = dict(kw, table="fig2"); kwd.pop("src")
        dd = np.round(np.linspace(0.1, 0.9, 33), 4)
        IId = np.array([one(method="II", delta=float(x), **kwd)['f_n'] / FINF for x in dd])
        II = np.array([one(method="II", h=1 / x, **kw)['f_n'] / FINF for x in d])
        pub = np.array([row[x] for x in d])
        st = style(i)
        axs[0].plot(dd, IId, label=lab, **st)
        axs[0].plot(d, I, ls="none", marker=MARKERS[i], ms=3.2, color=st["color"])
        axs[0].plot(d, pub, ls="none", marker=MARKERS[i], ms=6.0, mfc="none", mew=0.7, color=st["color"])
        axs[1].plot(d, 100 * (II / pub - 1), marker=MARKERS[i], ms=3.2, **st)
        ca[lab + " (II)"] = IId; cpts[lab + " (I)"] = I; cpts[lab + " (2021)"] = pub
        cb[lab] = 100 * (II / pub - 1)
    axs[0].set_xlabel(r"$\delta=a/h$"); axs[0].set_ylabel(r"$W_t=f_n/f_\infty$")
    axs[1].set_xlabel(r"$\delta=a/h$"); axs[1].set_ylabel(r"$100\,(W_t/W_t^{2021}-1)$")
    axs[1].axhline(0, color="0.5", lw=0.5)
    panel_label(axs[0], "a"); panel_label(axs[1], "b")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=len(l), bbox_to_anchor=(0.5, 1.08))
    fig.tight_layout(w_pad=2.0)
    savefig(fig, "fig2_validation")
    save_csv("fig2_validation", "a", dd, ca, xscale="linear", xname="delta")
    save_csv("fig2_validation", "apts", d, cpts, xscale="linear", xname="delta")
    save_csv("fig2_validation", "b", d, cb, xscale="linear", xname="delta")


def fig3():
    fig, axs = plt.subplots(1, 3, figsize=(FULL, 2.5))
    ca = {}
    NL = [16, 24, 32, 40, 48]
    for i, e in enumerate((0.03, 0.1, 1.0)):
        for k, ls, nm in ((float('inf'), "-", "solid"), (0.0, "--", "bubble")):
            kw = dict(table="conv", kappa=k, h=1 + e)
            ref = one(N=56, **kw)
            for q in ("f_n",):
                err = np.maximum([abs(one(N=N, **kw)[q] / ref[q] - 1) for N in NL], 1e-16)
                axs[0].plot(NL, err, marker=MARKERS[i], ms=3.2, color=COLORS[i], ls=ls,
                            mfc=(None if k else "none"), label=(r"$\varepsilon=%g$" % e) if k else None)
                ca[f"eps={e} {nm} {q}"] = err
    axs[0].set_yscale("log"); axs[0].set_xlabel(r"$N$")
    axs[0].set_ylabel(r"$|f_n(N)/f_n(56)-1|$"); axs[0].set_xticks(NL)
    axs[0].legend(loc="lower left", bbox_to_anchor=(0.2, 0.1), frameon=False)
    Ns = NL
    # (b) method I vs II across the three particles at the finest common N
    cb = {}
    for i, (k, lab) in enumerate(((0.0, "bubble"), (1.0, r"drop $\kappa=1$"), (float('inf'), "solid"))):
        es, dn, dt = [], [], []
        for e in (0.1, 1.0, 3.0):
            m = dict(table=5, kappa=k, beta=10.0, h=1 + e)
            a, b = one(method="I", N=32, **m), one(method="II", N=48, **m)
            es.append(e); dn.append(abs(a['f_n'] / b['f_n'] - 1)); dt.append(abs(a['f_t'] / b['f_t'] - 1))
        dn, dt = np.maximum(dn, 1e-16), np.maximum(dt, 1e-16)
        axs[1].plot(es, dn, marker=MARKERS[i], ms=3.2, color=COLORS[i], ls="-", label=lab)
        axs[1].plot(es, dt, marker=MARKERS[i], ms=3.2, color=COLORS[i], ls="--", mfc="none")
        cb[lab + " f_n"] = dn; cb[lab + " f_t"] = dt
    axs[1].set_xscale("log"); axs[1].set_yscale("log"); axs[1].set_xlabel(r"$\varepsilon$")
    axs[1].set_ylabel(r"$|f^{\rm I}/f^{\rm II}-1|$")
    axs[1].legend(loc="upper right")
    # (c) full solution against the independent first-reflection estimate (reference drop)
    import json, pathlib
    FR = json.loads((pathlib.Path(__file__).resolve().parents[1] / "data" / "first_reflection.json").read_text())
    cc = {}
    for i, (k, lab) in enumerate((("alpha=1.0", r"$\alpha=1$"), ("alpha=10.0", r"$\alpha=10$"), ("alpha=inf", "wall"))):
        v = FR[k]; hh = 1 + np.array(v["eps"])
        for q, ls, mfc in (("fn", "-", None), ("ft", "--", "none")):
            r = np.abs(np.array(v[q + "_fr"]) / np.array(v[q]) - 1)
            axs[2].plot(hh, r, color=COLORS[i], ls=ls, marker=MARKERS[i], ms=2.6, mfc=mfc,
                        label=lab if q == "fn" else None)
            cc[f"{k} {q}"] = r
    hg = np.array([4.0, 11.0])
    axs[2].plot(hg, 0.012 * hg ** -3.0, color="0.4", lw=0.8, ls=":")
    axs[2].text(4.2, 0.012 * 4.2 ** -3 * 0.22, r"$\propto h^{-3}$", fontsize=7.5, color="0.3")
    axs[2].set_xscale("log"); axs[2].set_yscale("log"); axs[2].set_xlabel(r"$h/a$")
    axs[2].set_ylabel(r"$|f^{(1)}/f-1|$")
    axs[2].legend(loc="upper right", frameon=False)
    from matplotlib.ticker import FixedLocator, NullFormatter, FixedFormatter
    axs[2].xaxis.set_major_locator(FixedLocator([1, 2, 5, 10]))
    axs[2].xaxis.set_major_formatter(FixedFormatter(["1", "2", "5", "10"]))
    axs[2].xaxis.set_minor_formatter(NullFormatter())
    panel_label(axs[0], "a"); panel_label(axs[1], "b"); panel_label(axs[2], "c")
    fig.tight_layout(w_pad=1.2)
    savefig(fig, "fig3_convergence")
    save_csv("fig3_convergence", "c", 1 + np.array(FR["alpha=10.0"]["eps"]), cc, yscale="log", xname="h")
    save_csv("fig3_convergence", "a", np.array(Ns), ca, xscale="linear", yscale="log", xname="N")
    save_csv("fig3_convergence", "b", np.array(es), cb, yscale="log", xname="eps")


if __name__ == "__main__":
    fig2(); fig3()
