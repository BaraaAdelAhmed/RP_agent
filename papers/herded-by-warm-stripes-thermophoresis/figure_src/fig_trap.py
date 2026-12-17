"""Figures P5-P7 (trap height, focus rate, critical settling ratio against ka) and T1 (trajectories)."""
from common import *
import solver
from dynamics import point_trap, point_streamfunction
from params import KA_TRAP, KA_DESIGN, KAPPA_SET, KAPPA_HIGH, KN_SET
from rp_agent.numbers import record

kaf = np.geomspace(KA_TRAP[0], KA_TRAP[-1], 300)
GFOCUS = 0.2


def trap_curve(kappa, Kn):
    """Exact Z*, G_c and focus ratio at G = GFOCUS on the KA_TRAP grid (nan where there is no centre)."""
    out = []
    for ka in KA_TRAP:
        M = mobility(ka, kappa, Kn, tag="T")
        Zs = M.centre()
        if not np.isfinite(Zs):
            out.append((np.nan,) * 5); continue
        Gc = M.Gc()
        tr, ratio = M.focus_rate(GFOCUS) if GFOCUS < Gc else (np.nan, np.nan)
        out.append((Zs, Gc, tr, ratio, M.Glev(gap_min=max(0.03, Kn))[0]))
    return np.array(out)


def dense(y):
    ok = np.isfinite(y)
    yf = np.full_like(kaf, np.nan)
    if ok.sum() >= 4:
        inside = (kaf >= KA_TRAP[ok].min()) & (kaf <= KA_TRAP[ok].max())
        yf[inside] = spline_log(KA_TRAP[ok], y[ok], kaf[inside])
    return yf


data = {(kap, 0.03): trap_curve(kap, 0.03) for kap in KAPPA_SET + (KAPPA_HIGH,)}
for Kn in (0.01, 0.1):
    for kap in (5.7, 53.0):
        data[(kap, Kn)] = trap_curve(kap, Kn)

# ---------------------------------------------------------------- P5: trap height
fig, ax = plt.subplots(figsize=(COL, 2.5))
curves = {}
for kap in KAPPA_SET:
    y = dense(data[(kap, 0.03)][:, 0])
    F = solver.brock_factor(kap, 0.03)
    ax.plot(kaf, y, **style(KAPPA_STYLE[kap]), label=kappa_label(kap))
    ax.axhline(point_trap(F, 1.0)["Zc"], color=COLORS[KAPPA_STYLE[kap]], lw=0.6, ls=(0, (1, 1.5)))
    curves[f"kappa={kap:g}"] = y
ax.plot(kaf, kaf, color="0.5", lw=0.6)                     # contact: h = a
ax.set_xscale("log"); ax.set_xlim(kaf[0], kaf[-1])
ax.set_xlabel(r"$ka$"); ax.set_ylabel(r"trap height $kh^*$")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2)
save_csv("p5_trap_height", "a", kaf, curves, xname="ka")
savefig(fig, "p5_trap_height")

# ---------------------------------------------------------------- P6: focus rate
fig, ax = plt.subplots(figsize=(COL, 2.5))
curves = {}
for kap in KAPPA_SET:
    y = dense(data[(kap, 0.03)][:, 3])
    ax.plot(kaf, y, **style(KAPPA_STYLE[kap]), label=kappa_label(kap))
    curves[f"kappa={kap:g}"] = y
ax.axhline(0, color="0.6", lw=0.5)
ax.set_xscale("log"); ax.set_xlim(kaf[0], kaf[-1])
ax.set_xlabel(r"$ka$"); ax.set_ylabel(r"$\mathrm{tr}\,J/\sqrt{\det J}$ at $G=0.2$")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=2)
save_csv("p6_focus_rate", "a", kaf, curves, xname="ka")
savefig(fig, "p6_focus_rate")

# ---------------------------------------------------------------- P7: critical settling ratio and hot-line levitation
fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.5))
ca, cb = {}, {}
for kap in KAPPA_SET:
    st = style(KAPPA_STYLE[kap])
    y = dense(data[(kap, 0.03)][:, 1])
    axs[0].plot(kaf, y, **st, label=kappa_label(kap))
    axs[0].axhline(point_trap(solver.brock_factor(kap, 0.03), 1.0)["Gc"], color=st["color"], lw=0.6,
                   ls=(0, (1, 1.5)))
    ca[f"kappa={kap:g}"] = y
    y = dense(data[(kap, 0.03)][:, 4])
    axs[1].plot(kaf, y, **st)
    cb[f"kappa={kap:g}"] = y
