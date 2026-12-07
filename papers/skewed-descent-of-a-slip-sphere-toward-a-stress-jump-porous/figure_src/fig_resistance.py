"""Figs. 4-8: resistance and rotation against the clearance for the parametric families P1-P5.
Curves: cubic splines in ln(eps) through the computed gaps (markers: computed values, every second point)."""
import numpy as np
from common import plt, FULL, style, panel_label, save_csv, savefig, MARKERS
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
    two_panel("fig8_rolling", fd, "chi", r"$\chi$ (drop, $\kappa=1$)", fsol, "chi", r"$\chi$ (slip solid)", None,
              logy=(False, False))


if __name__ == "__main__":
    main()
