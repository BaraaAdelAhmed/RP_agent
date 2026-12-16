"""Figures D1 (deposition over the heater array) and S1 (design and sorting map for a 100 um array)."""
from common import *
from multiprocessing import Pool
import solver
from params import KA_TRAP, KA_DESIGN, KN_SET
from rp_agent.numbers import record

D1_KAPPA = (0.5, 5.7, 1000.0)
Z0 = 2.5
X0 = np.linspace(-np.pi, np.pi, 121)[:-1]
GSET = np.array([0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0])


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
        axs[0].plot(X0, Xl[i, ig], marker=MARKERS[KAPPA_STYLE[kap]], ms=2.2, lw=0, color=st["color"],
                    label=fr"$\kappa={KAPPA_NAME[kap]}$")
        curves_a[f"kappa={kap:g}"] = Xl[i, ig]
        hot = np.mean(np.sin(Xl[i]) > 0, axis=1)
        cold = np.mean(np.sin(Xl[i]) < 0, axis=1)
        axs[1].plot(GSET, hot, **st, marker=MARKERS[KAPPA_STYLE[kap]], ms=3, label=fr"$\kappa={KAPPA_NAME[kap]}$")
        curves_b[f"hot kappa={kap:g}"] = hot
        curves_b[f"trapped kappa={kap:g}"] = 1 - hot - cold
        if kap == 5.7:
            record("HotFractionPSL", 100 * hot[ig], fmt="{:.0f}", desc="% of PSL landing on hot halves, G = 0.1")
            record("TrappedFractionPSL", 100 * (1 - hot[ig] - cold[ig]), fmt="{:.0f}", desc="% PSL trapped, G=0.1")
        if kap == 1000.0:
            record("HotFractionAlumina", 100 * hot[ig], fmt="{:.0f}", desc="% alumina landing on hot halves, G=0.1")
        if kap == 0.5:
            record("HotFractionLow", 100 * hot[ig], fmt="{:.0f}", desc="% kappa=0.5 landing on hot halves, G=0.1")
    axs[0].set_xlim(-np.pi, np.pi); axs[0].set_ylim(-np.pi, np.pi)
    for ax in axs[:1]:
        ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
        ax.set_xticklabels([r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
        ax.set_yticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
        ax.set_yticklabels([r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
    axs[0].axhspan(0, np.pi, color="#D55E00", alpha=0.07, lw=0)
    axs[0].set_xlabel(r"release phase $kx_0$"); axs[0].set_ylabel(r"landing phase $kx_\ell$")
    axs[1].set_xlabel(r"settling ratio $G$"); axs[1].set_ylabel("fraction landing on hot halves")
    axs[1].set_xlim(0, 1); axs[1].set_ylim(-0.02, 1.02)
    panel_label(axs[0], "a"); panel_label(axs[1], "b")
    h, l = axs[1].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.08))
    save_csv("d1_deposition", "a", X0, curves_a, xscale="linear", xname="kx0")
    save_csv("d1_deposition", "b", GSET, curves_b, xscale="linear", xname="G")
    savefig(fig, "d1_deposition")

    # ------------------------------------------------------------ S1: design map for a 100 um array in air
    T0, mu, rho_g, g, ell, Lam = 300.0, 1.85e-5, 1.177, 9.81, 0.068e-6, 100e-6
    nu, k = mu / rho_g, 2 * np.pi / Lam
    C = solver.COEF
    mats = {"PSL": (5.7, 1050.0), "silica": (53.0, 2200.0)}
    a = np.geomspace(ell / 0.1, ell / 0.01, 300)         # Kn from 0.1 to 0.01
    fig, ax = plt.subplots(figsize=(COL, 2.8))
    curves = {}
    for j, (name, (kap, rp)) in enumerate(mats.items()):
        Gc_tab, s_tab = [], []
        for Kn in KN_SET:
            gc, sg = [], []
            for ka in KA_TRAP:
                M = mobility(ka, kap, Kn, tag="T")
                Zs = M.centre()
                gc.append(M.Gc() if np.isfinite(Zs) else np.nan)
                sg.append(M.dZ("fz", Zs) / M("fz", Zs) - M.dZ("m", Zs) / M("m", Zs) if np.isfinite(Zs) else np.nan)
            Gc_tab.append(gc); s_tab.append(sg)
        Gc_tab, s_tab = np.array(Gc_tab), np.array(s_tab)
        ka_a, Kn_a = k * a, ell / a

        def interp(tab):
            # cubic spline in ln ka at each Kn, then the quadratic through the three Kn values in ln Kn
            vals = np.array([spline_log(KA_TRAP, t, ka_a) for t in tab])
            L, Lg = np.log(Kn_a), np.log(np.array(KN_SET))
            out = np.zeros_like(L)
            for i in range(3):
                li = np.prod([(L - Lg[j2]) / (Lg[i] - Lg[j2]) for j2 in range(3) if j2 != i], axis=0)
                out += li * vals[i]
            return out

        Gc_a, s_a = interp(Gc_tab), interp(s_tab)
        lam = C["Cm"] * Kn_a
        vs = 2 * (rp - rho_g) * g * a**2 * (1 + 3 * lam) / (9 * mu * (1 + 2 * lam))
        Acrit = vs * T0 / (Gc_a * C["Cs"] * nu * k)
        st = style(j)
        ax.plot(a * 1e6, Acrit, **st, label=name)
        att = np.where(s_a < 0, Acrit, np.nan)              # attracting focus: particles accumulate
        ax.plot(a * 1e6, att, color=st["color"], lw=3.0, alpha=0.35)
        curves[f"A_crit {name}"] = Acrit
        curves[f"trace sign {name}"] = np.sign(s_a)
        for ar, tag in ((1.0, "One"), (2.5, "TwoHalf"), (5.0, "Five")):
            record(f"Acrit{name.capitalize()}{tag}", np.interp(ar * 1e-6, a, Acrit), fmt="{:.2f}",
                   desc=f"A_crit (K), {name}, a = {ar} um, 100 um array")
        chg = np.where(np.diff(np.sign(s_a)) != 0)[0]
        record(f"FocusSwitch{name.capitalize()}", a[chg[0]] * 1e6 if len(chg) else np.nan, fmt="{:.1f}",
               desc=f"radius (um) where the focus changes from repelling to attracting, {name}")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(a[0] * 1e6, a[-1] * 1e6); ax.set_ylim(1e-3, 30)
    ax.set_xlabel(r"radius $a$ ($\mu$m)"); ax.set_ylabel(r"heater amplitude $A$ (K)")
    ax.text(0.95, 12, "trapped", fontsize=8); ax.text(3.0, 2e-3, "deposited", fontsize=8)
    ax.legend(loc="upper left")
    save_csv("s1_design", "a", a * 1e6, curves, yscale="log", xname="a_um")
    savefig(fig, "s1_design")