for ax, lab, p in ((axs[0], r"critical settling ratio $G_c$", "a"), (axs[1], r"levitation limit $G_\ell$", "b")):
    ax.set_xscale("log"); ax.set_xlim(kaf[0], kaf[-1]); ax.set_xlabel(r"$ka$"); ax.set_ylabel(lab)
    panel_label(ax, p)
axs[1].set_yscale("log")
axs[1].yaxis.set_major_locator(matplotlib.ticker.FixedLocator([0.3, 0.5, 1, 2, 3, 5]))
axs[1].yaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter("%g"))
axs[1].yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.08))
fig.subplots_adjust(wspace=0.3)
save_csv("p7_critical_settling", "a", kaf, ca, xname="ka")
save_csv("p7_critical_settling", "b", kaf, cb, yscale="log", xname="ka")
savefig(fig, "p7_critical_settling")
i = int(np.argmin(abs(KA_TRAP - KA_DESIGN)))
gk = [data[(53.0, Kn)][i, 1] for Kn in KN_SET]
record("GcKnSpread", 100 * (max(gk) - min(gk)) / np.mean(gk), fmt="{:.1f}",
       desc="% spread of G_c over Kn = 0.01-0.1, silica, ka = 0.157")
record("GlevDesignPSL", data[(5.7, 0.03)][i, 4], fmt="{:.2f}", desc="levitation limit G_l, PSL, ka = 0.157")
record("GlevDesignSilica", data[(53.0, 0.03)][i, 4], fmt="{:.2f}", desc="levitation limit G_l, silica, ka = 0.157")
record("GcDesignSilica", data[(53.0, 0.03)][i, 1], fmt="{:.3f}", desc="exact G_c, silica, ka = 0.157")

# numbers: largest shift of the trap from the point-particle height, and G_c at the design size
for kap, name in [(5.7, "PSL"), (53.0, "Silica"), (0.5, "Low"), (2.0, "Two"), (1000.0, "Alumina")]:
    d = data[(kap, 0.03)]
    Zc = point_trap(solver.brock_factor(kap, 0.03), 1.0)["Zc"]
    ok = np.isfinite(d[:, 0])
    rel = (d[ok, 0] - Zc) / Zc
    record(f"TrapShiftMax{name}", 100 * rel[np.argmax(abs(rel))], fmt="{:.0f}",
           desc=f"largest relative shift (%) of kh* from 1 - F, kappa = {kap}, ka <= 1")
    record(f"TrapKaMax{name}", KA_TRAP[ok].max(), fmt="{:.2f}", desc=f"largest tabulated ka with a centre, kappa={kap}")
    yd = dense(d[:, 0]); okd = np.isfinite(yd)
    big = np.abs(yd[okd] - Zc) / Zc > 0.10
    record(f"TrapKaTen{name}", kaf[okd][np.argmax(big)] if big.any() else np.nan, fmt="{:.2f}",
           desc=f"smallest ka at which kh* departs from 1 - F/beta by 10 %, kappa = {kap}")
    fr = dense(d[:, 3])
    j = int(np.argmin(abs(kaf - KA_DESIGN)))
    record(f"FocusDesign{name}", fr[j], fmt="{:.3f}", desc=f"tr J/sqrt(det J) at G = 0.2, ka = 0.157, kappa = {kap}")
    record(f"OrbitsEfold{name}", 1.0 / (np.pi * abs(fr[j])), fmt="{:.0f}",
           desc=f"orbits per e-fold of contraction toward the focus, G = 0.2, ka = 0.157, kappa = {kap}")
i = int(np.argmin(abs(KA_TRAP - KA_DESIGN)))
record("GcDesignPSL", data[(5.7, 0.03)][i, 1], fmt="{:.3f}", desc="exact G_c, PSL, ka = 0.157")
record("FPSL", solver.brock_factor(5.7, 0.03), fmt="{:.2f}", desc="Brock factor with C_h = 3, PSL, Kn = 0.03")
record("FSilica", solver.brock_factor(53.0, 0.03), fmt="{:.3f}", desc="Brock factor with C_h = 3, silica, Kn = 0.03")
record("FLow", solver.brock_factor(0.5, 0.03), fmt="{:.2f}", desc="Brock factor with C_h = 3, kappa = 0.5, Kn = 0.03")
record("FAlumina", solver.brock_factor(1000.0, 0.03), fmt="{:.3f}", desc="Brock factor with C_h = 3, kappa = 1000, Kn = 0.03")
record("GcPointPSL", point_trap(solver.brock_factor(5.7, 0.03), 1.0)["Gc"], fmt="{:.3f}", desc="point G_c, PSL")
record("ZsDesignPSL", data[(5.7, 0.03)][i, 0], fmt="{:.3f}", desc="exact kh*, PSL, ka = 0.157")
record("ZcPointPSL", point_trap(solver.brock_factor(5.7, 0.03), 1.0)["Zc"], fmt="{:.3f}", desc="point kh*, PSL")

