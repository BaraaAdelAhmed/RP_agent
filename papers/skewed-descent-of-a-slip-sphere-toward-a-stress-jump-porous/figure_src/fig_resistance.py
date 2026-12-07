"""Figs. 4-8: resistance and rotation against the clearance for the parametric families P1-P5.
Curves: cubic splines in ln(eps) through the computed gaps (markers: computed values, every second point)."""
import numpy as np
from common import plt, FULL, style, panel_label, save_csv, savefig, MARKERS, plain_log_ticks
import derived

E = np.geomspace(derived.EPS_C, derived.EPS_0, 400)


def family(names, labels):
    return [(derived.Curves(n), l) for n, l in zip(names, labels)]


def plot_panel(ax, fam, what, ylabel, logy=True, mark=True):
    curves = {}
    for i, (c, lab) in enumerate(fam):
        y = {"fn": c.fn, "ft": c.ft, "chi": c.chi}[what](E)
        ax.plot(E, y, label=lab, **style(i))
        if mark:
            ys = {"fn": c.d['f_n'], "ft": c.d['f_t'], "chi": c.d['rolling']}[what]
            ax.plot(c.e[::2], ys[::2], ls="none", marker=MARKERS[i], ms=2.6, mfc="none", mew=0.6,
                    color=style(i)["color"])
        curves[lab] = y
    ax.set_xscale("log")
    if logy:
        ax.set_yscale("log")
        plain_log_ticks(ax)
    ax.set_xlabel(r"$\varepsilon$")
    ax.set_ylabel(ylabel)
    ax.set_xlim(E[0], E[-1])
    return curves


def two_panel(stem, fam_a, what_a, ylab_a, fam_b, what_b, ylab_b, title_legend, logy=(True, True),
              shared=True, title_b=None):
    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.55))
    ca = plot_panel(axs[0], fam_a, what_a, ylab_a, logy[0])
    cb = plot_panel(axs[1], fam_b, what_b, ylab_b, logy[1])
    panel_label(axs[0], "a"); panel_label(axs[1], "b")
    if shared:
        h, l = axs[0].get_legend_handles_labels()
        fig.legend(h, l, loc="upper center", ncol=len(l), title=title_legend, bbox_to_anchor=(0.5, 1.10))
    else:
        axs[0].legend(title=title_legend, loc="upper right")
        axs[1].legend(title=title_b, loc="upper right")
    fig.tight_layout(w_pad=2.0)
    savefig(fig, stem)
    save_csv(stem, "a", E, ca, yscale="log" if logy[0] else "linear", xname="eps")
    save_csv(stem, "b", E, cb, yscale="log" if logy[1] else "linear", xname="eps")


