"""Figures D1 (deposition over the heater array) and S1 (design and sorting map for a 100 um array)."""
from common import *
from multiprocessing import Pool
import solver
from params import KA_TRAP, KA_DESIGN, KN_SET
from rp_agent.numbers import record

D1_KAPPA = (0.5, 5.7, 1000.0)
Z0 = 2.5
X0 = np.linspace(-np.pi, np.pi, 241)[:-1]
GSET = np.round(np.linspace(0.0, 1.0, 21), 10)


def land(args):
    kap, G, x0 = args
    M = mobility(KA_DESIGN, kap, 0.03, tag="T")
    sol = M.trajectory(x0, Z0, G=G, tmax=600.0)
    if sol.status == 1:                                     # reached contact
        return np.mod(sol.y[0][-1] + np.pi, 2 * np.pi) - np.pi
    return np.nan                                           # still aloft (trapped) at the end


if __name__ == "__main__":
    # ------------------------------------------------------------ D1
    jobs = [(kap, G, x0) for kap in D1_KAPPA for G in GSET for x0 in X0]
    with Pool(4) as p:
        Xl = np.array(p.map(land, jobs, chunksize=8)).reshape(len(D1_KAPPA), len(GSET), len(X0))
    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.6))
    ig = int(np.where(GSET == 0.1)[0][0])
    curves_a, curves_b = {}, {}
    for i, kap in enumerate(D1_KAPPA):
        st = style(KAPPA_STYLE[kap])
        axs[0].plot(X0, Xl[i, ig], marker=MARKERS[KAPPA_STYLE[kap]], ms=1.6, lw=0, color=st["color"],
                    label=kappa_label(kap))
        curves_a[f"kappa={kap:g}"] = Xl[i, ig]
        hot = np.mean(np.sin(Xl[i]) > 0, axis=1)
        cold = np.mean(np.sin(Xl[i]) < 0, axis=1)
        aloft = np.mean(np.isnan(Xl[i]), axis=1)            # still aloft at the end: held in a focus or at a hot-line node
        mk = MARKERS[KAPPA_STYLE[kap]]
        axs[1].plot(GSET, hot, color=st["color"], lw=1.1, marker=mk, ms=2.5, markevery=2, label=kappa_label(kap))
        axs[1].plot(GSET, aloft, color=st["color"], lw=0.9, ls="--", marker=mk, ms=2.5, markevery=2, mfc="white")
        curves_b[f"hot kappa={kap:g}"] = hot
        curves_b[f"aloft kappa={kap:g}"] = aloft
        name = {0.5: "Low", 5.7: "PSL", 1000.0: "Alumina"}[kap]
        for G, tag in ((0.3, "Three"), (0.8, "Eight"), (0.5, "Five")):
            j = int(np.argmin(abs(GSET - G)))
            record(f"Hot{name}{tag}", 100 * hot[j], fmt="{:.0f}", desc=f"% of {name} released at kh = 2.5 landing on hot halves, G = {G}")
            record(f"Aloft{name}{tag}", 100 * aloft[j], fmt="{:.0f}", desc=f"% of {name} released at kh = 2.5 held aloft, G = {G}")
    axs[0].set_xlim(-np.pi, np.pi); axs[0].set_ylim(-np.pi, np.pi)
    for ax in axs[:1]:
        ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
        ax.set_xticklabels([r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
        ax.set_yticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
        ax.set_yticklabels([r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
    axs[0].axhspan(0, np.pi, color="#D55E00", alpha=0.07, lw=0)
    axs[0].set_xlabel(r"release phase $kx_0$"); axs[0].set_ylabel(r"landing phase $kx_\ell$")
    axs[1].set_xlabel(r"settling ratio $G$"); axs[1].set_ylabel("fraction of released particles")
    axs[1].set_xlim(0, 1); axs[1].set_ylim(-0.02, 1.02)
    panel_label(axs[0], "a"); panel_label(axs[1], "b")
    h, l = axs[1].get_legend_handles_labels()
    from matplotlib.lines import Line2D
    h += [Line2D([], [], color="0.3", lw=1.1), Line2D([], [], color="0.3", lw=0.9, ls="--")]
    l += ["landed on hot halves", "held aloft"]
    fig.legend(h, l, loc="upper center", ncol=5, bbox_to_anchor=(0.5, 1.08))
    save_csv("d1_deposition", "a", X0, curves_a, xscale="linear", xname="kx0")
    save_csv("d1_deposition", "b", GSET, curves_b, xscale="linear", xname="G")
    savefig(fig, "d1_deposition")

    # ------------------------------------------------------------ S1: design map for a 100 um array in air
    T0, mu, rho_g, g, ell, Lam = 300.0, 1.85e-5, 1.177, 9.81, 0.068e-6, 100e-6
    nu, k = mu / rho_g, 2 * np.pi / Lam
    C = solver.COEF
    mats = {"PSL": (5.7, 1050.0), "silica": (53.0, 2200.0)}
    a = np.geomspace(ell / 0.1, ell / 0.01, 300)         # Kn from 0.1 to 0.01
    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.7), sharey=True)
    curves = {}
    for j, (name, (kap, rp)) in enumerate(mats.items()):
        tabs = {"Gc": [], "Gl": [], "s": []}
        for Kn in KN_SET:
            gc, gl, sg = [], [], []
            for ka in KA_TRAP:
                M = mobility(ka, kap, Kn, tag="T")
                Zs = M.centre()
                gc.append(M.Gc() if np.isfinite(Zs) else np.nan)
                gl.append(M.Glev(gap_min=max(0.03, Kn))[0])
                sg.append(M.dZ("fz", Zs) / M("fz", Zs) - M.dZ("m", Zs) / M("m", Zs) if np.isfinite(Zs) else np.nan)
            tabs["Gc"].append(gc); tabs["Gl"].append(gl); tabs["s"].append(sg)
        ka_a, Kn_a = k * a, ell / a

        def interp(tab, ka_a=ka_a, Kn_a=Kn_a):
            # cubic spline in ln ka at each Kn, then the quadratic through the three Kn values in ln Kn
            vals = np.array([spline_log(KA_TRAP, np.array(t), ka_a) for t in tab])
            L, Lg = np.log(Kn_a), np.log(np.array(KN_SET))
            out = np.zeros_like(L)
            for i in range(3):
                li = np.prod([(L - Lg[j2]) / (Lg[i] - Lg[j2]) for j2 in range(3) if j2 != i], axis=0)
                out += li * vals[i]
            return out

        Gc_a, Gl_a, s_a = interp(tabs["Gc"]), interp(tabs["Gl"]), interp(tabs["s"])
        lam = C["Cm"] * Kn_a
        vs = 2 * (rp - rho_g) * g * a**2 * (1 + 3 * lam) / (9 * mu * (1 + 2 * lam))
        A1 = vs * T0 / (C["Cs"] * nu * k)                  # A at which G = 1
        Gl_a = np.maximum(Gl_a, Gc_a)                       # G_l >= G_c by definition; removes interpolation crossings
        Ac, Al = A1 / Gc_a, A1 / Gl_a
        ax = axs[j]
        top, bot = 30.0, 1e-3
        ax.fill_between(a * 1e6, Ac, top, color="#E69F00", alpha=0.25, lw=0)
        ax.fill_between(a * 1e6, Al, Ac, color="#56B4E9", alpha=0.3, lw=0)
        ax.fill_between(a * 1e6, bot, Al, color="0.85", lw=0)
        ax.plot(a * 1e6, Ac, color="k", lw=1.0)
        ax.plot(a * 1e6, Al, color="k", lw=1.0, ls="--")
        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlim(a[0] * 1e6, a[-1] * 1e6); ax.set_ylim(bot, top)
        ax.xaxis.set_major_locator(matplotlib.ticker.FixedLocator([1, 2, 5]))
        ax.xaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter("%g"))
        ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        ax.set_xlabel(r"radius $a$ ($\mu$m)")
        panel_label(ax, "ab"[j])
        ax.text(0.04, 0.9, name, transform=ax.transAxes, fontsize=8.5)
        im = int(0.35 * len(a))
        if Al[im] < Ac[im] / 1.5:
            ax.text(a[im] * 1e6, np.sqrt(Ac[im] * Al[im]), "levitated", fontsize=8, va="center")
        curves[f"A_c {name}"] = Ac
        curves[f"A_l {name}"] = Al
        curves[f"trace sign {name}"] = np.sign(s_a)
        for ar, tag in ((1.0, "One"), (2.5, "TwoHalf"), (5.0, "Five")):
            record(f"Acrit{name.capitalize()}{tag}", np.interp(ar * 1e-6, a, Ac), fmt="{:.2f}",
                   desc=f"A_c (K), {name}, a = {ar} um, 100 um array")
            record(f"Alev{name.capitalize()}{tag}", np.interp(ar * 1e-6, a, Al), fmt="{:.4f}",
                   desc=f"A_l (K), {name}, a = {ar} um, 100 um array")
        # Table 5: A_c and A_l for three heater periods and three radii (Kn = l/a)
        for Lp, ltag in ((50e-6, "Fifty"), (100e-6, "Hundred"), (200e-6, "TwoHundred")):
            for ar, atag in ((1.0, "One"), (2.5, "TwoHalf"), (5.0, "Five")):
                aa = np.array([ar * 1e-6]); kk = 2 * np.pi / Lp
                kaa, Kna = kk * aa, ell / aa
                gc_t, gl_t = interp(tabs["Gc"], kaa, Kna)[0], interp(tabs["Gl"], kaa, Kna)[0]
                lam_t = C["Cm"] * Kna[0]
                vs_t = 2 * (rp - rho_g) * g * aa[0]**2 * (1 + 3 * lam_t) / (9 * mu * (1 + 2 * lam_t))
                A1_t = vs_t * T0 / (C["Cs"] * nu * kk)
                record(f"Tac{name.capitalize()}{ltag}{atag}", A1_t / gc_t, fmt="{:.3g}",
                       desc=f"A_c (K), {name}, a = {ar} um, period {Lp * 1e6:g} um")
                record(f"Tal{name.capitalize()}{ltag}{atag}", A1_t / max(gl_t, gc_t), fmt="{:.3g}",
                       desc=f"A_l (K), {name}, a = {ar} um, period {Lp * 1e6:g} um")
        record(f"TraceMax{name.capitalize()}", np.nanmax(s_a), fmt="{:.2f}",
               desc=f"largest d ln(f_z/m)/dZ at the trap over the map, {name} (negative: attracting focus)")
    axs[0].set_ylabel(r"heater amplitude $A$ (K)")
    for ax in axs:
        ax.text(0.55, 0.8, "trapped", transform=ax.transAxes, fontsize=8)
        ax.text(0.55, 0.08, "deposited", transform=ax.transAxes, fontsize=8)
    save_csv("s1_design", "ab", a * 1e6, curves, yscale="log", xname="a_um")
    savefig(fig, "s1_design")
