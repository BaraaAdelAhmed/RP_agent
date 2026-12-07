"""Fig. 13: effective-gap collapse (data/effective_gap.json); Fig. 14: dissipation budget and small-slip identity
(data/creative.json)."""
import json
import numpy as np
from common import plt, FULL, style, panel_label, save_csv, savefig, MARKERS, COLORS, HERE, plain_log_ticks
import derived

EG = json.loads((HERE.parent / "data" / "effective_gap.json").read_text())


def fig13():
    cn = EG["c_n"]
    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.7))
    ax = axs[0]
    E = np.geomspace(derived.EPS_C, derived.EPS_0, 300)
    cur = {}
    for pre, wall, mk, lab in (("alpha=", "alpha=inf", "-", "drop"), ("solid,alpha=", "solid,alpha=inf", "--", "solid")):
        w = derived.Curves(wall)
        ax.plot(E, w.fn(E), color="k", ls=mk, lw=1.0, label=f"{lab}, wall")
        for i, a in enumerate((1.0, 3.0, 10.0, 30.0)):
            c = derived.Curves(f"{pre}{a}")
            e = c.e[c.e <= 1.0]
            ax.plot(e + cn / a, c.d['f_n'][c.e <= 1.0], ls="none", marker=MARKERS[i], ms=3.3, color=COLORS[i],
                    mfc=("none" if lab == "solid" else None), mew=0.7,
                    label=(r"$\alpha=%g$" % a) if lab == "drop" else None)
        cur[f"{lab} wall"] = w.fn(E)
    ax.set_xscale("log"); ax.set_yscale("log"); plain_log_ticks(ax)
    ax.set_xlabel(r"$\varepsilon_{\mathrm{eff}} = \varepsilon + c_n/\alpha$"); ax.set_ylabel(r"$f_n$")
    ax.set_xlim(0.03, 10)
    ax.legend(loc="upper right", fontsize=7, ncol=2)
    save_csv("fig13_effective_gap", "a", E, cur, xname="eps")
    ax = axs[1]
    cb = {}
    for key, mk, lab in (("sigma", "o", r"$\sigma$ family ($\alpha=3$)"), ("eta", "s", r"$\eta$ family ($\alpha=10$)")):
        rows = list(EG[key].values())
        x = np.array([r["ls_alpha"] for r in rows])
        for q, col, ql in (("fn", COLORS[0], r"$c_n$"), ("ft", COLORS[1], r"$c_t$")):
            y = np.array([r[q]["mean"] for r in rows])
            lo = y - np.array([r[q]["min"] for r in rows]); hi = np.array([r[q]["max"] for r in rows]) - y
            ax.errorbar(x, y, yerr=[lo, hi], ls="none", marker=mk, ms=3.6, color=col, mfc=("none" if q == "ft" else col),
                        capsize=1.5, elinewidth=0.6, label=f"{ql}, {lab}")
            cb[f"{key} {q}"] = y
        cb[f"{key} ls_alpha"] = x
    g = np.geomspace(0.04, 12, 50)
    ax.plot(g, g, color="0.5", lw=0.7, label=r"$c = \alpha\ell_s$")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"$\alpha\ell_s = \eta^2/(1+\sigma\eta)$"); ax.set_ylabel(r"shift $c = \alpha(\varepsilon_{\mathrm{eff}}-\varepsilon)$")
    ax.legend(loc="upper left", fontsize=6.5)
    panel_label(axs[0], "a"); panel_label(axs[1], "b")
    fig.tight_layout(w_pad=2.0)
    savefig(fig, "fig13_effective_gap")
    n = max(len(v) for v in cb.values())
    save_csv("fig13_effective_gap", "b", np.arange(n), {k: np.pad(np.asarray(v, float), (0, n - len(v)),
                                                                  constant_values=np.nan) for k, v in cb.items()},
             xscale="linear", yscale="log", xname="index")


