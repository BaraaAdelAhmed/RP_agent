"""Streamlines and speed for two coaxial particles computed from the collocation solution of soft_pair.py.
Four panels: solid vs soft pair, in a clear fluid and in a dense matrix (co-directional motion, laboratory frame).
Run from the project folder: python3 figures/make_streamlines.py
"""
import os, sys
import numpy as np
from scipy.special import kve, ive, eval_legendre
sys.path.insert(0, os.path.dirname(__file__))
import soft_pair as S
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.patches import Circle

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size": 8.5, "mathtext.fontset": "cm", "font.family": "serif", "axes.linewidth": 0.6})


def G(n, z):
    return (eval_legendre(n-2, z) - eval_legendre(n, z))/(2*n-1)


def fmode(kind, n, r, al, rref):
    """Radial function of one normalised mode, consistent with soft_pair._modes (r array, n scalar)."""
    q = r/rref
    if kind == 'rn':
        return q**n
    if kind == 'r1n':
        return q**(1.0-n)
    if kind == 'r3n':
        return q**(3.0-n)
    nu = n-0.5
    if kind == 'K':
        return np.sqrt(r)*kve(nu, al*r)/kve(nu, al*rref)*np.exp(-al*(r-rref))
    return np.sqrt(r)*ive(nu, al*r)/ive(nu, al*rref)*np.exp(al*(r-rref))


def psi_field(P, delta, N, X, Z):
    """Stream function on the meridional grid (X = distance from axis, Z = axial position; O1 at Z=0)."""
    x = S.solve_pair(P, delta, N=N)[2]
    h = (P.b[0]+P.b[1])/delta
    ext = S.EXT_STOKES if P.al3 == 0 else S.EXT
    psi = np.full(X.shape, np.nan)
    rk = [np.hypot(X, Z), np.hypot(X, Z-h)]
    zk = [Z/np.maximum(rk[0], 1e-12), (Z-h)/np.maximum(rk[1], 1e-12)]
    col = lambda k, t: x[6*N*k + t*N: 6*N*k + (t+1)*N]
    inshell = [(rk[k] >= P.a[k]) & (rk[k] <= P.b[k]) for k in range(2)]
    outside = (rk[0] > P.b[0]) & (rk[1] > P.b[1])
    for k in range(2):
        m = inshell[k]; acc = np.zeros(m.sum())
        for t, kd in enumerate(S.SHELL):
            c = col(k, t)
            for i, n in enumerate(range(2, N+2)):
                acc += c[i]*fmode(kd, n, rk[k][m], P.al[k], S._rref(kd, k, P))*G(n, zk[k][m])
        psi[m] = acc
    acc = np.zeros(outside.sum())
    for j in range(2):
        for t, kd in enumerate(ext):
            c = col(j, 4+t)
            for i, n in enumerate(range(2, N+2)):
                acc += c[i]*fmode(kd, n, rk[j][outside], P.al3, P.b[j])*G(n, zk[j][outside])
    psi[outside] = acc
    return psi, h


def panel(ax, P, delta, title, N=32):
    X1 = np.linspace(1e-3, 2.6, 261)
    h = (P.b[0]+P.b[1])/delta
    Z1 = np.linspace(-2.4, h + 2.4, int(100*(h + 4.8)) + 1)
    X, Z = np.meshgrid(X1, Z1)
    psi, h = psi_field(P, delta, N, X, Z)
    dpz, dpx = np.gradient(psi, Z1, X1)
    speed = np.hypot(dpz, dpx)/X                      # |u| = |grad psi| / (distance from axis)
    for sgn in (1, -1):
        Xs = sgn*X
        pc = ax.pcolormesh(Xs, Z, np.clip(speed, 1e-3, 1.2), norm=LogNorm(1e-3, 1.0), cmap="viridis",
                           shading="auto", rasterized=True)
        lev = np.concatenate([-np.logspace(-3, 0.3, 14)[::-1], np.logspace(-3, 0.3, 14)])
        ax.contour(Xs, Z, psi, levels=np.sort(lev), colors="w", linewidths=0.45, linestyles="solid")
    for k, zc in enumerate([0.0, h]):
        if P.a[k] < P.b[k] - 1e-3:
            ax.add_patch(Circle((0, zc), P.b[k], fill=False, ec="w", lw=0.8, ls="--"))
        ax.add_patch(Circle((0, zc), P.a[k], fc="0.75", ec="k", lw=0.6))
        ax.annotate("", xy=(0, zc + 0.45*P.a[k]), xytext=(0, zc - 0.45*P.a[k]),
                    arrowprops=dict(arrowstyle="-|>", lw=0.8, color="k"))
    ax.set_aspect("equal"); ax.set_xlim(-2.6, 2.6); ax.set_ylim(Z1[0], Z1[-1])
    ax.set_xlabel(r"$x/b_1$"); ax.set_title(title, fontsize=8, loc="left"); ax.set_xticks([-2, 0, 2])
    return pc


if __name__ == "__main__":
    d = 0.6
    thin = 1/(1+1e-6)
    cases = [("(a) solid, clear fluid", dict(a1=thin, b2=1.0, a2=thin, al1=1.0, al2=1.0, al3=0.0, lam1=0, lam2=0, xi=0.0, Ur=1, gamma=0.0)),
             (r"(b) solid, $\alpha_3=20$", dict(a1=thin, b2=1.0, a2=thin, al1=1.0, al2=1.0, al3=20.0, lam1=0, lam2=0, xi=0.0, Ur=1, gamma=0.0)),
             (r"(c) soft, clear fluid", dict(a1=0.5, b2=1.0, a2=0.5, al1=2.0, al2=2.0, al3=0.0, lam1=1, lam2=1, xi=0.0, Ur=1)),
             (r"(d) soft, $\alpha_3=20$", dict(a1=0.5, b2=1.0, a2=0.5, al1=2.0, al2=2.0, al3=20.0, lam1=1, lam2=1, xi=0.0, Ur=1))]
    fig, axs = plt.subplots(1, 4, figsize=(7.0, 3.7), sharey=True, gridspec_kw=dict(wspace=0.12))
    for ax, (t, kw) in zip(axs, cases):
        pc = panel(ax, S.Params(**kw), d, t)
    axs[0].set_ylabel(r"$z/b_1$")
    cb = fig.colorbar(pc, ax=axs, shrink=0.8, pad=0.01)
    cb.set_label(r"$|\boldsymbol{u}|/U_1$")
    fig.savefig(os.path.join(HERE, "Fig_Streamlines_4panel.pdf"), bbox_inches="tight", dpi=300)
    fig.savefig(os.path.join(HERE, "Fig_Streamlines_4panel.png"), bbox_inches="tight", dpi=130)
