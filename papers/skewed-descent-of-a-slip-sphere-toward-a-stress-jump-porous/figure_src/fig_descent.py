"""Figs. 9-12: trajectories, approach angle, contact time, final approach angle and the mobility-permeability map."""
import numpy as np
from common import plt, FULL, COL, style, panel_label, save_csv, savefig, MARKERS, COLORS
import derived

A_MAP = [0.3, 1.0, 3.0, 10.0, 30.0, 100.0]
K_MAP = [0.0, 0.1, 1.0, 10.0, 100.0, float('inf')]


def lab_inf(sym, v):
    return r"$%s=%s$" % (sym, "\\infty" if np.isinf(v) else f"{v:g}")


def fig9():
    c = derived.Curves("alpha=10.0")
    w = derived.Curves("alpha=inf")
    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.6))
    ax = axs[0]
    cur = {}
    for i, th in enumerate([15, 30, 45, 60, 75]):
        e, x = c.path(np.radians(th))
        ax.plot(x, e, label=r"$\theta=%d^\circ$" % th, **style(i))
        e2, x2 = w.path(np.radians(th))
        ax.plot(x2, e2, color=style(i)["color"], ls=(0, (1, 1.5)), lw=0.9)
        cur[f"theta={th}"] = x
        cur[f"theta={th} wall"] = np.interp(e, e2, x2)
    ax.set_yscale("log"); ax.set_xscale("symlog", linthresh=1.0)
    ax.set_xlabel(r"$x$"); ax.set_ylabel(r"$\varepsilon$")
    ax.set_ylim(derived.EPS_C, derived.EPS_0)
    ax.legend(loc="lower left", ncol=1)
    panel_label(axs[0], "a")
    save_csv("fig9_trajectories", "a", e, cur, xscale="log", xname="eps")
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
            T[i, j] = c.contact_time()
            R[i, j] = c.fn(derived.EPS_C) / c.ft(derived.EPS_C)
    return T, R


def fig10_11_12():
    T, R = tc_grid()
    ref = derived.Curves("solid,alpha=inf").contact_time()
    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.6))
    cur = {}
    for i, k in enumerate(K_MAP):
        if k == 100.0:
            continue
        axs[0].plot(A_MAP, T[i], marker=MARKERS[i], ms=3.5, label=lab_inf(r"\kappa", k), **style(i))
        cur[lab_inf("kappa", k)] = T[i]
    axs[0].set_xscale("log"); axs[0].set_xlabel(r"$\alpha$"); axs[0].set_ylabel(r"$T_c\cos\theta$")
    axs[0].legend(loc="upper left", fontsize=7)
    save_csv("fig10_contact_time", "a", np.array(A_MAP), cur, xname="alpha")
    cur = {}
    kx = np.array([1e-2, 0.1, 1.0, 10.0, 100.0, 1e3])   # kappa = 0 and inf drawn at the ends of the log axis
    for j, a in enumerate(A_MAP):
        if a in (0.3, 100.0):
            continue
        axs[1].plot(kx, T[:, j], marker=MARKERS[j], ms=3.5, label=lab_inf(r"\alpha", a), **style(j))
        cur[lab_inf("alpha", a)] = T[:, j]
    axs[1].set_xscale("log"); axs[1].set_xlabel(r"$\kappa$"); axs[1].set_ylabel(r"$T_c\cos\theta$")
    axs[1].set_xticks(kx); axs[1].set_xticklabels(["0", "0.1", "1", "10", "100", r"$\infty$"])
    axs[1].legend(loc="upper left", fontsize=7)
    save_csv("fig10_contact_time", "b", kx, cur, xname="kappa")
    panel_label(axs[0], "a"); panel_label(axs[1], "b")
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
    for n, i in ((0, 0), (2, 2), (5, 5)):
        axs[1].plot(A_MAP, R[n], marker=MARKERS[i], ms=3.5, label=lab_inf(r"\kappa", K_MAP[n]), **style(i))
        cur[lab_inf("kappa", K_MAP[n])] = R[n]
    axs[1].set_xscale("log"); axs[1].set_xlabel(r"$\alpha$")
    axs[1].set_ylabel(r"$\tan\varphi_0/\tan\theta$")
    axs[1].legend(loc="upper left")
    save_csv("fig11_final_angle", "b", np.array(A_MAP), cur, xname="alpha")
    panel_label(axs[0], "a"); panel_label(axs[1], "b")
    fig.tight_layout(w_pad=2.0)
    savefig(fig, "fig11_final_angle")

    fig, ax = plt.subplots(figsize=(COL, 2.8))
    M = T / ref
    im = ax.pcolormesh(np.arange(len(A_MAP) + 1), np.arange(len(K_MAP) + 1), M, cmap="Greys", vmin=0, vmax=1)
    for i in range(len(K_MAP)):
        for j in range(len(A_MAP)):
            ax.text(j + 0.5, i + 0.5, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=6.5,
                    color="white" if M[i, j] > 0.55 else "black")
    ax.set_xticks(np.arange(len(A_MAP)) + 0.5); ax.set_xticklabels([f"{a:g}" for a in A_MAP])
    ax.set_yticks(np.arange(len(K_MAP)) + 0.5)
    ax.set_yticklabels([("$\\infty$" if np.isinf(k) else f"{k:g}") for k in K_MAP])
    ax.set_xlabel(r"$\alpha$"); ax.set_ylabel(r"$\kappa$")
    fig.colorbar(im, ax=ax, label=r"$T_c/T_c^{\mathrm{ref}}$", fraction=0.05, pad=0.03)
    fig.tight_layout()
    savefig(fig, "fig12_map")
    return T, R, ref


if __name__ == "__main__":
    fig9()
    fig10_11_12()
