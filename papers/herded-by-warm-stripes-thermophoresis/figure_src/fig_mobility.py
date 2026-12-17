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


# ---------------------------------------------------------------- P1, P2: lateral and normal drift, PSL, against kh
F = solver.brock_factor(5.7, 0.03)
for stem, j, lab in [("p1_lateral", 0, r"$f_x$"), ("p2_normal", 1, r"$f_z$")]:
    fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.5))
    ax, bx = axs
    Zp = np.geomspace(0.03, 4.0, 400)
    ptc = point_mobility(Zp, F, 1.0)[j]
    ax.plot(Zp, ptc, color="k", lw=0.7, ls=(0, (1, 1.5)), label="point particle")
    curves, dev = {}, {}
    for i, ka in enumerate(KA_SET):
        H, v = table_vs_H("A", ka=ka, kappa=5.7, Kn=0.03)
        Zf = ka * Hf
        yall = spline_log(H - 1, v[:, j], Hf - 1)
        y = np.where(Zf <= 4.0, yall, np.nan)
        ax.plot(Zf, y, **style(i), label=fr"$ka={ka:g}$")
        curves[f"ka={ka:g}"] = np.interp(Zp, Zf, y, left=np.nan, right=np.nan)
        d = yall - point_mobility(Zf, F, 1.0)[j]           # (b): departure from the point particle at equal kh
        bx.plot(Hf - 1, d, **style(i))
        dev[f"ka={ka:g}"] = d
    curves["point"] = ptc
    if j == 0:
        ax.axhline(0, color="0.6", lw=0.5)
    bx.axhline(0, color="0.6", lw=0.5)
    ax.set_xscale("log"); ax.set_xlim(Zp[0], Zp[-1])
    ax.set_xlabel(r"scaled height $kh$"); ax.set_ylabel(lab)
    bx.set_xscale("log"); bx.set_xlim(Hf[0] - 1, Hf[-1] - 1)
    bx.set_xlabel(r"gap $(h-a)/a$"); bx.set_ylabel(lab[:-1] + r"-" + lab[1:-1] + r"^{\mathrm{pt}}$")
    for a_, p_ in zip(axs, "ab"):
        panel_label(a_, p_)
    h, l = ax.get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=5, bbox_to_anchor=(0.5, 1.08), handlelength=2.2)
    fig.subplots_adjust(wspace=0.3)
    save_csv(stem, "a", Zp, curves, xname="kh")
    save_csv(stem, "b", Hf - 1, dev, xname="H-1")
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
    ax.plot(Hf - 1, y, **style(KAPPA_STYLE[kap]), label=kappa_label(kap))
    curves[f"kappa={kap:g}"] = y
ax.axhline(0, color="0.6", lw=0.5)
ax.set_xscale("log"); ax.set_xlim(Hf[0] - 1, Hf[-1] - 1)
ax.set_xlabel(r"gap $H-1$"); ax.set_ylabel(r"$f_\Omega$")
ax.legend(loc="best")
save_csv("p3_rotation", "a", Hf - 1, curves, xname="H-1")
savefig(fig, "p3_rotation")

# ---------------------------------------------------------------- P4: lateral drift at H = 3 against conductivity
# the motion is linear in beta: f_x = f_x(beta = 0) + beta [f_x(beta = 1) - f_x(beta = 0)]
kf = np.geomspace(0.1, 1e4, 400)
p1, v1 = rows("C", H=3.0, Kn=0.03)
p0, v0 = rows("C0", H=3.0, Kn=0.03)
o1, o0 = np.argsort(p1[:, 2]), np.argsort(p0[:, 2])
f1 = spline_log(p1[o1, 2], v1[o1, 0], kf)
f0 = spline_log(p0[o0, 2], v0[o0, 0], kf)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(FULL, 2.5))
curves, dev = {}, {}
for i, beta in enumerate((0.0, 0.5, 1.0, 1.5)):
    y = f0 + beta * (f1 - f0)
    ax.plot(kf, y, **style(i), label=fr"$\beta={beta:g}$")
    pt = point_mobility(0.6, solver.brock_factor(kf, 0.03), beta)[0]
    ax.plot(kf, pt, color=COLORS[i], lw=0.6, ls=(0, (1, 1.5)))
    bx.plot(kf, 100 * (y - pt), **style(i))                  # (b): wall-hindrance part of f_x at H = 3
    curves[f"beta={beta:g}"] = y
    curves[f"point beta={beta:g}"] = pt
    dev[f"beta={beta:g}"] = y - pt
    zc = np.where(np.diff(np.sign(y)) != 0)[0]
    if beta == 1.0 and len(zc):
        record("KappaReversal", kf[zc[0]], fmt="{:.1f}", desc="kappa where f_x(H=3, ka=0.2, Kn=0.03, beta=1) = 0")
