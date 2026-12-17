"""Figures N1 (settling mobility and the ratio f_z/M against the gap) and N2 (equilibrium heights against G/G_c)."""
from common import *
import solver
from params import KA_DESIGN, KAPPA_SET, KN_SET
from rp_agent.numbers import record
sys.path.insert(0, str(ROOT / "tests"))
from test_solver import brenner

d = mob()
Hg = d["H_GRID"]
Hf = 1.0 + np.geomspace(Hg[0] - 1, Hg[-1] - 1, 400)

# ---------------------------------------------------------------- N1
fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(FULL, 2.45), gridspec_kw=dict(width_ratios=[1.15, 1.15, 0.8]))
ca, cb = {}, {}
for i, Kn in enumerate(KN_SET):
    y = spline_log(Hg - 1, d[f"m_{Kn}"], Hf - 1)
    ax.plot(Hf - 1, y, color=COLORS[4 + i], ls=("-", "--", "-.")[i], label=fr"$\mathrm{{Kn}}={Kn:g}$")
    ca[f"Kn={Kn:g}"] = y
yb = np.array([1.0 / brenner(H) for H in Hf])
ax.plot(Hf - 1, yb, color="k", lw=0.7, ls=(0, (1, 1.5)), label="no slip (Brenner)")
ca["Brenner"] = yb
# asymptotes: Lorentz's reflection far from the wall, 1 - M ~ (9/8)(1 + 2 lam)/[(1 + 3 lam) H] (Kn = 0.03), and the
# lubrication limit M ~ (h - a)/a of a no-slip sphere near contact (Brenner 1961)
lam3 = solver.COEF["Cm"] * 0.03
far = Hf > 2.5
yl = 1 - 9 / 8 * (1 + 2 * lam3) / (1 + 3 * lam3) / Hf[far]
cc = {}
for i, Kn in enumerate(KN_SET):
    lk = solver.COEF["Cm"] * Kn
    yk = spline_log(Hg - 1, d[f"m_{Kn}"], Hf - 1)
    cx.plot(Hf[far], Hf[far] * (1 - yk[far]), color=COLORS[4 + i], ls=("-", "--", "-.")[i])
    cx.axhline(9 / 8 * (1 + 2 * lk) / (1 + 3 * lk), color=COLORS[4 + i], lw=0.7, ls=":")
    cc[f"Kn={Kn:g}"] = np.where(far, Hf * (1 - yk), np.nan)
cx.set_xscale("log"); cx.set_xlim(2.5, Hf[-1])
cx.xaxis.set_major_locator(matplotlib.ticker.FixedLocator([3, 10, 30]))
cx.xaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter("%g"))
cx.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
cx.set_xlabel(r"height $H$"); cx.set_ylabel(r"$H(1-M)$")
panel_label(cx, "c")
near = Hf - 1 < 0.3
ax.plot(Hf[near] - 1, Hf[near] - 1, color="0.45", lw=1.0, ls=(0, (1, 2.5)), label="lubrication")
ca["Lorentz"] = np.where(far, 1 - 9 / 8 * (1 + 2 * lam3) / (1 + 3 * lam3) / Hf, np.nan)
mt = d["m_0.03"]
record("LorentzErr", abs((1 - mt[-1]) / (9 / 8 * (1 + 2 * lam3) / (1 + 3 * lam3) / Hg[-1]) - 1), fmt="{:.0e}",
       desc="relative departure of 1 - M from Lorentz's value at the largest height, Kn = 0.03")
record("LorentzH", Hg[-1], fmt="{:.0f}", desc="largest height of the tables")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(Hf[0] - 1, Hf[-1] - 1); ax.set_ylim(0.02, 1.3)
ax.yaxis.set_major_locator(matplotlib.ticker.FixedLocator([0.02, 0.05, 0.1, 0.2, 0.5, 1]))
ax.yaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter("%g"))
ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
ax.set_xlabel(r"gap $(h-a)/a$"); ax.set_ylabel(r"settling mobility $M$")
ax.legend(loc="lower right", handlelength=2.2, fontsize=6.5)
panel_label(ax, "a")
for kap in KAPPA_SET:
    M = mobility(KA_DESIGN, kap, 0.03, tag="T")
    Hm = Hf[(Hf >= M.Hmin) & (Hf <= M.Hmax)]
    q = M("fz", KA_DESIGN * Hm) / M("m", KA_DESIGN * Hm)
    bx.plot(Hm - 1, q, **style(KAPPA_STYLE[kap]), label=kappa_label(kap))
    Zs = M.centre()
    bx.plot(Zs / KA_DESIGN - 1, M.Gc(), "o", color=COLORS[KAPPA_STYLE[kap]], ms=3.5, mfc="white")
    cb[f"kappa={kap:g}"] = np.interp(Hf, Hm, q, left=np.nan, right=np.nan)