# ---------------------------------------------------------------- T1: trajectories, PSL, ka = 0.157
ka, kap, Kn = KA_DESIGN, 5.7, 0.03
F = solver.brock_factor(kap, Kn)
M = mobility(ka, kap, Kn, tag="T")
Zs, Gc = M.centre(), M.Gc()
Zmin = ka * M.Hmin
Xg = np.linspace(-np.pi, np.pi, 361)
Zg = np.linspace(Zmin, 3.0, 300)
XX, ZZ = np.meshgrid(Xg, Zg)

fig, axs = plt.subplots(2, 2, figsize=(FULL, 4.6), sharex=True, sharey=True)
axs = axs.ravel()
wall = dict(color="0.35", lw=0.0)


def frame(ax, lab):
    ax.axhspan(0, Zmin, color="0.88", lw=0)
    ax.set_xlim(-np.pi, np.pi); ax.set_ylim(0, 3.0)
    ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
    ax.set_xticklabels([r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
    panel_label(ax, lab)


# (a) point particle, G = 0
P = point_streamfunction(XX, ZZ, F, 1.0)
lev = np.linspace(-np.exp(F - 1), np.exp(F - 1), 23)[1:-1]
axs[0].contour(XX, ZZ, P, levels=lev, colors=COLORS[0], linewidths=0.6, linestyles="solid")
axs[0].contour(XX, ZZ, P, levels=[-F, F], colors="k", linewidths=1.0, linestyles="solid")
axs[0].plot([0, np.pi], [1 - F, 1 - F], "k+", ms=6)
frame(axs[0], "a")

# (b) exact, G = 0: level sets of the first integral, checked against integrated orbits
Ig = np.array([[M.first_integral(x, z) for x in Xg[::4]] for z in Zg[::3]])
XXc, ZZc = np.meshgrid(Xg[::4], Zg[::3])
Iwall = np.max(np.abs([M.first_integral(x, Zmin * 1.0001) for x in np.linspace(-np.pi, np.pi, 181)]))
lev = np.linspace(-0.98, 0.98, 23)
axs[1].contour(XXc, ZZc, Ig, levels=lev, colors=COLORS[0], linewidths=0.6, linestyles="solid")
axs[1].contour(XXc, ZZc, Ig, levels=[-Iwall, Iwall], colors="k", linewidths=1.0, linestyles="solid")
closure = []
for z0 in (Zs + 0.25, Zs + 0.6):
    sol = M.trajectory(0.0, z0, G=0.0, tmax=400.0)
    I0 = M.first_integral(0.0, z0)
    It = np.array([M.first_integral(x, z) for x, z in sol.y.T[::50]])
    closure.append(np.max(abs(It - I0)) / abs(I0))
    axs[1].plot(sol.y[0], sol.y[1], color=COLORS[1], lw=0.8, ls="--")
axs[1].plot([0, np.pi], [Zs, Zs], "k+", ms=6)
frame(axs[1], "b")
record("FirstIntegralDrift", max(closure), fmt="{:.0e}", desc="largest relative drift of I along integrated orbits")


# (c) exact, G = 0.5 G_c: spirals;  (d) G = 1.2 G_c: deposition
def bundle(ax, G, starts, tmax):
    for x0, z0 in starts:
        sol = M.trajectory(x0, z0, G=G, tmax=tmax)
        X = np.mod(sol.y[0] + np.pi, 2 * np.pi) - np.pi
        br = np.where(abs(np.diff(X)) > np.pi)[0] + 1
        for seg_x, seg_z in zip(np.split(X, br), np.split(sol.y[1], br)):
            ax.plot(seg_x, seg_z, color=COLORS[0], lw=0.6)
        ax.plot(x0, z0, "o", color=COLORS[1], ms=2.5)
        if sol.status == 1:
            ax.plot(X[-1], sol.y[1][-1], "v", color="k", ms=3)


starts = [(x, z) for x in np.linspace(-np.pi, np.pi, 9)[:-1] for z in (0.6, 1.4, 2.4)]
bundle(axs[2], 0.5 * Gc, starts, 300.0)
frame(axs[2], "c")
bundle(axs[3], 1.2 * Gc, starts, 300.0)
eq = [z for z, stable in M.hotline(1.2 * Gc) if stable]
if eq:
    axs[3].plot([np.pi / 2], [eq[0]], "k+", ms=6)
    record("ZeDesignPSL", eq[0], fmt="{:.2f}", desc="height kh of the hot-line node, PSL, ka = 0.157, G = 1.2 G_c")
    record("HeDesignPSL", eq[0] / ka, fmt="{:.2f}", desc="H of the hot-line node, PSL, ka = 0.157, G = 1.2 G_c")
frame(axs[3], "d")
for ax in axs[2:]:
    ax.set_xlabel(r"phase $kx$")
for ax in axs[::2]:
    ax.set_ylabel(r"height $kh$")
fig.subplots_adjust(hspace=0.2, wspace=0.06)
savefig(fig, "t1_trajectories")
record("GcDesignRatio", Gc / point_trap(F, 1.0)["Gc"], fmt="{:.3f}", desc="exact/point G_c, PSL, ka = 0.157")

# ---------------------------------------------------------------- Brownian spread of a particle held in the focus
# Design particle: PSL, a = 2.5 um (ka = 0.157 on a 100 um array), A = 1 K, air at 300 K. The mobility tables at
# Kn = 0.03 are used (the mean free path 0.068 um gives Kn = 0.027). For an attracting focus the amplitude decays at
# |tr J|/2 in units of k U_ref, so a particle diffusing with coefficient D spreads to a stationary rms distance of
# about sqrt(2 k D / (|tr J| U_ref)) / k from the focus.
T0, mu, nu, kB, g = 300.0, 1.85e-5, 1.85e-5 / 1.177, 1.380649e-23, 9.81
a_d, L_d, A_d, rho_p = 2.5e-6, 100e-6, 1.0, 1050.0
k_d = 2 * np.pi / L_d
lam = solver.COEF["Cm"] * 0.03
mob = (1 + 3 * lam) / (1 + 2 * lam)
D = kB * T0 * mob / (6 * np.pi * mu * a_d)
Uref = solver.COEF["Cs"] * nu * A_d * k_d / T0
vs = 2 * (rho_p - 1.177) * g * a_d**2 * mob / (9 * mu)
G_d = vs / Uref
M = mobility(k_d * a_d, 5.7, 0.03, tag="T")
tr_d, _ = M.focus_rate(G_d)
record("PeriodDesign", L_d * 1e6, fmt="{:.0f}", desc="heater period (um) of the design array")
record("GDesignOneK", G_d, fmt="{:.2f}", desc="settling ratio of the design PSL particle (a = 2.5 um) at A = 1 K, 100 um array")
record("PeDesign", Uref / (k_d * D), fmt="{:.0f}", desc="Brownian Peclet number U_ref/(kD), design particle, A = 1 K")
record("BrownRmsDesign", np.sqrt(2 * k_d * D / (abs(tr_d) * Uref)) / k_d * 1e6, fmt="{:.2f}",
       desc="rms Brownian distance (um) from the focus, design PSL particle, A = 1 K")
# Brownian spread about the hot-line node at G = 1.2 G_c (exact model, design particle). Linearised about
# (pi/2, Z_e): dX/dtau = -f_x(Z_e) (X - pi/2) and dZ/dtau = G m (f_z/m)'(Z_e) (Z - Z_e); in the normal direction the
# wall reduces the diffusivity and the relaxation rate by the same factor m, which cancels, and in the lateral one the
# unbounded diffusivity is used, which overestimates the spread.
if eq:
    Ze = eq[0]
    Gn = 1.2 * Gc
    sx = M("fx", Ze)
    sz = Gn * M("m", Ze) * (M.dZ("fz", Ze) / M("fz", Ze) - M.dZ("m", Ze) / M("m", Ze))
    # convert to the design array: the scaled rates are per unit k U_ref
    rx = np.sqrt(k_d * D / (abs(sx) * Uref)) / k_d * 1e6
    rz = np.sqrt(k_d * D / (abs(sz) * Uref / M("m", Ze))) / k_d * 1e6
    record("NodeRmsX", rx, fmt="{:.2f}", desc="lateral rms Brownian distance (um) at the hot-line node, PSL design, A = 1 K")
    record("NodeRmsZ", rz, fmt="{:.2f}", desc="normal rms Brownian distance (um) at the hot-line node, PSL design, A = 1 K")
    record("NodeGapMicron", (Ze / k_d - a_d) * 1e6, fmt="{:.2f}", desc="gap (um) at the hot-line node, PSL design, G = 1.2 G_c")
    print("node", Ze, sx, sz, rx, rz, (Ze / k_d - a_d) * 1e6)
record("ZsDesignMicron", data[(5.7, 0.03)][int(np.argmin(abs(KA_TRAP - KA_DESIGN))), 0] / k_d * 1e6, fmt="{:.1f}",
       desc="trap height (um) of the design PSL particle above a 100 um array")
record("ZcPointLow", point_trap(solver.brock_factor(0.5, 0.03), 1.0)["Zc"], fmt="{:.2f}", desc="point kh*, kappa = 0.5")
gl, gc = dense(data[(53.0, 0.03)][:, 4]), dense(data[(53.0, 0.03)][:, 1])
opened = np.isfinite(gl) & (gl > 1.01 * gc)
record("LevOpenSilica", kaf[np.argmax(opened)], fmt="{:.2f}", desc="smallest ka with G_l > 1.01 G_c, silica")
record("LevOpenSilicaMicron", kaf[np.argmax(opened)] / k_d * 1e6, fmt="{:.1f}", desc="radius (um) at which the silica levitation band opens, 100 um array")
Mp = mobility(KA_DESIGN, 5.7, 0.03, tag="T")
Gl, Zl = Mp.Glev(gap_min=0.03)
# dependence of the PSL levitation limit on the smallest admitted gap (the limit is attained at the cut-off)
for tag, gm in (("Tenth", 0.1), ("Fifth", 0.2)):
    record(f"GlPSLGap{tag}", Mp.Glev(gap_min=gm)[0], fmt="{:.2f}", desc=f"G_l, PSL, ka = 0.157, gaps below {gm} a excluded")
    record(f"GlLowGap{tag}", mobility(KA_DESIGN, 0.5, 0.03, tag="T").Glev(gap_min=gm)[0], fmt="{:.2f}",
           desc=f"G_l, kappa = 0.5, ka = 0.157, gaps below {gm} a excluded")


# ---------------------------------------------------------------- Table 4: trap properties at the design size ka = 0.157
# columns: F, point kh*, exact kh*, point G_c, exact G_c, G_l, tr J/sqrt(det J) at G = 0.2, and the orbit frequency
# sqrt(det J) at G = 0 divided by the point value beta exp(-Z_c)
T4_ROWS = [((0.5, 0.03), "Low"), ((2.0, 0.03), "Two"), ((5.7, 0.03), "PSL"), ((53.0, 0.03), "Silica"),
           ((1000.0, 0.03), "Alumina"), ((5.7, 0.01), "PSLKnLo"), ((5.7, 0.1), "PSLKnHi"),
           ((53.0, 0.01), "SilicaKnLo"), ((53.0, 0.1), "SilicaKnHi")]
for (kap, Kn), nm in T4_ROWS:
    F = solver.brock_factor(kap, Kn)
    pt = point_trap(F, 1.0)
    M = mobility(KA_DESIGN, kap, Kn, tag="T")
    Zs = M.centre()
    det0 = -M.dZ("fx", Zs) * M("fz", Zs)
    vals = dict(F=(F, "{:.3f}"), Zpt=(pt["Zc"], "{:.3f}"), Zs=(Zs, "{:.3f}"), Gpt=(pt["Gc"], "{:.3f}"),
                Gc=(M.Gc(), "{:.3f}"), Gl=(M.Glev(gap_min=max(0.03, Kn))[0], "{:.3f}"),
                Foc=(M.focus_rate(GFOCUS)[1], "{:.4f}"), Freq=(np.sqrt(det0) / np.exp(-pt["Zc"]), "{:.3f}"))
    for col, (v, fmt) in vals.items():
        record(f"Tfour{col}{nm}", v, fmt=fmt, desc=f"Table 4 {col}, kappa = {kap}, Kn = {Kn}, ka = 0.157")
