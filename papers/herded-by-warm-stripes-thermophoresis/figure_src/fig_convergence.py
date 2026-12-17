"""Figure C1: convergence of the two truncations.
(a) Relative error of the normal drag of a no-slip sphere against Brenner's exact series, as the number of source
rings N_r grows (points per ring and ring radius from the production rule).  (b) Relative change of the thermal
part of the mobility functions (PSL, ka = 0.2, Kn = 0.03, no creep) as the thermal truncation N grows, measured
against N = 160.  Both decay exponentially, at a rate that falls as the gap closes."""
import sys
from common import *
import solver
from rp_agent.numbers import record
sys.path.insert(0, str(ROOT / "tests"))
from test_solver import brenner

HS = (1.1, 1.5, 3.0)
NRS = np.arange(4, 49, 4)
fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.5))
ax = axs[0]
curves, rates = {}, {}
for i, H in enumerate(HS):
    _, K, rho = solver.ring_rule(H)
    err = []
    for Nr in NRS:
        a = solver.auxiliary(H, 0.0, Nr=int(Nr), K=K, rho=rho, cache=False)
        err.append(abs(-a["z"]["F"][2] / (6 * np.pi) / brenner(H) - 1.0))
    err = np.maximum(np.array(err), 1e-16)
    floor = np.min(err[-3:])
    ok = err > 30 * floor
    if (~ok).any():
        ok[np.argmax(~ok):] = False                                   # keep the decay before the plateau
    rates[H] = -np.polyfit(NRS[ok], np.log10(err[ok]), 1)[0]       # decades per added ring
    curves[f"H={H}"] = err
    ax.semilogy(NRS, err, color=COLORS[i], ls=STYLES[i], marker=MARKERS[i], ms=3.5, label=f"$H={H}$")
ax.set_xlabel(r"source rings $N_r$")
ax.set_ylabel(r"relative drag error")
ax.legend(frameon=False, fontsize=7.5, loc="upper right")
panel_label(ax, "a", x=-0.16, y=1.0)
save_csv("fig_convergence", "a", NRS, curves, xscale="linear", yscale="log", xname="Nr")
for tag, H in zip(("Near", "Mid", "Far"), HS):
    record(f"FloorRing{tag}", np.min(curves[f"H={H}"][-3:]), fmt="{:.0e}", desc=f"plateau of the drag error, H = {H}")
    record(f"RateRing{tag}", rates[H], fmt="{:.2f}", desc=f"decades of drag error per added ring, H = {H}")

ax = axs[1]
KA, KAP, KN = 0.2, 5.7, 0.03
HT = (1.05, 1.2, 2.0)
NS = np.arange(4, 81, 4)
_tN = solver.thermal_N
curves, trate = {}, {}
for i, H in enumerate(HT):
    solver.thermal_N = lambda H_, ka: 160
    ref = solver.mobility(KA, H, KAP, KN, creep_on=False)
    ref = np.array([ref["fx"], ref["fz"], ref["fO"]])
    err = []
    for N in NS:
        solver.thermal_N = lambda H_, ka, N=N: int(N)
        r = solver.mobility(KA, H, KAP, KN, creep_on=False)
        err.append(np.max(np.abs(np.array([r["fx"], r["fz"], r["fO"]]) - ref)) / np.max(np.abs(ref)))
    err = np.maximum(np.array(err), 1e-16)
    ok = err > 1e-13
    trate[H] = -np.polyfit(NS[ok], np.log10(err[ok]), 1)[0]
    curves[f"H={H}"] = err
    ax.semilogy(NS, err, color=COLORS[i], ls=STYLES[i], marker=MARKERS[i], ms=3.5, label=f"$H={H}$")
    # the multipole amplitudes of the particle and of its image decay as rho^l with rho = e^{-arccosh H}
    # (bispherical geometry), and the truncation error of the coupled pair as rho^{2N}
    pred = err[0] * np.exp(-2 * np.arccosh(H) * (NS - NS[0]))
    keep = pred > 1e-15
    ax.semilogy(NS[keep], pred[keep], color="0.35", lw=0.8, ls=":", label=r"$\propto\chi^{2N}$" if i == 0 else None)
solver.thermal_N = _tN
ax.set_xlim(0, 60)
ax.set_xlabel(r"thermal truncation $N$")
ax.set_ylabel(r"relative change of $f_x,f_z,f_\Omega$")
ax.set_ylim(1e-16, 1)
ax.legend(frameon=False, fontsize=7.5, loc="upper right")
panel_label(ax, "b", x=-0.16, y=1.0)
save_csv("fig_convergence", "b", NS, curves, xscale="linear", yscale="log", xname="N")
for tag, H in zip(("Near", "Mid", "Far"), HT):
    record(f"RateTherm{tag}", trate[H], fmt="{:.2f}", desc=f"decades of thermal error per added multipole, H = {H}")
    record(f"RateThermPred{tag}", 2 * np.arccosh(H) / np.log(10), fmt="{:.3f}", desc=f"2 arccosh(H)/ln 10, H = {H}")
fig.tight_layout()
savefig(fig, "c1_convergence")