def fig8(fd, fsol):
    """(a, b) rolling ratio against the clearance; (c-e) rolling ratio at eps = 0.05 on the (alpha, sigma) plane"""
    import sweep
    fig = plt.figure(figsize=(FULL, 5.0))
    gs = fig.add_gridspec(2, 6, height_ratios=(1, 0.95), hspace=0.55, wspace=1.6)
    axa, axb = fig.add_subplot(gs[0, :3]), fig.add_subplot(gs[0, 3:])
    ca = plot_panel(axa, fd, "chi", r"$\chi$ (drop, $\kappa=1$)", logy=False)
    cb = plot_panel(axb, fsol, "chi", r"$\chi$ (slip solid)", logy=False)
    for ax in (axa, axb):
        ax.axhline(0, color="0.6", lw=0.5)
    h, l = axa.get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=len(l), bbox_to_anchor=(0.5, 0.995))
    panel_label(axa, "a"); panel_label(axb, "b")
    save_csv("fig8_rolling", "a", E, ca, xname="eps")
    save_csv("fig8_rolling", "b", E, cb, xname="eps")
    A, S = sweep.MAP_ALPHA, sweep.MAP_SIGMA
    names = {0.0: "bubble", 1.0: r"drop, $\kappa=1$", float('inf'): "slip solid"}
    vmax = 0.08
    for n, k in enumerate(sweep.MAP_KAPPA):
        ax = fig.add_subplot(gs[1, 2 * n:2 * n + 2])
        X = np.array([[sweep.load_one(sweep.pset(alpha=a, sigma=sg, kappa=k), sweep.MAP_EPS)['rolling'] for a in A]
                      for sg in S])
        im = ax.pcolormesh(np.arange(len(A) + 1), np.arange(len(S) + 1), X, cmap="RdBu_r", vmin=-vmax, vmax=vmax)
        for i in range(len(S)):
            for j in range(len(A)):
                ax.text(j + 0.5, i + 0.5, f"{100 * X[i, j]:.1f}", ha="center", va="center", fontsize=6,
                        color="white" if abs(X[i, j]) > 0.55 * vmax else "black")
        ax.set_xticks(np.arange(len(A)) + 0.5); ax.set_xticklabels([f"{a:g}" for a in A])
        ax.set_yticks(np.arange(len(S)) + 0.5); ax.set_yticklabels([f"{v:g}" for v in S])
        ax.set_xlabel(r"$\alpha$")
        if n == 0:
            ax.set_ylabel(r"$\sigma$")
        ax.set_title(names[k], fontsize=8.5)
        ax.tick_params(top=False, right=False)
        panel_label(ax, "cde"[n])
        save_csv("fig8_rolling", "cde"[n], np.array(A), {f"sigma={v:g}": X[i] for i, v in enumerate(S)},
                 xname="alpha")
    cax = fig.add_axes([0.92, 0.08, 0.012, 0.33])
    fig.colorbar(im, cax=cax, label=r"$100\,\chi$ at $\varepsilon=0.05$").ax.set_yticks([-0.08, -0.04, 0, 0.04, 0.08],
                                                                                    labels=["-8", "-4", "0", "4", "8"])
    savefig(fig, "fig8_rolling")


def main():
    A = [1.0, 3.0, 10.0, 30.0, float('inf')]
    fa = family([f"alpha={a}" for a in A], [r"$\alpha=%s$" % ("\\infty" if np.isinf(a) else f"{a:g}") for a in A])
    two_panel("fig4_permeability", fa, "fn", r"$f_n$", fa, "ft", r"$f_t$", None)

    K = [0.0, 0.1, 1.0, 10.0, float('inf')]
    nk = ["kappa=0.0", "kappa=0.1", "alpha=10.0", "kappa=10.0", "kappa=inf"]
    fk = family(nk, [r"$\kappa=%s$" % ("\\infty" if np.isinf(k) else f"{k:g}") for k in K])
    two_panel("fig5_viscosity", fk, "fn", r"$f_n$", fk, "ft", r"$f_t$", None)

    S = [-0.9, -0.5, 0.0, 0.5, 0.9]
    fs = family([f"alpha=3,sigma={s}" for s in S], [r"$\sigma=%g$" % s for s in S])
    two_panel("fig6_stressjump", fs, "ft", r"$f_t$", fs, "chi", r"$\chi$", None, logy=(True, False))

    B = ["beta=0.1", "beta=1.0", "alpha=10.0", "beta=inf"]
    fb = family(B, [r"$\beta^*=0.1$", r"$\beta^*=1$", r"$\beta^*=10$", r"$\beta^*=\infty$"])
    H = ["eta=0.25", "eta=0.5", "alpha=10.0", "eta=2.0", "eta=4.0"]
    fh = family(H, [r"$\eta=0.25$", r"$\eta=0.5$", r"$\eta=1$", r"$\eta=2$", r"$\eta=4$"])
    two_panel("fig7_slip_eta", fb, "ft", r"$f_t$", fh, "fn", r"$f_n$", None, shared=False)

    fd = family([f"alpha={a}" for a in A], [r"$\alpha=%s$" % ("\\infty" if np.isinf(a) else f"{a:g}") for a in A])
    fsol = family([f"solid,alpha={a}" for a in A],
                  [r"$\alpha=%s$" % ("\\infty" if np.isinf(a) else f"{a:g}") for a in A])
    fig8(fd, fsol)


if __name__ == "__main__":
    main()