bx.set_xscale("log"); bx.set_xlim(Hf[0] - 1, KA_DESIGN ** -1 * 2.6 - 1)
bx.set_xlabel(r"gap $(h-a)/a$"); bx.set_ylabel(r"$f_z/M$ at $ka=0.157$")
bx.legend(loc="upper right")
panel_label(bx, "b")
fig.subplots_adjust(wspace=0.42)
save_csv("n1_settling", "a", Hf - 1, ca, yscale="log", xname="H-1")
save_csv("n1_settling", "b", Hf - 1, cb, xname="H-1")
save_csv("n1_settling", "c", Hf, cc, xname="H")
savefig(fig, "n1_settling")
for Kn, nm in zip(KN_SET, ("Lo", "Mid", "Hi")):
    record(f"MContact{nm}", d[f"m_{Kn}"][0], fmt="{:.3f}", desc=f"settling mobility M at gap {Hg[0] - 1:.2f}, Kn = {Kn}")
record("MContactNoSlip", 1.0 / brenner(Hg[0]), fmt="{:.3f}", desc=f"Brenner settling mobility at gap {Hg[0] - 1:.2f}")

# ---------------------------------------------------------------- N2: equilibrium heights against G/G_c
fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.6), sharey=True)
from matplotlib.lines import Line2D
for j, (kap, name) in enumerate(((5.7, "PSL"), (53.0, "silica"))):
    ax = axs[j]
    M = mobility(KA_DESIGN, kap, 0.03, tag="T")
    Zs, Gc = M.centre(), M.Gc()
    Zmin = KA_DESIGN * (1 + max(0.03, 0.03))
    Z = np.linspace(Zmin, 2.6, 1500)
    g = M("fz", Z) / M("m", Z) / Gc                               # hot-line branch: G/G_c = (f_z/M)(Z)/G_c
    slope = np.gradient(np.log(M("fz", Z) / M("m", Z)), Z)
    stable = (M("fx", Z) > 0) & (slope < 0)
    for mask, ls, lab in ((stable, "-", "hot-line node (stable)"), (~stable, "--", "hot-line saddle (unstable)")):
        yy = np.where(mask, Z, np.nan)
        ax.plot(g, yy, color=COLORS[KAPPA_STYLE[kap]], ls=ls, lw=1.2, label=lab)
    ax.plot([0, 1], [Zs, Zs], color="k", lw=1.6, label=r"focus at $kh^*$")
    ax.plot([1], [Zs], "o", color="k", ms=3.5, mfc="white")
    ax.axhspan(0, Zmin, color="0.88", lw=0)
    ax.axvline(1, color="0.6", lw=0.5)
    ax.set_xlim(0, (4.5, 1.4)[j]); ax.set_ylim(0, 2.6)
    ax.set_xlabel(r"settling ratio $G/G_c$")
    ax.text(0.97, 0.92, name, transform=ax.transAxes, ha="right", fontsize=8.5)
    panel_label(ax, "ab"[j])
    save_csv("n2_equilibria", "ab"[j], Z, {"G/Gc": g, "stable": stable.astype(float)}, xscale="linear", xname="kh")
    k = np.where(np.diff(stable.astype(int)) != 0)[0]
    if name == "silica" and len(k):
        record("FoldSilicaG", g[k[0]], fmt="{:.2f}", desc="G/G_c at the lower fold of the silica hot-line branch")
axs[0].set_ylabel(r"equilibrium height $kh$")
h = [Line2D([], [], color="0.3", lw=1.2), Line2D([], [], color="0.3", lw=1.2, ls="--"), Line2D([], [], color="k", lw=1.6)]
l = ["hot-line node (stable)", "hot-line saddle (unstable)", r"focus at $kh^*$ ($G<G_c$)"]
fig.legend(h, l, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.08))
fig.subplots_adjust(wspace=0.08)
savefig(fig, "n2_equilibria")
