"""All result figures, their data (figures/data/*.csv) and the numbers quoted in the text.

Run: python3 scripts/rp.py run <slug> figures/make_figures.py
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "code"))
import solver as S  # noqa: E402
from rp_agent.numbers import record  # noqa: E402

DATA = HERE / "data"
DATA.mkdir(exist_ok=True)

# baseline: silica sphere in a water-saturated hydrogel (Table II)
KAP, GAM, ME = 2.3, 6.1, 2.1
P = 1 / 7.0       # M^2/Omega_T^2 = alpha_e/(eps eta nu) = 1/(Pr eps eta), water Pr = 7, eps = eta = 1
COL = ["#000000", "#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00"]
LS = ["-", "--", "-.", ":", (0, (5, 1)), (0, (3, 1, 1, 1, 1, 1))]
W1, W2 = 3.4, 7.0
plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 7,
                     "ytick.labelsize": 7, "lines.linewidth": 1.2, "font.family": "serif",
                     "mathtext.fontset": "cm", "savefig.bbox": "tight", "savefig.pad_inches": 0.02})

OM = np.logspace(-1, np.log10(30), 400)


def save_csv(stem, panel, x, xname, curves, xscale="log", yscale="linear"):
    with open(DATA / f"{stem}__{panel}.csv", "w") as f:
        f.write(f"# xscale={xscale} yscale={yscale}\n")
        f.write(",".join([xname] + list(curves)) + "\n")
        for i, xv in enumerate(x):
            f.write(",".join([f"{xv:.8g}"] + [f"{np.real(c[i]):.8g}" for c in curves.values()]) + "\n")


def label(ax, s):
    ax.text(0.02, 0.96, s, transform=ax.transAxes, va="top", ha="left", fontsize=8)


def U_ratio(lam, om, kap=KAP, gam=GAM, me=ME):
    return S.harmonic_velocity(lam, om, kap, gam, P, me) / S.drift(lam, kap)


def S_ratio(lam, om, kap=KAP, gam=GAM):
    return S.stresslet_closed(lam, om, kap, gam, P) / S.stresslet_closed(lam, 0.0, kap, gam, P)


def om_valid(lam):
    """Om_T at which M = lambda, i.e. omega K/nu = eps M^2/lambda^2 = 1 (eps = eta = 1): the unsteady Brinkman model
    needs the pore size below the viscous penetration depth, so it holds for Om_T well below this value."""
    return lam / np.sqrt(P)


def mark_valid(axs, lam, ys, i):
    """Hollow circle on each panel where the curve for lam > 0 reaches M = lambda (end of the Brinkman validity)."""
    o = om_valid(lam)
    if lam > 0 and o < OM[-1]:
        for a, y in zip(axs, ys):
            a.plot([o], [np.interp(np.log(o), np.log(OM), y)], "o", mfc="white", mec=COL[i], ms=4, zorder=5)


# ------------------------------------------------------------------------------------- Fig. 2 validation
def fig_validation():
    fig, ax = plt.subplots(1, 3, figsize=(W2, 2.1))
    # (a) rigid-sphere force: traction integral vs Brinkman (steady) and Landau (oscillating Stokes)
    lam = np.logspace(-2, 2, 300)
    Fq = []
    for l in lam:
        E, F = S.mode_coeffs(1, complex(l), 0.0, U=1.0)
        g, dg, d2g = S.g_fun(1, complex(l), 1.0)
        f, df, d2f = E + F * g, -E + F * dg, 2 * E + F * d2g
        Fq.append((4 * np.pi / 3) * (l ** 2 * E + 4 * f - 2 * d2f))
    Fq = -np.real(np.array(Fq)) / (6 * np.pi)
    ax[0].loglog(lam, Fq, color=COL[0], label="traction integral, steady")
    lm = lam[::30]
    ax[0].loglog(lm, 1 + lm + lm ** 2 / 9, "o", ms=3, mfc="none", color=COL[0], label="Brinkman (1949)")
    M = np.logspace(-2, 2, 300)
    Fo = np.array([-S.force_closed(S.Gamma(0.0, m, 1.0), 1.0, 0.0) / (6 * np.pi) for m in M])
    ax[0].loglog(M, np.abs(Fo), color=COL[1], ls="--", label=r"$|F|$, oscillating, $\lambda=0$")
    d = M[::30] / np.sqrt(2)
    ax[0].loglog(M[::30], np.abs((1 + d) - 1j * (d + 2 * d ** 2 / 9)), "s", ms=3, mfc="none", color=COL[1],
                 label="Landau and Lifshitz")
    ax[0].set_xlabel(r"$\lambda$ or $M$")
    ax[0].set_ylabel(r"$|F|/(6\pi\tilde\mu a U)$")
    ax[0].legend(frameon=False, fontsize=6, loc="upper left", bbox_to_anchor=(0.0, 0.88))
    label(ax[0], "(a)")
    save_csv("fig_validation", "a", lam, "lam", {"steady": Fq})
    # (b) drift vs Nganguia & Pak
    for i, k in enumerate((0.2, 2.3, 20.0)):
        us = [S.harmonic_velocity(l, 0.0, k, GAM, P, ME).real for l in lam]
        ax[1].loglog(lam, us, color=COL[i], ls=LS[i], label=fr"$\kappa={k:g}$")
        B1 = S.surface_temp(1, 0.0, k, 1.0)
        ax[1].loglog(lm, 6 * (1 + lm) * B1 / (9 + 9 * lm + lm ** 2), "o", ms=3, mfc="none", color=COL[i])
    ax[1].set_xlabel(r"$\lambda$")
    ax[1].set_ylabel(r"$U_s/U_{\mathrm{ref}}$")
    ax[1].set_ylim(1e-3, 0.6)
    ax[1].legend(frameon=False, loc="lower left")
    label(ax[1], "(b)")
    # (c) thermal surface amplitude vs mpmath and high-frequency asymptote
    import mpmath as mp
    mp.mp.dps = 30
    om = np.logspace(-1, 3, 300)
    for i, n in enumerate((1, 2)):
        c = np.array([S.surface_temp(n, o, KAP, GAM) for o in om]) / S.surface_temp(n, 0.0, KAP, GAM)
        ax[2].loglog(om, np.abs(c), color=COL[i], ls=LS[i], label=fr"$n={n}$")
        se_sp = [S.wavenumbers(o, GAM) for o in om]
        asym = np.array([S.q_closed(n) / (-1j * a - 1j * KAP * b) for a, b in se_sp]) / S.surface_temp(n, 0.0, KAP, GAM)
        ax[2].loglog(om[om > 20], np.abs(asym[om > 20]), ":", color=COL[i])
        jm = lambda nn, z: mp.besselj(nn + 0.5, z) * mp.sqrt(mp.pi / (2 * z))
        # H^(1)_nu(z) = (2/(pi i)) e^{-i nu pi/2} K_nu(-i z): no cancellation for large Im z
        hm = lambda nn, z: (2 / (mp.pi * 1j) * mp.exp(-1j * (nn + 0.5) * mp.pi / 2) * mp.besselk(nn + 0.5, -1j * z)
                            * mp.sqrt(mp.pi / (2 * z)))
        ref = []
        for o in om[::30]:
            se, sp = S.wavenumbers(o, GAM)
            Lp = sp * mp.diff(lambda x: jm(n, x), sp) / jm(n, sp)
            Le = se * mp.diff(lambda x: hm(n, x), se) / hm(n, se)
            ref.append(abs(complex(S.q_closed(n) / (KAP * Lp - Le))) / S.surface_temp(n, 0.0, KAP, GAM))
        ax[2].loglog(om[::30], ref, "o", ms=3, mfc="none", color=COL[i])
    ax[2].set_xlabel(r"$\Omega_T$")
    ax[2].set_ylabel(r"$|c_n^{\omega}|/c_n^{s}$")
    ax[2].legend(frameon=False, loc="lower left")
    label(ax[2], "(c)")
    fig.tight_layout()
    fig.savefig(HERE / "fig_validation.pdf")
    plt.close(fig)


# ------------------------------------------------------------------------------------- Fig. 3 drift
def fig_drift():
    lam = np.logspace(-2, np.log10(30), 400)
    fig, ax = plt.subplots(figsize=(W1, 2.4))
    curves = {}
    for i, (k, name) in enumerate([(0.2, "0.2"), (2.3, "2.3"), (20.0, "20"), (300.0, "300")]):
        u = np.array([S.drift(l, k) for l in lam])
        ax.loglog(lam, u, color=COL[i], ls=LS[i], label=fr"$\kappa={name}$")
        curves[f"kappa={name}"] = u
    ax.set_xlabel(r"$\lambda$")
    ax.set_ylabel(r"$U_s/U_{\mathrm{ref}}$")
    ax.legend(frameon=False, loc="lower left")
    fig.savefig(HERE / "fig_drift.pdf")
    plt.close(fig)
    save_csv("fig_drift", "a", lam, "lam", curves, "log", "log")
    record("DriftRatioLamThree", S.drift(3, KAP) / S.drift(0, KAP), "{:.2f}", "U_s(lam=3)/U_s(0)")
    record("DriftRatioLamTen", S.drift(10, KAP) / S.drift(0, KAP), "{:.2f}", "U_s(lam=10)/U_s(0)")
    record("DriftRatioLamThirty", S.drift(30, KAP) / S.drift(0, KAP), "{:.3f}", "U_s(lam=30)/U_s(0)")
    record("DriftKappaRatio", S.drift(0, 0.2) / S.drift(0, 300.0), "{:.0f}", "U_s(kap=0.2)/U_s(kap=300), lam=0")


# ------------------------------------------------------------------------------------- Figs. 4-6 dither
def fig_dither():
    lams = [0.0, 2.0, 6.0, 30.0]
    fig, ax = plt.subplots(1, 2, figsize=(W2, 2.4))
    ca, cb = {}, {}
    for i, l in enumerate(lams):
        u = np.array([U_ratio(l, o) for o in OM])
        ax[0].semilogx(OM, np.abs(u), color=COL[i], ls=LS[i], label=fr"$\lambda={l:g}$")
        ax[1].semilogx(OM, np.degrees(np.angle(u)), color=COL[i], ls=LS[i])
        ca[f"lam={l:g}"], cb[f"lam={l:g}"] = np.abs(u), np.degrees(np.angle(u))
        mark_valid(ax, l, (np.abs(u), np.degrees(np.angle(u))), i)
    oh = OM[OM >= 5]
    uh = 3 / (np.sqrt(P) * oh ** 2 * (1 + 2 * ME) * (1 + KAP / np.sqrt(GAM))) / S.drift(0.0, KAP)
    ax[0].semilogx(oh, uh, color="0.5", ls=":", lw=0.9, label="high-frequency limit")
    ax[0].set_ylabel(r"$|U_\omega|/U_s$")
    ax[1].set_ylabel(r"phase lag $\varphi_U$ (deg)")
    for a, lab in zip(ax, "ab"):
        a.set_xlabel(r"$\Omega_T$")
        label(a, f"({lab})")
    ax[0].set_yscale("log")
    ax[0].set_ylim(1e-2, 1.5)
    ax[0].legend(frameon=False, loc="lower left")
    fig.tight_layout()
    fig.savefig(HERE / "fig_dither_lambda.pdf")
    plt.close(fig)
    save_csv("fig_dither_lambda", "a", OM, "OmT", ca, "log", "log")
    save_csv("fig_dither_lambda", "b", OM, "OmT", cb)
    from scipy.optimize import brentq
    record("DitherHalfOm", brentq(lambda o: abs(U_ratio(0.0, o)) - 0.5, 0.5, 30), "{:.2f}",
           "Om_T at |U_w|/U_s = 0.5, lam = 0 (root finding)")
    record("DitherHalfOmLamThirty", brentq(lambda o: abs(U_ratio(30.0, o)) - 0.5, 0.5, 30), "{:.1f}",
           "Om_T at 0.5, lam = 30 (root finding)")
    allmax = max(np.abs(U_ratio(l, o)) for l in np.linspace(0, 30, 31) for o in np.logspace(-3, 2, 300))
    for k, g in [(0.2, 1.0), (20.0, 50.0), (300.0, 850.0)]:
        allmax = max(allmax, max(np.abs(U_ratio(l, o, kap=k, gam=g)) for l in (0, 1, 3, 10, 30)
                                 for o in np.logspace(-3, 2, 200)))
    record("DitherMax", allmax, "{:.4f}", "max |U_w|/U_s over lam in [0,30], Om in [1e-3,100], four materials")
    ph1 = np.degrees(np.angle(U_ratio(0.0, 1.0)))
    record("PhaseLamZeroOmOne", ph1, "{:.0f}", "phase lag deg, silica, lam=0, Om=1")
    record("PhaseLamZeroOmThirty", np.degrees(np.angle(U_ratio(0.0, 30.0))), "{:.0f}", "phase lag deg, silica, lam=0, Om=30")
    from scipy.optimize import minimize_scalar
    rg = minimize_scalar(lambda lo: -np.degrees(np.angle(U_ratio(0.0, 10 ** lo, me=18.0))), bounds=(0, np.log10(30)),
                         method="bounded", options={"xatol": 1e-8})
    record("PhaseMaxGold", -rg.fun, "{:.0f}", "max phase lag deg, gold (m eps = 18), lam=0")
    record("PhaseMaxOmGold", 10 ** rg.x, "{:.1f}", "Om_T at the max phase lag, gold, lam=0")
    record("PhaseNinetyGold", brentq(lambda o: np.degrees(np.angle(U_ratio(0.0, o, me=18.0))) - 90, 1.0, 10 ** rg.x),
           "{:.1f}", "Om_T where the phase lag of gold first reaches 90 deg, lam=0")

    # Fig. 5: particle inertia
    fig, ax = plt.subplots(1, 2, figsize=(W2, 2.4))
    ca, cb = {}, {}
    for i, me in enumerate([1.0, 2.1, 5.0, 18.0]):
        u = np.array([U_ratio(0.0, o, me=me) for o in OM])
        ax[0].semilogx(OM, np.abs(u), color=COL[i], ls=LS[i], label=fr"$m^*\varepsilon={me:g}$")
        ax[1].semilogx(OM, np.degrees(np.angle(u)), color=COL[i], ls=LS[i])
        ca[f"me={me:g}"], cb[f"me={me:g}"] = np.abs(u), np.degrees(np.angle(u))
    # thermal lag alone (no hydrodynamic delay): phase of c1
    c = np.array([S.surface_temp(1, o, KAP, GAM) for o in OM]) / S.surface_temp(1, 0, KAP, GAM)
    ax[1].semilogx(OM, np.degrees(np.angle(c)), color="0.5", lw=0.8, label=r"thermal lag, $\arg c_1^\omega$")
    cb["thermal"] = np.degrees(np.angle(c))
    ax[0].set_ylabel(r"$|U_\omega|/U_s$")
    ax[1].set_ylabel(r"phase lag $\varphi_U$ (deg)")
    for a, lab in zip(ax, "ab"):
        a.set_xlabel(r"$\Omega_T$")
        label(a, f"({lab})")
    ax[0].set_ylim(0, 1.05)
    ax[0].legend(frameon=False, loc="lower left")
    ax[1].legend(frameon=False, loc="lower right", fontsize=6)
    fig.tight_layout()
    fig.savefig(HERE / "fig_dither_inertia.pdf")
    plt.close(fig)
    save_csv("fig_dither_inertia", "a", OM, "OmT", ca)
    save_csv("fig_dither_inertia", "b", OM, "OmT", cb)

    # Fig. 6: conductivity
    fig, ax = plt.subplots(1, 2, figsize=(W2, 2.4))
    ca, cb = {}, {}
    mats = [(0.2, 1.0, "0.2"), (2.3, 6.1, "2.3"), (20.0, 50.0, "20"), (300.0, 850.0, "300")]
    for i, (k, g, nm) in enumerate(mats):
        u = np.array([U_ratio(0.0, o, kap=k, gam=g) for o in OM])
        ax[0].semilogx(OM, np.abs(u), color=COL[i], ls=LS[i], label=fr"$\kappa={nm}$")
        ax[1].semilogx(OM, np.degrees(np.angle(u)), color=COL[i], ls=LS[i])
        ca[f"kappa={nm}"], cb[f"kappa={nm}"] = np.abs(u), np.degrees(np.angle(u))
    ax[0].set_ylabel(r"$|U_\omega|/U_s$")
    ax[1].set_ylabel(r"phase lag $\varphi_U$ (deg)")
    for a, lab in zip(ax, "ab"):
        a.set_xlabel(r"$\Omega_T$")
        label(a, f"({lab})")
    ax[0].set_yscale("log")
    ax[0].set_ylim(5e-3, 1.5)
    ax[0].legend(frameon=False, loc="lower left")
    fig.tight_layout()
    fig.savefig(HERE / "fig_dither_kappa.pdf")
    plt.close(fig)
    save_csv("fig_dither_kappa", "a", OM, "OmT", ca, "log", "log")
    save_csv("fig_dither_kappa", "b", OM, "OmT", cb)


# ------------------------------------------------------------------------------------- Figs. 7-8 stresslet
def fig_stresslet():
    lams = [0.0, 2.0, 6.0, 30.0]
    fig, ax = plt.subplots(1, 2, figsize=(W2, 2.4))
    ca, cb = {}, {}
    for i, l in enumerate(lams):
        s = np.array([S_ratio(l, o) for o in OM])
        ax[0].loglog(OM, np.abs(s), color=COL[i], ls=LS[i], label=fr"$\lambda={l:g}$")
        ax[1].semilogx(OM, np.degrees(np.angle(s)), color=COL[i], ls=LS[i])
        ca[f"lam={l:g}"], cb[f"lam={l:g}"] = np.abs(s), np.degrees(np.angle(s))
        mark_valid(ax, l, (np.abs(s), np.degrees(np.angle(s))), i)
    sinf0 = np.sqrt(P) * (2 * KAP + 3) / (3 * (1 + KAP / np.sqrt(GAM)))
    ax[0].axhline(sinf0, color="0.5", ls=":", lw=0.9, label="high-frequency limit")
    ax[0].axhline(1, color="0.6", lw=0.6)
    ax[0].set_ylabel(r"$|S_\omega|/S_s$")
    ax[1].set_ylabel(r"phase lag $\varphi_S$ (deg)")
    for a, lab in zip(ax, "ab"):
        a.set_xlabel(r"$\Omega_T$")
        label(a, f"({lab})")
    ax[0].set_ylim(0.1, 1.3)
    ax[0].set_yticks([0.1, 0.2, 0.5, 1])
    ax[0].set_yticklabels(["0.1", "0.2", "0.5", "1"])
    ax[0].yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax[0].legend(frameon=False, loc="upper left", bbox_to_anchor=(0.0, 0.9))
    fig.tight_layout()
    fig.savefig(HERE / "fig_stresslet_lambda.pdf")
    plt.close(fig)
    save_csv("fig_stresslet_lambda", "a", OM, "OmT", ca, "log", "log")
    save_csv("fig_stresslet_lambda", "b", OM, "OmT", cb)
    s0 = np.abs([S_ratio(0.0, o) for o in OM])
    record("SmaxSilica", max(abs(S_ratio(l, o)) for l in (0.0, 1.0, 3.0, 10.0, 30.0) for o in OM), "{:.3f}",
           "max |S_w|/S_s for silica, lam in {0,1,3,10,30}, Om <= 30")
    record("SRatioOmTenLamZero", abs(S_ratio(0.0, 10.0)), "{:.2f}", "|S_w|/S_s, silica, lam=0, Om=10")
    record("URatioOmTenLamZero", abs(U_ratio(0.0, 10.0)), "{:.2f}", "|U_w|/U_s, silica, lam=0, Om=10")
    record("SRatioOmThirtyLamThirty", abs(S_ratio(30.0, 30.0)), "{:.2f}", "|S_w|/S_s, silica, lam=30, Om=30")
    sinf = np.sqrt(P) * (2 * KAP + 3) / (3 * (1 + KAP / np.sqrt(GAM)))
    record("SasymSilica", sinf, "{:.2f}", "high-frequency limit of |S_w|/S_s, silica, lam=0 (closed form)")
    from scipy.optimize import brentq
    kas = brentq(lambda k: np.sqrt(P) * (2 * k + 3) - 3 * (1 + np.sqrt(k / 2.6)), 0.1, 1e3)
    record("KapAsym", kas, "{:.1f}", "kappa above which the high-frequency limit of |S_w|/S_s exceeds 1, lam=0, gam=2.6 kap")
    record("SsteadyRatioLamTen", S.stresslet_closed(10, 0, KAP, GAM, P).real / S.stresslet_closed(0, 0, KAP, GAM, P).real,
           "{:.1f}", "S_s(lam=10)/S_s(0)")

    # Fig. 8: conductivity effect on the stresslet
    fig, ax = plt.subplots(1, 2, figsize=(W2, 2.4))
    ca, cb = {}, {}
    mats = [(0.2, 1.0, "0.2"), (2.3, 6.1, "2.3"), (20.0, 50.0, "20"), (300.0, 850.0, "300")]
    for i, (k, g, nm) in enumerate(mats):
        s = np.array([S_ratio(0.0, o, kap=k, gam=g) for o in OM])
        ax[0].loglog(OM, np.abs(s), color=COL[i], ls=LS[i], label=fr"$\kappa={nm}$")
        ax[1].semilogx(OM, np.degrees(np.angle(s)), color=COL[i], ls=LS[i])
        ca[f"kappa={nm}"], cb[f"kappa={nm}"] = np.abs(s), np.degrees(np.angle(s))
    ax[0].axhline(1, color="0.6", lw=0.6)
    ax[0].set_ylabel(r"$|S_\omega|/S_s$")
    ax[1].set_ylabel(r"phase lag $\varphi_S$ (deg)")
    for a, lab in zip(ax, "ab"):
        a.set_xlabel(r"$\Omega_T$")
        label(a, f"({lab})")
    ax[0].set_ylim(0.5, 100)
    ax[0].legend(frameon=False, loc="upper left", bbox_to_anchor=(0.0, 0.9))
    fig.tight_layout()
    fig.savefig(HERE / "fig_stresslet_kappa.pdf")
    plt.close(fig)
    save_csv("fig_stresslet_kappa", "a", OM, "OmT", ca, "log", "log")
    save_csv("fig_stresslet_kappa", "b", OM, "OmT", cb)
    sk = np.abs([S_ratio(0.0, o, kap=300.0, gam=850.0) for o in OM])
    record("SmaxKapHigh", sk.max(), "{:.1f}", "max |S_w|/S_s, kap=300, lam=0, Om <= 30")
    record("SonsetKapHigh", brentq(lambda o: abs(S_ratio(0.0, o, kap=300.0, gam=850.0)) - 1.1, 0.5, OM[np.argmax(sk > 1.1)]),
           "{:.1f}", "Om with |S_w| = 1.1 S_s, kap=300, lam=0 (root finding)")
    record("SphaseKapHigh", -np.degrees(np.angle(S_ratio(0.0, 30.0, kap=300.0, gam=850.0))), "{:.0f}",
           "phase lead deg of S_w, kap=300, lam=0, Om=30")
    record("SasymKapHigh", np.sqrt(P) * 603 / (3 * (1 + 300 / np.sqrt(850))), "{:.1f}",
           "high-frequency limit of |S_w|/S_s, kap=300, gam=850, lam=0")
    sk20 = np.abs([S_ratio(0.0, o, kap=20.0, gam=50.0) for o in OM])
    record("SmaxKapTwenty", sk20.max(), "{:.2f}", "max |S_w|/S_s, kap=20, lam=0")
    record("SonsetKapTwenty", brentq(lambda o: abs(S_ratio(0.0, o, kap=20.0, gam=50.0)) - 1.1, 0.5, OM[np.argmax(sk20 > 1.1)]),
           "{:.1f}", "Om with |S_w| = 1.1 S_s, kap=20, lam=0 (root finding)")
    record("SvalidLamOne", abs(S_ratio(1.0, om_valid(1.0), kap=300.0, gam=850.0)), "{:.2f}",
           "|S_w|/S_s, kap=300, lam=1, at M = lambda")
    # with q = qbar(1 + m cos wt), S(t) changes sign iff m |S_w| > S_s
    record("MinDepthReversal", 1 / sk.max(), "{:.2f}", "smallest modulation depth giving stresslet reversal, kap=300, lam=0")
    record("PusherFraction", np.arccos(1 / sk.max()) / np.pi, "{:.2f}",
           "fraction of a cycle with S(t) < 0, kap=300, lam=0, Om=30, beta=1")


# ------------------------------------------------------------------------------------- Fig. 9 flow reach
def v_r_mode2(lam, om, r, kap=KAP, gam=GAM):
    G = S.Gamma(lam, om, P) if om > 0 else complex(lam)
    c2 = S.surface_temp(2, om, kap, gam)
    E, F = S.mode_coeffs(2, G, c2)
    g, _, _ = S.g_fun(2, G, r)
    return -6 * (E * r ** -2 + F * g) * (-0.5) / r ** 2     # theta = pi/2: P_2 = -1/2


def fig_flow_reach():
    r = np.linspace(1.0, 4.0, 400)[1:]
    fig, ax = plt.subplots(1, 2, figsize=(W2, 2.4), sharey=True)
    oms = [1.0, 3.0, 10.0, 30.0]
    worst = 0.0
    for j, l in enumerate((0.0, 3.0)):
        vs = v_r_mode2(l, 0.0, r).real
        cur = {}
        for i, o in enumerate(oms):
            rat = np.abs(v_r_mode2(l, o, r)) / np.abs(vs)
            ax[j].semilogy(r, rat, color=COL[i], ls=LS[i], label=fr"$\Omega_T={o:g}$")
            cur[f"Om={o:g}"] = rat
        for o in np.logspace(-1, np.log10(30), 60):
            worst = max(worst, np.max(np.abs(v_r_mode2(l, o, r)) / np.abs(vs)))
        save_csv("fig_flow_reach", "ab"[j], r, "r", cur, "linear", "log")
        ax[j].set_xlabel(r"$r/a$")
        ax[j].set_title(f"({'ab'[j]})  $\\lambda={l:g}$", fontsize=8, loc="left")
    ax[0].set_ylabel(r"$|v_{r,2}^{\omega}|/|v_{r,2}^{s}|$ at $\theta=\pi/2$")
    ax[0].legend(frameon=False, loc="lower left")
    fig.tight_layout()
    fig.savefig(HERE / "fig_flow_reach.pdf")
    plt.close(fig)
    record("FlowRatioWorst", worst, "{:.3f}", "max over r in (1,4], Om, lam in {0,3} of |v_r2^w|/|v_r2^s| at equator")
    record("FlowRatioOmNineRTwo", abs(v_r_mode2(0.0, 9.0, 2.0)) / abs(v_r_mode2(0.0, 0.0, 2.0).real), "{:.2f}",
           "lam=0, Om=9, r=2")


# ------------------------------------------------------------------------------------- Fig. 10 heating
def fig_heating():
    d = np.linspace(1.0, 4.0, 300)
    fig, ax = plt.subplots(1, 2, figsize=(W2, 2.4))
    for j, (k, g, nm) in enumerate([(2.3, 6.1, "2.3"), (0.2, 1.0, "0.2")]):
        Ts = S.theta_e(d, 0.0, 0.0, k, g, N=40).real
        cur = {}
        for i, o in enumerate([0.1, 1.0, 3.0, 10.0]):
            To = np.abs(S.theta_e(d, 0.0, o, k, g, N=40))
            ax[j].semilogy(d, To / Ts, color=COL[i], ls=LS[i], label=fr"$\Omega_T={o:g}$")
            cur[f"Om={o:g}"] = To / Ts
        save_csv("fig_heating", "ab"[j], d, "d", cur, "linear", "log")
        ax[j].set_xlabel(r"$d/a$ (on the axis, cap side)")
        ax[j].set_title(f"({'ab'[j]})  $\\kappa={nm}$", fontsize=8, loc="left")
        ax[j].set_ylim(1e-6, 2)
    ax[0].set_ylabel(r"$|\Theta^{\omega}_e|/\Theta^{s}_e$")
    ax[0].legend(frameon=False, loc="lower left")
    fig.tight_layout()
    fig.savefig(HERE / "fig_heating.pdf")
    plt.close(fig)
    Ts1, To1 = S.theta_e(1.0, 0.0, 0.0, KAP, GAM, 40).real, abs(S.theta_e(1.0, 0.0, 3.0, KAP, GAM, 40))
    Ts2, To2 = S.theta_e(2.0, 0.0, 0.0, KAP, GAM, 40).real, abs(S.theta_e(2.0, 0.0, 3.0, KAP, GAM, 40))
    record("HeatSurfOmThree", To1 / Ts1, "{:.2f}", "|Theta_w|/Theta_s at cap pole, Om=3")
    record("HeatTwoOmThree", To2 / Ts2, "{:.3f}", "same at d=2a")
    peak_cw = Ts1
    peak_mod = Ts1 + abs(S.theta_e(1.0, 0.0, 0.1, KAP, GAM, 40))
    record("PeakRatioLowOm", peak_mod / peak_cw, "{:.2f}", "peak modulated/CW at the pole, Om=0.1")


# ------------------------------------------------------------------------------------- Fig. 11 regime map
def kap_crit(lam, omax):
    """Smallest kappa (gamma = 2.6 kappa) with |S_w|/S_s = 1.1 for some Om_T <= omax (root finding); nan if none."""
    from scipy.optimize import brentq
    grid = np.logspace(-1, np.log10(omax), 300)
    smax = lambda k: max(abs(S_ratio(lam, o, kap=k, gam=2.6 * k)) for o in grid)
    return brentq(lambda k: smax(k) - 1.1, 1.0, 1000.0, xtol=1e-3) if smax(1000.0) > 1.1 else np.nan


def fig_map(recompute=False):
    """Regime map in the (Omega_T, kappa) plane, gamma = 2.6 kappa (inorganic solids in water).
    By default replots the stored map (figures/data/map.npz) and adds the Brinkman validity line M = lambda."""
    if not recompute and (DATA / "map.npz").exists():
        d = np.load(DATA / "map.npz")
        om, kap = d["om"], d["kap"]
        fig, ax = plt.subplots(1, 2, figsize=(W2, 2.6), sharey=True)
        for j, l in enumerate((0.0, 3.0)):
            Sm, Um = d[f"S{j}"], d[f"U{j}"]
            cs = ax[j].contourf(om, kap, np.log10(Sm), levels=np.linspace(-0.8, 0.8, 33), cmap="RdBu_r", extend="both")
            ax[j].contour(om, kap, Sm, levels=[1.1], colors="k", linewidths=1.4)
            c2 = ax[j].contour(om, kap, Um, levels=[0.1, 0.5, 0.9], colors="k", linewidths=0.7, linestyles="--")
            ax[j].clabel(c2, fmt="%.1f", fontsize=6)
            if l > 0:
                ax[j].axvline(om_valid(l), color="k", ls=":", lw=1.0)
                ax[j].axvspan(om_valid(l), om[-1], color="white", alpha=0.45, lw=0)
                ax[j].text(om_valid(l) * 1.05, 0.15, r"$M=\lambda$", fontsize=7)
            ax[j].set_xscale("log")
            ax[j].set_yscale("log")
            ax[j].set_xlabel(r"$\Omega_T$")
            ax[j].set_title(f"({'ab'[j]})  $\\lambda={l:g}$", fontsize=8, loc="left")
        ax[0].set_ylabel(r"$\kappa$")
        cb = fig.colorbar(cs, ax=ax, pad=0.02)
        cb.set_label(r"$\log_{10}(|S_\omega|/S_s)$")
        fig.savefig(HERE / "fig_map.pdf", bbox_inches="tight")
        plt.close(fig)
        record("KapCritLamZero", kap_crit(0.0, 30.0), "{:.1f}",
               "smallest kappa with |S_w| = 1.1 S_s for some Om <= 30, lam=0, gam=2.6 kap (root finding)")
        record("KapCritLamThree", kap_crit(3.0, 30.0), "{:.0f}", "same, lam=3, Om <= 30 (beyond M = lambda)")
        record("OmValidLamThree", om_valid(3.0), "{:.1f}", "Om_T at M = lambda for lambda = 3")
        record("OmValidLamOne", om_valid(1.0), "{:.1f}", "Om_T at M = lambda for lambda = 1")
        return
    om = np.logspace(-1, np.log10(30), 90)
    kap = np.logspace(-1, 3, 81)
    fig, ax = plt.subplots(1, 2, figsize=(W2, 2.6), sharey=True)
    store, kc = {}, {}
    for j, l in enumerate((0.0, 3.0)):
        Sm = np.array([[abs(S_ratio(l, o, kap=k, gam=2.6 * k)) for o in om] for k in kap])
        Um = np.array([[abs(U_ratio(l, o, kap=k, gam=2.6 * k)) for o in om] for k in kap])
        cs = ax[j].contourf(om, kap, np.log10(Sm), levels=np.linspace(-0.8, 0.8, 33), cmap="RdBu_r", extend="both")
        ax[j].contour(om, kap, Sm, levels=[1.1], colors="k", linewidths=1.4)
        c2 = ax[j].contour(om, kap, Um, levels=[0.1, 0.5, 0.9], colors="k", linewidths=0.7, linestyles="--")
        ax[j].clabel(c2, fmt="%.1f", fontsize=6)
        ax[j].set_xscale("log")
        ax[j].set_yscale("log")
        ax[j].set_xlabel(r"$\Omega_T$")
        ax[j].set_title(f"({'ab'[j]})  $\\lambda={l:g}$", fontsize=8, loc="left")
        amp = Sm.max(axis=1) > 1.1
        kc[l] = kap[np.argmax(amp)] if amp.any() else np.nan
        store[f"S{j}"], store[f"U{j}"] = Sm, Um
    ax[0].set_ylabel(r"$\kappa$")
    cb = fig.colorbar(cs, ax=ax, pad=0.02)
    cb.set_label(r"$\log_{10}(|S_\omega|/S_s)$")
    fig.savefig(HERE / "fig_map.pdf", bbox_inches="tight")
    plt.close(fig)
    np.savez(DATA / "map.npz", om=om, kap=kap, **store)
    record("KapCritLamZero", kc[0.0], "{:.0f}", "smallest kappa with |S_w| > 1.1 S_s for some Om <= 30, lam=0, gam=2.6 kap")
    record("KapCritLamThree", kc[3.0], "{:.0f}", "same, lam=3")


# ------------------------------------------------------------------------------------- Fig. 12 streamlines
def fig_streamlines():
    lam, om = 1.0, 2.0
    x = np.linspace(-3.5, 3.5, 281)
    X, Z = np.meshgrid(x, x)
    R = np.hypot(X, Z)
    TH = np.arctan2(np.abs(X), Z)
    out = R > 1.0
    Rm = np.where(out, R, 1.0)
    psi_s = S.stream_function(Rm, TH, lam, 0.0, KAP, GAM, P, ME, N=20).real
    psi_w = S.stream_function(Rm, TH, lam, om, KAP, GAM, P, ME, N=20)
    phases = [0.0, 0.5 * np.pi, np.pi, 1.5 * np.pi]
    fig, ax = plt.subplots(1, 5, figsize=(W2, 1.75))
    fields = [psi_s] + [psi_s + (psi_w * np.exp(-1j * p)).real for p in phases]
    titles = ["steady", r"$\omega t=0$", r"$\omega t=\pi/2$", r"$\omega t=\pi$", r"$\omega t=3\pi/2$"]
    lev = np.linspace(-0.06, 0.06, 25)
    for ii, (a, F, t) in enumerate(zip(ax, fields, titles)):
        Fm = np.where(out, F * np.sign(X + 1e-12), np.nan)
        a.contour(X, Z, Fm, levels=lev, colors="k", linewidths=0.5)
        a.add_patch(plt.Circle((0, 0), 1, color="0.85", ec="k", lw=0.6))
        a.add_patch(matplotlib.patches.Wedge((0, 0), 1, 0, 180, color="#E69F00", alpha=0.6))
        a.set_aspect("equal")
        a.set_xticks([])
        a.set_yticks([])
        a.set_title(f"({'abcde'[ii]}) " + t, fontsize=7, loc="left")
    fig.tight_layout(w_pad=0.2)
    fig.savefig(HERE / "fig_streamlines.pdf")
    plt.close(fig)


# ------------------------------------------------------------------------------------- Fig. 13 temperature
def fig_temperature():
    x = np.linspace(-3.0, 3.0, 241)
    X, Z = np.meshgrid(x, x)
    R = np.hypot(X, Z)
    TH = np.arctan2(np.abs(X), Z)
    fig, ax = plt.subplots(1, 4, figsize=(W2, 1.95))
    cases = [(0.0, "steady"), (0.3, r"$\Omega_T=0.3$"), (3.0, r"$\Omega_T=3$"), (10.0, r"$\Omega_T=10$")]
    for ii, (a, (o, t)) in enumerate(zip(ax, cases)):
        Te = np.abs(S.theta_e(np.maximum(R, 1.0), TH, o, KAP, GAM, N=30))
        Tp = np.abs(S.theta_p(np.minimum(R, 1.0), TH, o, KAP, GAM, N=30))
        T = np.where(R >= 1, Te, Tp)
        T = T / T.max()
        im = a.contourf(X, Z, T, levels=np.linspace(0, 1, 21), cmap="inferno")
        a.add_patch(plt.Circle((0, 0), 1, fill=False, ec="w", lw=0.6))
        a.set_aspect("equal")
        a.set_xticks([])
        a.set_yticks([])
        a.set_title(f"({'abcd'[ii]}) " + t, fontsize=7, loc="left")
    cb = fig.colorbar(im, ax=ax, fraction=0.02, pad=0.01)
    cb.set_label(r"$|\Theta|/\max|\Theta|$", fontsize=7)
    fig.savefig(HERE / "fig_temperature.pdf")
    plt.close(fig)


def physical_numbers():
    a, alpha_e = 1e-6, 1.43e-7
    record("OmegaUnit", alpha_e / a ** 2, "{:.2e}", "omega (rad/s) at Om_T = 1 for a = 1 micron in water")
    record("FreqUnitkHz", alpha_e / a ** 2 / (2 * np.pi) / 1e3, "{:.0f}", "f (kHz) at Om_T = 1, a = 1 micron")
    # displacement amplitude of the dither for U_s = 5 micron/s at Om_T = 1, lam = 1
    Us = 5e-6
    w = alpha_e / a ** 2
    amp = abs(U_ratio(1.0, 1.0)) * Us / w
    record("DitherAmpPm", amp * 1e12, "{:.0f}", "dither displacement amplitude (pm), U_s = 5 um/s, Om=1, lam=1")
    record("DitherOverDrift", np.max(np.abs([U_ratio(0.0, o) for o in OM])) / (2 * np.pi), "{:.2f}",
           "max ratio of dither amplitude to drift per cycle")


if __name__ == "__main__":
    if len(sys.argv) > 1:          # run selected figure functions only, e.g. fig_dither fig_map
        for name in sys.argv[1:]:
            globals()[name]()
        print("done")
        sys.exit(0)
    fig_validation()
    fig_drift()
    fig_dither()
    fig_stresslet()
    fig_flow_reach()
    fig_heating()
    fig_map()
    fig_streamlines()
    fig_temperature()
    physical_numbers()
    print("done")
