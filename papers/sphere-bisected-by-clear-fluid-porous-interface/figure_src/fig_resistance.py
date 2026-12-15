"""Parametric figures of the resistance coefficients (P1-P8) from results/sweep_*.npz."""
import numpy as np
from common import plt, style, panel_label, save_csv, savefig, COL, FULL, HERE

RES = HERE.parent / "results"
A = np.load(RES / "sweep_alpha_lambda.npz")
B = np.load(RES / "sweep_alpha_betas.npz")
C = np.load(RES / "sweep_beta.npz")
al = A["alpha"]
LAMS = list(A["lam"])
BSS = list(B["beta_s"])
BET = list(A["beta"])          # [inf, 10, 1, 0.1]
iB = {b: i for i, b in enumerate(BET)}
SIX, EIGHT = 6 * np.pi, 8 * np.pi


def fb(b):
    return r"\infty" if np.isinf(b) else f"{b:g}"


def lam_curves(name, ib, norm):
    return {fr"$\lambda={l:g}$": A[name][j, :, ib] / norm for j, l in enumerate(LAMS)}


def bs_curves(name, ib, norm):
    """beta_s family at lam = 1 (computed with a uniform resolution over alpha)."""
    return {fr"$\beta_s={v:g}$": B[name][i, :, ib] / norm for i, v in enumerate(BSS)}


def two_panel(stem, x, panels, xlabel, ylabels, xscale="log", yscale=("log", "log"), legend_title=None,
              width=FULL, height=2.55, xname="alpha", hline=None):
    fig, axs = plt.subplots(1, 2, figsize=(width, height))
    for k, (ax, curves) in enumerate(zip(axs, panels)):
        for i, (lab, y) in enumerate(curves.items()):
            ax.plot(x, y, label=lab, **style(i))
        ax.set_xscale(xscale)
        ax.set_yscale(yscale[k])
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabels[k])
        ax.set_xlim(x[0], x[-1])
        if hline is not None:
            ax.axhline(hline, color="0.6", lw=0.5, ls=":")
        panel_label(ax, "ab"[k])
        save_csv(stem, "ab"[k], x, curves, xscale=xscale, yscale=yscale[k], xname=xname)
    if list(panels[0]) == list(panels[1]):
        h, l = axs[0].get_legend_handles_labels()
        fig.legend(h, l, loc="upper center", ncol=len(l), bbox_to_anchor=(0.5, 1.07), title=legend_title)
    else:
        for ax in axs:
            h, l = ax.get_legend_handles_labels()
            ax.legend(h, l, loc="lower center", ncol=3, bbox_to_anchor=(0.5, 1.02), fontsize=7, columnspacing=1.0,
                      handlelength=1.8)
    fig.tight_layout(w_pad=2.0)
    savefig(fig, stem)


ia, i1 = iB[np.inf], iB[1.0]
xa = r"$\alpha$"

# P1: normal translation vs alpha, lambda family; (a) no slip, (b) beta = 1
two_panel("fig_p1_normal_translation", al, [lam_curves("Knt", ia, SIX), lam_curves("Knt", i1, SIX)], xa,
          [r"$f_n$  ($\beta=\infty$)", r"$f_n$  ($\beta=1$)"])

# P2: f_n and f_p vs beta, alpha family (lam = 1)
bet = C["beta"][:-1]
cur_n = {fr"$\alpha={a:g}$": C["Knt"][j, :-1] / SIX for j, a in enumerate(C["alpha"])}
cur_p = {fr"$\alpha={a:g}$": C["Kpt"][j, :-1] / SIX for j, a in enumerate(C["alpha"])}
two_panel("fig_p2_slip", bet, [cur_n, cur_p], r"$\beta$", [r"$f_n$", r"$f_p$"], xname="beta")

