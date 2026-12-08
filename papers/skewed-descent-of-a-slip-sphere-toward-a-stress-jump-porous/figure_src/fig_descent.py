"""Figs. 9-12: trajectories, approach angle, contact time, final approach angle and the mobility-permeability map."""
import numpy as np
from common import plt, FULL, COL, style, panel_label, save_csv, savefig, MARKERS, COLORS
import derived

A_MAP = [0.3, 1.0, 3.0, 10.0, 30.0, 100.0]
K_MAP = [0.0, 0.1, 1.0, 10.0, 100.0, float('inf')]


def lab_inf(sym, v):
    return r"$%s=%s$" % (sym, "\\infty" if np.isinf(v) else f"{v:g}")


def fig9():
    """(a) remaining lateral travel to the landing point against the clearance, bed (lines) and rigid wall (dotted)"""
    c = derived.Curves("alpha=10.0")
    w = derived.Curves("alpha=inf")
    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.6))
    ax = axs[0]
    cur = {}
    for i, th in enumerate([15, 30, 45, 60, 75]):
        e, x = c.path(np.radians(th))
        x = x[0] - x                     # remaining lateral travel to the landing point at eps_c
        ax.plot(x, e, label=r"$\theta=%d^\circ$" % th, **style(i))
        e2, x2 = w.path(np.radians(th))
        x2 = x2[0] - x2
        ax.plot(x2, e2, color=style(i)["color"], ls=(0, (1, 1.2)), lw=1.0)
        cur[f"theta={th}"] = x
        cur[f"theta={th} wall"] = np.interp(e, e2, x2)
    ax.set_yscale("log"); ax.set_xscale("log")
    ax.set_xlabel(r"$x_L - x$"); ax.set_ylabel(r"$\varepsilon$")
    ax.set_ylim(derived.EPS_C, derived.EPS_0); ax.set_xlim(1e-2, 60)
    ax.legend(loc="upper left", ncol=1, title=r"$\alpha=10$ (lines), wall (dotted)", fontsize=7)
    panel_label(axs[0], "a")
    save_csv("fig9_trajectories", "a", e, cur, xscale="log", yscale="log", xname="eps")
    ax = axs[1]
    E = np.geomspace(derived.EPS_C, derived.EPS_0, 400)
    cur = {}
    for i, a in enumerate([1.0, 3.0, 10.0, 30.0, float('inf')]):
        ci = derived.Curves(f"alpha={a}")
        phi = np.degrees(ci.approach_angle(np.radians(45), E))
        ax.plot(E, phi, label=lab_inf(r"\alpha", a), **style(i))
        cur[lab_inf("alpha", a)] = phi
    ax.set_xscale("log"); ax.set_xlabel(r"$\varepsilon$"); ax.set_ylabel(r"$\varphi$ (deg)")
    ax.set_xlim(E[0], E[-1])
    ax.legend(loc="upper right")
    panel_label(axs[1], "b")
    save_csv("fig9_trajectories", "b", E, cur, xname="eps")
    fig.tight_layout(w_pad=2.0)
    savefig(fig, "fig9_trajectories")


def tc_grid():
    T = np.zeros((len(K_MAP), len(A_MAP)))
    R = np.zeros_like(T)
    for i, k in enumerate(K_MAP):
        for j, a in enumerate(A_MAP):
            c = derived.Curves(f"map,alpha={a},kappa={k}")
            T[i, j] = c.contact_time() - (derived.EPS_0 - derived.EPS_C)   # delay caused by the bed
            R[i, j] = c.fn(derived.EPS_C) / c.ft(derived.EPS_C)
    return T, R


def pchip(x, y, xf):
    from scipy.interpolate import PchipInterpolator
    return PchipInterpolator(x, y)(xf)


AF = np.geomspace(A_MAP[0], A_MAP[-1], 300)