for a_, p_ in ((ax, "a"), (bx, "b")):
    a_.axhline(0, color="0.6", lw=0.5)
    a_.set_xscale("log"); a_.set_xlim(kf[0], kf[-1])
    a_.set_xlabel(r"conductivity ratio $\kappa$")
    panel_label(a_, p_)
ax.set_ylabel(r"$f_x$ at $H=3$"); bx.set_ylabel(r"$10^2\,(f_x-f_x^{\mathrm{pt}})$ at $H=3$")
h, l = ax.get_legend_handles_labels()
fig.legend(h, l, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.08))
fig.subplots_adjust(wspace=0.3)
save_csv("p4_conductivity", "a", kf, curves, xname="kappa")
save_csv("p4_conductivity", "b", kf, dev, xname="kappa")
savefig(fig, "p4_conductivity")
record("CreepRatioThree", 100 * (f1 - f0)[0] / (point_mobility(0.6, 1.0, 1.0)[0] - point_mobility(0.6, 1.0, 0.0)[0]), fmt="{:.0f}",
       desc="creep part of f_x of the sphere as % of the point value, H = 3, ka = 0.2 (Faxen curvature term)")

# ---------------------------------------------------------------- P8: thermal stress slip, against Kn, H = 1.5
Knf = np.geomspace(0.005, 0.14, 300)
H8 = H_KNSWEEP[0]
fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.5))
for p, (ax, j, lab) in enumerate(zip(axs, (0, 1), (r"$f_x$", r"$f_z$"))):
    curves = {}
    for kap in (5.7, 53.0):
        for Ch in (0.0, 3.0):
            par, val = rows("D", H=H8, kappa=kap, Ch=Ch)
            o = np.argsort(par[:, 3])
            y = spline_log(par[o, 3], val[o, j], Knf)
            st = style(KAPPA_STYLE[kap])
            st["ls"] = "-" if Ch == 3.0 else "--"
            lbl = kappa_label(kap) + fr", $C_h={Ch:g}$"
            ax.plot(Knf, y, **st, label=lbl)
            curves[f"kappa={kap:g} Ch={Ch:g}"] = y
    ax.set_xscale("log"); ax.set_xlim(Knf[0], Knf[-1])
    ax.set_xlabel(r"Knudsen number $\mathrm{Kn}$"); ax.set_ylabel(lab)
    panel_label(ax, "ab"[p])
    save_csv("p8_stress_slip", "ab"[p], Knf, curves, xname="Kn")
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.08))
fig.subplots_adjust(wspace=0.28)
savefig(fig, "p8_stress_slip")
# numbers: effect of thermal stress slip on silica at Kn = 0.1, H = 1.5
for j, nm in ((0, "X"), (1, "Z")):
    vals = {}
    for Ch in (0.0, 3.0):
        par, val = rows("D", H=H8, kappa=53.0, Ch=Ch)
        o = np.argsort(par[:, 3])
        vals[Ch] = spline_log(par[o, 3], val[o, j], np.array([0.1]))[0]
    record(f"StressSlipSilica{nm}", 100 * (vals[3.0] - vals[0.0]) / abs(vals[0.0]), fmt="{:.0f}",
           desc=f"% change of f_{nm.lower()} from C_h=0 to 3, silica, Kn=0.1, H=1.5, ka=0.2")
