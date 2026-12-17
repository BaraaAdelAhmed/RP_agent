"""Figure L1: streamlines of the gas flow around a sphere in the creep cell, computed from the full solution
(direct collocation, azimuthal modes m = 0..MMAX of the disturbance, plus the creep cell), in the plane y = 0 through
the centre and in the frame moving with the particle.  ka = 0.3, Kn = 0.03, beta = 1, G = 0.
(a, b) kappa = 2 and 53 at their trap centres (phase 0, where the particle is at rest);
(c, d) the same particles above the hot line (phase pi/2) at H = 1.5, where they move normal to the wall."""
import os
from common import *
import direct
from flow import RingMFS, blake
from rp_agent.numbers import record

KA, KN, BETA, MMAX = 0.3, 0.03, 1.0, 8
C = direct.COEF
UREF = C["Cs"] * KA                       # U_ref in units of V_a = nu A/(T0 a)


def solve(kap, H, mmax=MMAX):
    out = []
    for m in range(mmax + 1):
        r = direct.solve_mode(m, KA, H, kap, KN, C["Ct"], C["Cm"], C["Cs"], C["Ch"], BETA, return_all=True)
        out.append(r)
    return out


def field(sol, H, phase, X, Z, mmax=MMAX):
    """Physical velocity (in U_ref) at wall-frame points (x/a, 0, z/a), and the particle velocity."""
    P = np.c_[X.ravel(), np.zeros(X.size), Z.ravel()]
    u = direct.creep_cell(P - np.array([0, 0, H]), KA, H, BETA, C["Cs"])
    # every mode uses the same ring points, so the point forces of all modes are summed first:
    # force at ring point s = sum_m sum_amp basis_m[s, amp, :] * amplitude_m[ring(s), amp]
    ref = RingMFS(0, H, sol[0]["theta_s"], sol[0]["rho"], sol[0]["K"])
    y = ref.pts.reshape(-1, 3)
    Fs = np.zeros((ref.Nr, ref.K, 3), dtype=complex)
    for m in range(mmax + 1):
        r = sol[m]
        mfs = RingMFS(m, H, r["theta_s"], r["rho"], r["K"])
        amp = r["amps_full"].reshape(ref.Nr, 3)                         # (ring, amplitude)
        Fs += np.einsum("rkaj,ra->rkj", mfs.basis, amp)
    Fs = Fs.reshape(-1, 3)
    for i0 in range(0, len(P), 500):
        sl = slice(i0, i0 + 500)
        u[sl] += np.einsum("psij,sj->pi", blake(P[sl], y), Fs)
    up = np.imag(np.exp(1j * phase) * u) / UREF
    Ux = np.imag(np.exp(1j * phase) * sol[1]["motion"][0]) / UREF
    Uz = np.imag(np.exp(1j * phase) * sol[0]["motion"][0]) / UREF
    return up.reshape(X.shape + (3,)), np.array([Ux, 0.0, Uz])


def surface_check(sol, H, phase, mmax):
    """Largest normal velocity relative to the particle on its surface in the plane y = 0 (impermeability)."""
    th = np.linspace(0.05, np.pi - 0.05, 40)
    th = np.r_[th, -th]
    X, Z = np.sin(th) * 1.0, H + np.cos(th)
    u, U = field(sol, H, phase, X, Z, mmax)
    n = np.c_[np.sin(th), np.zeros_like(th), np.cos(th)]
    return np.max(np.abs(np.einsum("pi,pi->p", u - U, n)))


if __name__ == "__main__":
    from common import mobility as table_mobility
    cases = []
    for kap in (2.0, 53.0):
        Hs = table_mobility(KA, kap, KN, tag="B").centre() / KA
        cases.append((kap, Hs, 0.0))
    for kap in (2.0, 53.0):
        cases.append((kap, 1.5, np.pi / 2))
    xg = np.linspace(-4.5, 4.5, 181)
    fig, axs = plt.subplots(2, 2, figsize=(FULL, 5.6))
    store, vmax = {}, 0.0
    for j, (kap, H, ph) in enumerate(cases):
        zg = np.linspace(0.0, 6.4, 221)                     # one window for all panels
        XX, ZZ = np.meshgrid(xg, zg)
        tag = ["TrapTwo", "TrapSilica", "HotTwo", "HotSilica"][j]
        cache = DATA / f"fig_streamlines_{tag}.npz"
        if os.environ.get("RP_REPLOT") and cache.exists():      # replot from the saved fields without recomputing
            c = np.load(cache)
            rel = np.stack([c["ux"], np.zeros_like(c["ux"]), c["uz"]], -1)
            sp = np.hypot(rel[..., 0], rel[..., 2])
            store[j] = (XX, ZZ, rel, sp, H, kap, ph, c["U"])
            vmax = max(vmax, np.nanpercentile(sp, 99))
            continue
        sol = solve(kap, H)
        u, U = field(sol, H, ph, XX, ZZ)
        rel = u - U
        inside = XX**2 + (ZZ - H) ** 2 < 1.0
        rel[inside] = np.nan
        sp = np.hypot(rel[..., 0], rel[..., 2])
        store[j] = (XX, ZZ, rel, sp, H, kap, ph, U)
        vmax = max(vmax, np.nanpercentile(sp, 99))
        chk = surface_check(sol, H, ph, MMAX)
        lower = surface_check(sol, H, ph, MMAX - 2)
        print(kap, H, ph, U, chk, lower)
        record(f"Stream{tag}Imp", max(chk, 1e-6), fmt="{:.0e}", desc=f"surface normal relative velocity / U_ref, streamline case {tag}")
        record(f"Stream{tag}H", H, fmt="{:.2f}", desc=f"centre height H of streamline case {tag}")
        np.savez(DATA / f"fig_streamlines_{tag}.npz", x=XX, z=ZZ, ux=rel[..., 0], uz=rel[..., 2], H=H, kappa=kap, phase=ph, U=U)
    for j, ax in enumerate(axs.ravel()):
        XX, ZZ, rel, sp, H, kap, ph, U = store[j]
        pc = ax.pcolormesh(XX, ZZ, sp, cmap="Blues", vmin=0, vmax=vmax, shading="gouraud", rasterized=True)
        ax.streamplot(XX[0], ZZ[:, 0], rel[..., 0], rel[..., 2], color="k", linewidth=0.5, density=1.3, arrowsize=0.6)
        ax.add_patch(plt.Circle((0, H), 1.0, fc="0.8", ec="k", lw=0.8, zorder=3))
        ax.axhline(0, color="k", lw=1.5)
        ax.set_aspect("equal")
        ax.set_xlim(xg[0], xg[-1]); ax.set_ylim(0, ZZ[-1, 0])
        where = "trap centre" if ph == 0 else "hot line"
        name = "2" if kap == 2.0 else "53"
        ax.set_title(rf"$\kappa={name}$, {where}, $H={H:.2f}$", fontsize=8.5)
        panel_label(ax, "abcd"[j])
        if j >= 2:
            ax.set_xlabel(r"$x/a$")
        if j % 2 == 0:
            ax.set_ylabel(r"$z/a$")
    fig.subplots_adjust(right=0.86, hspace=0.3, wspace=0.12)
    cax = fig.add_axes([0.88, 0.15, 0.015, 0.7])
    fig.colorbar(pc, cax=cax, label=r"$|\mathbf{u}-\mathbf{U}|/U_{\mathrm{ref}}$")
    savefig(fig, "l1_streamlines")
