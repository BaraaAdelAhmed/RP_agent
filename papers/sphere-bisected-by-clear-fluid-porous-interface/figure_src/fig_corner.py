"""Leading exponent nu of the flow at the contact circle (velocity ~ xi^nu, stress ~ xi^(nu-1), right axis) for a
no-slip sphere, against the viscosity ratio (results/corner_curve.npz); dashed: the limit for lambda -> 0 or
infinity; nu = 0 would make the stress non-integrable."""
import numpy as np
from common import plt, savefig, save_csv, style, COL, HERE

C = np.load(HERE.parent / "results" / "corner_curve.npz")
lam, nu, ninf = C["lam"], C["nu"], float(C["nu_inf"])
fig, ax = plt.subplots(figsize=(COL, 2.3))
ax.plot(lam, nu, **style(0))
ax.axhline(ninf, color="0.5", lw=0.7, ls="--")
ax.text(1.3e-3, ninf + 0.03, r"$\lambda \to 0, \infty$", fontsize=7, color="0.35", va="bottom")
ax.text(1.0, 1.03, "regular", fontsize=7, color="0.35", ha="center", va="bottom")
ax.set_xscale("log"); ax.set_xlim(1e-3, 1e3); ax.set_ylim(0, 1.15)
ax.set_xlabel(r"$\lambda$"); ax.set_ylabel(r"velocity exponent $\nu$")
sec = ax.secondary_yaxis("right", functions=(lambda v: v - 1, lambda s: s + 1))
sec.set_ylabel(r"stress exponent $\nu - 1$")
save_csv("fig_corner", "a", lam, {"nu": nu}, xscale="log", yscale="linear", xname="lambda")
savefig(fig, "fig_corner")