def fig14():
    """(a, b) shares of the dissipation for the reference drop over the reference bed (normal, tangential);
    (c) share absorbed by the bed for alpha = 1 and 10; (d) small-slip identity: relative error of
    f(inf) - I/(6 pi beta*) against the full solution at beta* = 10. Markers: computed clearances; lines: PCHIP
    in ln(eps)."""
    from scipy.interpolate import PchipInterpolator
    f = HERE.parent / "data" / "creative.json"
    if not f.exists():
        print("data/creative.json missing: run code/creative.py"); return
    C = json.loads(f.read_text())
    B = C["budget"]
    eps = np.array(sorted(float(e) for e in B["default"]))
    EF = np.geomspace(eps[0], eps[-1], 300)
    interp = lambda y: PchipInterpolator(np.log(eps), y)(np.log(EF))
    get = lambda case, mode, k: np.array([B[case][str(e) if str(e) in B[case] else f"{e:g}"][mode][k] for e in eps])
    keys = [("D_ext", "outer liquid"), ("D_int", "drop interior"), ("D_slip", "interfacial slip"), ("D_bed", "bed")]
    fig, axs = plt.subplots(2, 2, figsize=(FULL, 4.9))
    for ax, mode, pl in ((axs[0, 0], "normal", "a"), (axs[0, 1], "tangential", "b")):
        tot = get("default", mode, "D_tot")
        base = np.zeros_like(EF)
        cur = {}
        for i, (k, lab) in enumerate(keys):
            sh = interp(get("default", mode, k) / tot)
            ax.fill_between(EF, base, base + sh, color=COLORS[i], alpha=0.55, lw=0, label=lab)
            base = base + sh
            cur[lab] = sh
        ax.set_xscale("log"); ax.set_xlim(EF[0], EF[-1]); ax.set_ylim(0, 1)
        ax.set_xlabel(r"$\varepsilon$"); ax.set_ylabel(f"share of dissipation ({mode})")
        panel_label(ax, pl)
        save_csv("fig14_dissipation", pl, EF, cur, xname="eps")
    axs[0, 0].legend(loc="upper right", fontsize=7)
    ax = axs[1, 0]
    cur = {}
    for i, (case, lab) in enumerate((("alpha=1", r"$\alpha=1$"), ("default", r"$\alpha=10$"))):
        for mode, ls in (("normal", "-"), ("tangential", "--")):
            y = get(case, mode, "D_bed") / get(case, mode, "D_tot")
            ax.plot(EF, interp(y), color=COLORS[i], ls=ls, label=f"{lab}, {mode}")
            ax.plot(eps, y, ls="none", marker=MARKERS[i], ms=3, color=COLORS[i], mfc=("none" if ls == "--" else None))
            cur[f"{lab} {mode}"] = interp(y)
    ax.set_xscale("log"); ax.set_xlabel(r"$\varepsilon$"); ax.set_ylabel(r"$D_{\mathrm{bed}}/D$")
    ax.legend(loc="upper right", fontsize=7)
    panel_label(ax, "c")
    save_csv("fig14_dissipation", "c", EF, cur, xname="eps")
    ax = axs[1, 1]
    S = C["slip"]
    cur = {}
    for i, mode in enumerate(("normal", "tangential")):
        f0 = np.array([S[str(e)][mode]["f"] for e in eps]); I = np.array([S[str(e)][mode]["I_tt"] for e in eps])
        f10 = get("default", mode, "f")
        est = f0 - I / (6 * np.pi * 10.0)
        err = np.abs(est / f10 - 1)
        ax.plot(EF, np.exp(interp(np.log(err))), **style(i), label=mode)
        ax.plot(eps, err, ls="none", marker=MARKERS[i], ms=3, color=COLORS[i])
        cur[mode] = np.exp(interp(np.log(err)))
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel(r"$\varepsilon$")
    ax.set_ylabel(r"$|f_{\mathrm{est}}/f - 1|$ at $\beta^*=10$")
    ax.legend(loc="upper right", fontsize=7)
    panel_label(ax, "d")
    save_csv("fig14_dissipation", "d", EF, cur, yscale="log", xname="eps")
    fig.tight_layout(w_pad=2.0, h_pad=1.5)
    savefig(fig, "fig14_dissipation")


if __name__ == "__main__":
    fig13()
    fig14()
