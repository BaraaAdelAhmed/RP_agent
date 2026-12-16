"""Figures P5-P7 (trap height, focus rate, critical settling ratio against ka) and T1 (trajectories)."""
from common import *
import solver
from dynamics import point_trap, point_streamfunction
from params import KA_TRAP, KA_DESIGN, KAPPA_SET, KN_SET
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


data = {(kap, 0.03): trap_curve(kap, 0.03) for kap in KAPPA_SET}
for Kn in (0.01, 0.1):
    data[(53.0, Kn)] = trap_curve(53.0, Kn)

# ---------------------------------------------------------------- P5: trap height
fig, ax = plt.subplots(figsize=(COL, 2.5))
curves = {}
for kap in KAPPA_SET:
    y = dense(data[(kap, 0.03)][:, 0])
    F = solver.brock_factor(kap, 0.03)
    ax.plot(kaf, y, **style(KAPPA_STYLE[kap]), label=fr"$\kappa={KAPPA_NAME[kap]}$")
    ax.axhline(point_trap(F, 1.0)["Zc"], color=COLORS[KAPPA_STYLE[kap]], lw=0.6, ls=(0, (1, 1.5)))
    curves[f"kappa={kap:g}"] = y
ax.plot(kaf, kaf, color="0.5", lw=0.6)                     # contact: h = a
ax.set_xscale("log"); ax.set_xlim(kaf[0], kaf[-1])
ax.set_xlabel(r"$ka$"); ax.set_ylabel(r"trap height $kh^*$")
ax.legend(loc="best")
save_csv("p5_trap_height", "a", kaf, curves, xname="ka")
savefig(fig, "p5_trap_height")

# ---------------------------------------------------------------- P6: focus rate
fig, ax = plt.subplots(figsize=(COL, 2.5))
curves = {}
for kap in KAPPA_SET:
    y = dense(data[(kap, 0.03)][:, 3])
    ax.plot(kaf, y, **style(KAPPA_STYLE[kap]), label=fr"$\kappa={KAPPA_NAME[kap]}$")
    curves[f"kappa={kap:g}"] = y
ax.axhline(0, color="0.6", lw=0.5)
ax.set_xscale("log"); ax.set_xlim(kaf[0], kaf[-1])
ax.set_xlabel(r"$ka$"); ax.set_ylabel(r"$\mathrm{tr}\,J/\sqrt{\det J}$ at $G=0.2$")
ax.legend(loc="best")
save_csv("p6_focus_rate", "a", kaf, curves, xname="ka")
savefig(fig, "p6_focus_rate")

# ---------------------------------------------------------------- P7: critical settling ratio and hot-line levitation
fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.5))
ca, cb = {}, {}
for kap in KAPPA_SET:
    st = style(KAPPA_STYLE[kap])
    y = dense(data[(kap, 0.03)][:, 1])
    axs[0].plot(kaf, y, **st, label=fr"$\kappa={KAPPA_NAME[kap]}$")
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
for kap, name in [(5.7, "PSL"), (53.0, "Silica"), (0.5, "Low"), (1000.0, "Alumina")]:
    d = data[(kap, 0.03)]
    Zc = point_trap(solver.brock_factor(kap, 0.03), 1.0)["Zc"]
    ok = np.isfinite(d[:, 0])
    rel = (d[ok, 0] - Zc) / Zc
    record(f"TrapShiftMax{name}", 100 * rel[np.argmax(abs(rel))], fmt="{:.0f}",
           desc=f"largest relative shift (%) of kh* from 1 - F, kappa = {kap}, ka <= 1")
    record(f"TrapKaMax{name}", KA_TRAP[ok].max(), fmt="{:.2f}", desc=f"largest tabulated ka with a centre, kappa={kap}")
i = int(np.argmin(abs(KA_TRAP - KA_DESIGN)))
record("GcDesignPSL", data[(5.7, 0.03)][i, 1], fmt="{:.3f}", desc="exact G_c, PSL, ka = 0.157")
record("FPSL", solver.brock_factor(5.7, 0.03), fmt="{:.2f}", desc="Brock factor with C_h = 3, PSL, Kn = 0.03")
record("FSilica", solver.brock_factor(53.0, 0.03), fmt="{:.3f}", desc="Brock factor with C_h = 3, silica, Kn = 0.03")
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
fig.subplots_adjust(hspace=0.12, wspace=0.06)
savefig(fig, "t1_trajectories")
record("GcDesignRatio", Gc / point_trap(F, 1.0)["Gc"], fmt="{:.3f}", desc="exact/point G_c, PSL, ka = 0.157")
