"""Figure F1: thermal lines. Isotherms and heat-flux lines of the exact temperature in the plane y = 0 through the
centre of a sphere above the heater wall, for an insulating and a conducting particle (one heater period)."""
from common import *
import thermal
import solver
from rp_agent.numbers import record

KA, H, KN = 0.5, 1.5, 0.03          # a sizeable particle near the wall, so that its disturbance is visible
CT = solver.COEF["Ct"] * KN
N = 60
CASES = ((0.5, r"$\kappa=0.5$"), (53.0, r"$\kappa=53$ (silica)"))


def temperature(kap, X, Z):
    """Scaled temperature (T - T0)/A at wall coordinates kx = X, kz = Z (centre at kx = 0, kz = ka H)."""
    x, z = X.ravel() / KA, Z.ravel() / KA - H          # lengths in radii, measured from the centre
    P = np.c_[x, np.zeros_like(x), z]
    r = np.hypot(x, z)
    out = np.full(x.shape, np.nan)
    gas = r > 1.0
    out[gas] = thermal.gas_temperature(P[gas], KA, H, kap, CT, N=N, mmax=N)
    th, vp = np.arccos(np.clip(z[~gas] / np.maximum(r[~gas], 1e-12), -1, 1)), np.where(x[~gas] < 0, np.pi, 0.0)
    Tp = 0.0
    for m in range(N + 1):
        al, b = thermal.solve_mode(m, KA, H, kap, CT, N)
        d = thermal.particle_coefficients(al, b, kap); d[0] = al[0] + b[0] + CT * b[0]
        Tp = Tp + np.cos(m * vp) * np.sum(d[:, None] * thermal.plm(N, m, np.cos(th)) * r[~gas] ** np.arange(N + 1)[:, None], axis=0)
    out[~gas] = np.imag(Tp)
    return out.reshape(X.shape)


Xg = np.linspace(-np.pi, np.pi, 241)
Zg = np.linspace(0.0, 2.2, 121)
XX, ZZ = np.meshgrid(Xg, Zg)
Zc = KA * H
fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.45), sharey=True)
for j, (kap, lab) in enumerate(CASES):
    ax = axs[j]
    T = temperature(kap, XX, ZZ)
    T0 = np.sin(XX) * np.exp(-ZZ)                               # undisturbed field (no particle)
    lev = np.linspace(-0.9, 0.9, 19)
    ax.contour(XX, ZZ, T0, levels=lev, colors="0.45", linewidths=0.5, linestyles="dashed", negative_linestyles="dashed")
    ax.contourf(XX, ZZ, T, levels=np.linspace(-1, 1, 41), cmap="RdBu_r", alpha=0.35)
    cs = ax.contour(XX, ZZ, T, levels=lev, colors=COLORS[0], linewidths=0.7, negative_linestyles="solid")
    dTz, dTx = np.gradient(T, Zg, Xg)
    out = np.hypot(XX, ZZ - Zc) > KA * 1.02
    qx, qz = np.where(out, -dTx, np.nan), np.where(out, -dTz, np.nan)
    ax.streamplot(Xg, Zg, qx, qz, color=COLORS[1], linewidth=0.55, density=0.55, arrowsize=0.6)
    ins = np.hypot(XX, ZZ - Zc) < KA
    ax.add_patch(plt.Circle((0, Zc), KA, facecolor="none", edgecolor="k", lw=0.9, zorder=4))
    ax.contour(XX, ZZ, np.where(ins, T, np.nan), levels=np.linspace(-0.95, 0.95, 39), colors="k",
               linewidths=0.5, negative_linestyles="solid", zorder=4)
    ax.axhline(0, color="k", lw=1.2)
    ax.set_xlim(-np.pi, np.pi); ax.set_ylim(0, 2.2); ax.set_aspect("equal")
    ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
    ax.set_xticklabels([r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
    ax.set_xlabel(r"phase $kx$")
    ax.text(0.97, 0.9, lab, transform=ax.transAxes, ha="right", fontsize=8,
            bbox=dict(facecolor="white", edgecolor="none", pad=1))
    panel_label(ax, "ab"[j])
    np.savez(DATA / f"f1_isotherms__{'ab'[j]}.npz", kx=XX, kz=ZZ, theta=T)
    ins = np.hypot(XX, ZZ - Zc) < KA
    record(f"IsoSpread{('Low', 'Silica')[j]}", np.nanmax(T[ins]) - np.nanmin(T[ins]), fmt="{:.3f}",
           desc=f"range of the particle temperature (in A), kappa = {kap}, ka = 0.5, H = 1.5")
axs[0].set_ylabel(r"height $kz$")
fig.subplots_adjust(wspace=0.06)
savefig(fig, "f1_isotherms")