# P3: parallel translation vs alpha, beta_s family (lam = 1); plotted relative to beta_s = 0
j0 = LAMS.index(1.0)
i0 = BSS.index(0.0)
rel_a = {k: v / (B["Kpt"][i0, :, ia] / SIX) for k, v in bs_curves("Kpt", ia, SIX).items()}
rel_b = {k: v / (B["Kpt"][i0, :, i1] / SIX) for k, v in bs_curves("Kpt", i1, SIX).items()}
two_panel("fig_p3_stress_jump", al, [rel_a, rel_b], xa,
          [r"$f_p/f_p|_{\beta_s=0}$  ($\beta=\infty$)", r"$f_p/f_p|_{\beta_s=0}$  ($\beta=1$)"],
          yscale=("linear", "linear"), hline=1.0)

# P4: in-plane rotation vs alpha, lambda family
two_panel("fig_p4_inplane_rotation", al, [lam_curves("Kpr", ia, EIGHT), lam_curves("Kpr", i1, EIGHT)], xa,
          [r"$g_p$  ($\beta=\infty$)", r"$g_p$  ($\beta=1$)"], yscale=("log", "linear"))

# P5: rotation coefficients vs beta, alpha family (lam = 1); (a) about the normal, (b) in-plane
cur_gn = {fr"$\alpha={a:g}$": C["Knr"][j, :-1] / EIGHT for j, a in enumerate(C["alpha"])}
cur_gp = {fr"$\alpha={a:g}$": C["Kpr"][j, :-1] / EIGHT for j, a in enumerate(C["alpha"])}
two_panel("fig_p5_normal_rotation", bet, [cur_gn, cur_gp], r"$\beta$", [r"$g_n$", r"$g_p$"], xname="beta")

# P6: rolling ratio Omega_y/U_x = -K^c/K_p^r of a torque-free sphere pushed along the interface (no slip):
# (a) lambda family (beta_s = 0), (b) beta_s family (lambda = 1)
roll_a = {fr"$\lambda={l:g}$": -A["Kc"][j, :, ia] / A["Kpr"][j, :, ia] for j, l in enumerate(LAMS)}
roll_b = {fr"$\beta_s={v:g}$": -B["Kc"][i, :, ia] / B["Kpr"][i, :, ia] for i, v in enumerate(BSS)}
two_panel("fig_p6_coupling", al, [roll_a, roll_b], xa,
          [r"$\Omega_y/U_x$  ($\beta_s=0$)", r"$\Omega_y/U_x$  ($\lambda=1$)"], yscale=("linear", "linear"), hline=0.0)

# P7: diffusivity anisotropy D_n/D_p vs alpha; (a) beta_s family (lam = 1, no slip), (b) lambda family
def anis(j, ib, src=A):
    Kt, Kr, Kc, Kn = src["Kpt"][j, :, ib], src["Kpr"][j, :, ib], src["Kc"][j, :, ib], src["Knt"][j, :, ib]
    Mp = Kr / (Kt * Kr - Kc ** 2)
    return (1 / Kn) / Mp
cur7a = {fr"$\beta_s={v:g}$": anis(i, ia, src=B) for i, v in enumerate(BSS)}
cur7b = {fr"$\lambda={l:g}$": anis(j, ia) for j, l in enumerate(LAMS)}
two_panel("fig_p7_anisotropy", al, [cur7a, cur7b], xa, [r"$D_n/D_p$  ($\lambda=1$, $\beta=\infty$)", r"$D_n/D_p$  ($\beta_s=0$, $\beta=\infty$)"],
          yscale=("linear", "linear"), hline=1.0)

# P8: share of the force carried by the porous hemisphere, lambda family (no slip)
cur8a = {fr"$\lambda={l:g}$": A["Knt_P"][j, :, ia] / A["Knt"][j, :, ia] for j, l in enumerate(LAMS)}
cur8b = {fr"$\lambda={l:g}$": A["Kpt_P"][j, :, ia] / A["Kpt"][j, :, ia] for j, l in enumerate(LAMS)}
two_panel("fig_p8_porous_share", al, [cur8a, cur8b], xa,
          [r"$K_{n,P}^t/K_n^t$", r"$K_{p,P}^t/K_p^t$"], yscale=("linear", "linear"), hline=0.5)
