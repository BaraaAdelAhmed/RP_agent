"""Regime map in the (lambda, alpha) plane from code/regime.py: sign of the translation-rotation coupling
(sense of rolling) and the onset of Darcy-dominated loading."""
from common import *

R = np.load(HERE.parent / "results" / "regime.npz")
fig, ax = plt.subplots(figsize=(COL, 2.6))
lam, ac, ad = R['lam'], R['alpha_c'], R['alpha_d']
k = np.isfinite(ac)
ax.fill_between(lam[k], 0.01, ac[k], color=COLORS[1], alpha=0.15, lw=0)
ax.plot(lam[k], ac[k], marker="o", ms=3, label=r"$K^c = 0$", **style(1))
# near lambda = 1 the computed roots follow alpha_c ~ s (1 - lambda); extend the boundary with that law (dotted)
s = np.mean(ac[k][-2:] / (1 - lam[k][-2:]))
le = np.linspace(lam[k][-1], 0.999, 60)
ax.fill_between(le, 0.01, s * (1 - le), color=COLORS[1], alpha=0.15, lw=0)
ax.plot(le, s * (1 - le), ls=":", color=COLORS[1], lw=1)
kd = np.isfinite(ad)
ax.plot(lam[kd], ad[kd], marker="s", ms=3, label=r"porous share $0.9$", **style(0))
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(0.2, 5); ax.set_ylim(0.01, 10)
from matplotlib.ticker import FixedLocator, NullFormatter, FixedFormatter
ax.xaxis.set_major_locator(FixedLocator([0.2, 0.5, 1, 2, 5]))
ax.xaxis.set_major_formatter(FixedFormatter(["0.2", "0.5", "1", "2", "5"]))
ax.xaxis.set_minor_formatter(NullFormatter())
ax.set_xlabel(r"$\lambda$"); ax.set_ylabel(r"$\alpha$")
ax.text(0.25, 0.03, "rolls along\nclear liquid", fontsize=7.5, va="bottom")
ax.text(1.3, 0.3, "rolls along\nporous medium", fontsize=7.5, va="bottom")
ax.legend(loc="lower right", handlelength=2.2)
save_csv("fig_regime", "a", lam, {"alpha_c": ac, "alpha_d": ad}, xscale="log", yscale="log", xname="lambda")
savefig(fig, "fig_regime")