def fig10_11_12():
    """grid quantities drawn as shape-preserving interpolants (ln alpha, or kappa/(1+kappa)) through the computed
    values (markers); the leave-one-out error of these interpolants is recorded by code/record_results.py"""
    T, R = tc_grid()
    ref = derived.Curves("solid,alpha=inf").contact_time() - (derived.EPS_0 - derived.EPS_C)
    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.6))
    cur = {}
    for n, i in ((0, 0), (2, 1), (5, 2)):
        k = K_MAP[n]
        y = pchip(np.log(A_MAP), T[n], np.log(AF))
        axs[0].plot(AF, y, label=lab_inf(r"\kappa", k), **style(i))
        axs[0].plot(A_MAP, T[n], ls="none", marker=MARKERS[i], ms=3.5, color=COLORS[i])
        cur[lab_inf("kappa", k)] = y
    axs[0].set_xscale("log"); axs[0].set_xlabel(r"$\alpha$"); axs[0].set_ylabel(r"$\Delta T$")
    axs[0].legend(loc="upper left", fontsize=7)
    save_csv("fig10_contact_time", "a", AF, cur, xname="alpha")
    cur = {}
    kx = np.array([k / (1 + k) if np.isfinite(k) else 1.0 for k in K_MAP])
    KF = np.linspace(0, 1, 300)
    for i, a in enumerate((1.0, 3.0, 10.0, 30.0)):
        j = A_MAP.index(a)
        y = pchip(kx, T[:, j], KF)
        axs[1].plot(KF, y, label=lab_inf(r"\alpha", a), **style(i))
        axs[1].plot(kx, T[:, j], ls="none", marker=MARKERS[i], ms=3.5, color=COLORS[i])
        cur[lab_inf("alpha", a)] = y
    axs[1].set_xlabel(r"$\kappa/(1+\kappa)$"); axs[1].set_ylabel(r"$\Delta T$")
    sec = axs[1].secondary_xaxis("top", functions=(lambda x: x, lambda x: x))
    sec.set_xticks([0, 0.5, 10 / 11, 1]); sec.set_xticklabels(["0", "1", "10", r"$\infty$"]); sec.set_xlabel(r"$\kappa$", labelpad=1)
    axs[1].tick_params(top=False)
    axs[1].legend(loc="upper left", fontsize=7)
    save_csv("fig10_contact_time", "b", KF, cur, xscale="linear", xname="kappa_over_1_plus_kappa")
    panel_label(axs[0], "a"); panel_label(axs[1], "b", x=-0.06)
    fig.tight_layout(w_pad=2.0)
    savefig(fig, "fig10_contact_time")

    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.6))
    th = np.linspace(1, 89, 300)
    cur = {}
    for i, a in enumerate([1.0, 3.0, 10.0, float('inf')]):
        c = derived.Curves(f"alpha={a}")
        r = c.fn(derived.EPS_C) / c.ft(derived.EPS_C)
        phi0 = np.degrees(np.arctan(r * np.tan(np.radians(th))))
        axs[0].plot(th, phi0, label=lab_inf(r"\alpha", a), **style(i))
        cur[lab_inf("alpha", a)] = phi0
    axs[0].plot(th, th, color="0.6", lw=0.6)
    axs[0].set_xlabel(r"$\theta$ (deg)"); axs[0].set_ylabel(r"$\varphi_0$ (deg)")
    axs[0].legend(loc="lower right")
    save_csv("fig11_final_angle", "a", th, cur, xscale="linear", xname="theta")
    cur = {}
    for n, i in ((0, 0), (2, 1), (5, 2)):
        y = pchip(np.log(A_MAP), R[n], np.log(AF))
        axs[1].plot(AF, y, label=lab_inf(r"\kappa", K_MAP[n]), **style(i))
        axs[1].plot(A_MAP, R[n], ls="none", marker=MARKERS[i], ms=3.5, color=COLORS[i])
        cur[lab_inf("kappa", K_MAP[n])] = y
    axs[1].set_xscale("log"); axs[1].set_xlabel(r"$\alpha$")
    axs[1].set_ylabel(r"$\tan\varphi_0/\tan\theta$")
    axs[1].legend(loc="upper left")
    save_csv("fig11_final_angle", "b", AF, cur, xname="alpha")
    panel_label(axs[0], "a"); panel_label(axs[1], "b")
    fig.tight_layout(w_pad=2.0)
    savefig(fig, "fig11_final_angle")

    fig, ax = plt.subplots(figsize=(COL, 2.8))
    M = T / ref
    im = ax.pcolormesh(np.arange(len(A_MAP) + 1), np.arange(len(K_MAP) + 1), M, cmap="viridis", vmin=0, vmax=1)
    for i in range(len(K_MAP)):
        for j in range(len(A_MAP)):
            ax.text(j + 0.5, i + 0.5, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=6.5,
                    color="black" if M[i, j] > 0.55 else "white")
    ax.set_xticks(np.arange(len(A_MAP)) + 0.5); ax.set_xticklabels([f"{a:g}" for a in A_MAP])
    ax.set_yticks(np.arange(len(K_MAP)) + 0.5)
    ax.set_yticklabels([("$\\infty$" if np.isinf(k) else f"{k:g}") for k in K_MAP])
    ax.set_xlabel(r"$\alpha$"); ax.set_ylabel(r"$\kappa$")
    fig.colorbar(im, ax=ax, label=r"$\Delta T/\Delta T_{\mathrm{wall}}$", fraction=0.05, pad=0.03)
    fig.tight_layout()
    savefig(fig, "fig12_map")
    return T, R, ref


if __name__ == "__main__":
    fig9()
    fig10_11_12()
