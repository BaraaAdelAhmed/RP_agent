"""Figures P1-P4 and P8: the exact mobility functions f_x, f_z, f_Omega (Section 5.2)."""
from common import *
import solver
from dynamics import point_mobility
from params import KA_SET, KAPPA_SET, KN_SET, H_KNSWEEP
from rp_agent.numbers import record

Hf = 1.0 + np.geomspace(0.03, 40.0, 400)


def table_vs_H(tag, **fix):
    par, val = rows(tag, **fix)
    o = np.argsort(par[:, 1])
    return par[o, 1], val[o]


# ---------------------------------------------------------------- P1, P2: lateral and normal drift, PSL
F = solver.brock_factor(5.7, 0.03)
for stem, j, lab, pt in [("p1_lateral", 0, r"$f_x\,e^{kh}$", lambda Z: point_mobility(Z, F, 1.0)[0]),
                         ("p2_normal", 1, r"$f_z\,e^{kh}$", lambda Z: point_mobility(Z, F, 1.0)[1])]:
    fig, ax = plt.subplots(figsize=(COL, 2.5))
    curves = {}
    for i, ka in enumerate(KA_SET):
        H, v = table_vs_H("A", ka=ka, kappa=5.7, Kn=0.03)
        y = spline_log(H - 1, v[:, j], Hf - 1) * np.exp(ka * Hf)
        ax.plot(Hf - 1, y, **style(i), label=fr"$ka={ka:g}$")
        ax.plot(Hf - 1, pt(ka * Hf) * np.exp(ka * Hf), color=COLORS[i], lw=0.6, ls=(0, (1, 1.5)))
        curves[f"ka={ka:g}"] = y
        curves[f"point ka={ka:g}"] = pt(ka * Hf) * np.exp(ka * Hf)
    ax.set_xscale("log"); ax.set_xlim(Hf[0] - 1, Hf[-1] - 1)
    ax.set_xlabel(r"gap $H-1$"); ax.set_ylabel(lab)
    ax.legend(loc="best", handlelength=2.2)
    save_csv(stem, "a", Hf - 1, curves, xname="H-1")
    savefig(fig, stem)

# numbers for the text: departure from the point particle at the wall, ka = 0.2
H, v = table_vs_H("A", ka=0.2, kappa=5.7, Kn=0.03)
Z = 0.2 * H
fxp, fzp = point_mobility(Z, F, 1.0)
record("FxContactRatio", v[0, 0] / fxp[0], fmt="{:.2f}", desc="f_x/f_x^point at H-1 = 0.03, ka = 0.2, PSL")
record("FzContactRatio", v[0, 1] / fzp[0], fmt="{:.2f}", desc="f_z/f_z^point at H-1 = 0.03, ka = 0.2, PSL")
i3 = np.argmin(abs(H - 3.0))
record("FxThreeRatio", v[i3, 0] / fxp[i3], fmt="{:.3f}", desc="f_x/f_x^point at H = 3, ka = 0.2, PSL")
record("FzThreeRatio", v[i3, 1] / fzp[i3], fmt="{:.3f}", desc="f_z/f_z^point at H = 3, ka = 0.2, PSL")

# ---------------------------------------------------------------- P3: rotation against H, four conductivities
fig, ax = plt.subplots(figsize=(COL, 2.5))
curves = {}
for kap in KAPPA_SET:
    H, v = table_vs_H("B", ka=0.3, kappa=kap, Kn=0.03)
    y = spline_log(H - 1, v[:, 2], Hf - 1)
    ax.plot(Hf - 1, y, **style(KAPPA_STYLE[kap]), label=fr"$\kappa={KAPPA_NAME[kap]}$")
    curves[f"kappa={kap:g}"] = y
ax.axhline(0, color="0.6", lw=0.5)
ax.set_xscale("log"); ax.set_xlim(Hf[0] - 1, Hf[-1] - 1)
ax.set_xlabel(r"gap $H-1$"); ax.set_ylabel(r"$f_\Omega$")
ax.legend(loc="best")
save_csv("p3_rotation", "a", Hf - 1, curves, xname="H-1")
savefig(fig, "p3_rotation")

# ---------------------------------------------------------------- P4: lateral drift at H = 3 against conductivity
kf = np.geomspace(0.1, 1e4, 400)
fig, ax = plt.subplots(figsize=(COL, 2.5))
curves = {}
for i, Kn in enumerate(KN_SET):
    par, val = rows("C", H=3.0, Kn=Kn)
    o = np.argsort(par[:, 2])
    y = spline_log(par[o, 2], val[o, 0], kf)
    ax.plot(kf, y, **style(i + 4), label=fr"$\mathrm{{Kn}}={Kn:g}$")
    pt = point_mobility(0.6, solver.brock_factor(kf, Kn), 1.0)[0]
    ax.plot(kf, pt, color=COLORS[i + 4], lw=0.6, ls=(0, (1, 1.5)))
    curves[f"Kn={Kn:g}"] = y
    curves[f"point Kn={Kn:g}"] = pt
ax.axhline(0, color="0.6", lw=0.5)
ax.set_xscale("log"); ax.set_xlim(kf[0], kf[-1])
ax.set_xlabel(r"conductivity ratio $\kappa$"); ax.set_ylabel(r"$f_x$ at $H=3$")
ax.legend(loc="best")
save_csv("p4_conductivity", "a", kf, curves, xname="kappa")
savefig(fig, "p4_conductivity")

# ---------------------------------------------------------------- P8: thermal stress slip, against Kn
Knf = np.geomspace(0.005, 0.14, 300)
fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.5))
for p, (ax, j, lab) in enumerate(zip(axs, (0, 1), (r"$f_x$", r"$f_z$"))):
    curves = {}
    for ih, H in enumerate(H_KNSWEEP):
        for kap in (5.7, 53.0):
            for Ch in (0.0, 3.0):
                par, val = rows("D", H=H, kappa=kap, Ch=Ch)
                o = np.argsort(par[:, 3])
                y = spline_log(par[o, 3], val[o, j], Knf)
                st = style(KAPPA_STYLE[kap])
                st["ls"] = "-" if Ch == 3.0 else "--"
                st["lw"] = 1.2 if H == H_KNSWEEP[0] else 0.7
                lbl = fr"$\kappa={kap:g}$, $C_h={Ch:g}$, $H={H:g}$"
                ax.plot(Knf, y, **st, label=lbl)
                curves[lbl.replace("$", "").replace("\\kappa", "kappa")] = y
    ax.set_xscale("log"); ax.set_xlim(Knf[0], Knf[-1])
    ax.set_xlabel(r"Knudsen number $\mathrm{Kn}$"); ax.set_ylabel(lab)
    panel_label(ax, "ab"[p])
    save_csv("p8_stress_slip", "ab"[p], Knf, curves, xname="Kn")
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.13))
savefig(fig, "p8_stress_slip")
