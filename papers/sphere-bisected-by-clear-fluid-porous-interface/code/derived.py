"""Derived quantities from the sweeps and the creative runs, and every number quoted in the Results.
Reads results/sweep_*.npz, results/creative.npz; writes results/derived.npz and records numbers."""
import pathlib, sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "tests"))
from test_mfs import basset, brinkman
from rp_agent.numbers import record

RES = ROOT / "results"
A = np.load(RES / "sweep_alpha_lambda.npz")
B = np.load(RES / "sweep_alpha_betas.npz")
C = np.load(RES / "sweep_beta.npz")
al = A["alpha"]
LAMS = list(A["lam"])
BET = list(A["beta"])
SIX, EIGHT = 6 * np.pi, 8 * np.pi
ia, i1 = BET.index(np.inf), BET.index(1.0)
j1 = LAMS.index(1.0)


def half_sum(lam, alpha, beta):
    """(K^t, K^r) of the half-sum estimate: mean of the unbounded slip sphere in the clear liquid and in the
    Brinkman medium (same dimensional slip coefficient)."""
    St, Sr = basset(beta)
    Bt, Br = np.array([brinkman(lam, a, beta) for a in np.atleast_1d(alpha)]).T
    return 0.5 * (St + Bt), 0.5 * (Sr + Br)


def interp_root(x, y):
    """x where y changes sign (first crossing, linear interpolation in log x)."""
    k = np.where(np.sign(y[:-1]) != np.sign(y[1:]))[0]
    if len(k) == 0:
        return np.nan
    k = k[0]
    lx = np.log(x)
    return float(np.exp(lx[k] - y[k] * (lx[k + 1] - lx[k]) / (y[k + 1] - y[k])))


def main():
    out = {}
    # ---------------------------------------------------------------- half-sum estimate (all lambda, beta = inf, 1)
    ratio = {}
    for name, idx in (('Knt', 0), ('Kpt', 0), ('Knr', 1), ('Kpr', 1)):
        r = np.zeros((len(LAMS), len(al), 2))
        for j, lam in enumerate(LAMS):
            for q, ib in enumerate((ia, i1)):
                hs = half_sum(lam, al, BET[ib])[idx]
                r[j, :, q] = A[name][j, :, ib] / hs
        ratio[name] = r
        out[f"half_{name}"] = r
    dev = {n: np.max(np.abs(r - 1)) for n, r in ratio.items()}
    record("HalfMaxDev", 100 * max(dev.values()), fmt="{:.1f}",
           desc="largest deviation (%) of a diagonal coefficient from the half-sum estimate, all lambda, alpha, beta=inf,1")
    for n, tag in (('Knt', 'Nt'), ('Kpt', 'Pt'), ('Knr', 'Nr'), ('Kpr', 'Pr')):
        r = ratio[n][j1, :, 0]
        k = np.argmax(np.abs(r - 1))
        record(f"Half{tag}Dev", 100 * (r[k] - 1), fmt="{:+.1f}", desc=f"{n}: deviation (%) from half-sum, lam=1, no slip, at its extreme")
        record(f"Half{tag}Alpha", al[k], fmt="{:.2g}", desc=f"{n}: alpha of the extreme deviation, lam=1, no slip")
        record(f"Half{tag}DevMax", 100 * np.max(np.abs(ratio[n] - 1)), fmt="{:.1f}", desc=f"{n}: max |dev| (%) over lam, alpha, beta=inf,1")
    # changes of behaviour of the half-sum ratio (draft 2): parallel translation first exceeds the estimate, then
    # crosses below it; the normal-translation excess peaks at an alpha that depends on lambda
    rp = ratio['Kpt'][j1, :, 0]
    kmax = np.argmax(rp)
    record("HalfPtPlus", 100 * (rp[kmax] - 1), fmt="{:+.1f}", desc="K_p^t: largest excess (%) over the half-sum, lam=1, no slip")
    record("HalfPtPlusAlpha", al[kmax], fmt="{:.2g}", desc="alpha of that excess")
    record("HalfPtCross", interp_root(al[kmax:], rp[kmax:] - 1), fmt="{:.2f}",
           desc="alpha where K_p^t crosses the half-sum estimate from above, lam=1, no slip")
    for j, lam in enumerate(LAMS):
        rn = ratio['Knt'][j, :, 0]
        k = np.argmax(rn)
        tg = {0.5: 'Half', 1.0: 'One', 2.0: 'Two', 5.0: 'Five'}[lam]
        record(f"HalfNtPeak{tg}", 100 * (rn[k] - 1), fmt="{:.1f}", desc=f"K_n^t: peak excess (%) over the half-sum, lam={lam}, no slip")
        record(f"HalfNtPeakAlpha{tg}", al[k], fmt="{:.2g}", desc=f"alpha of that peak, lam={lam}")
    # exact two-fluid rotation about the normal at alpha -> 0, no slip: g_n = (1 + lam)/2
    for j, lam in enumerate(LAMS):
        out[f"gn0_{lam}"] = A['Knr'][j, 0, ia] / EIGHT
    errg = max(abs(A['Knr'][j, 0, ia] / EIGHT / ((1 + lam) / 2) - 1) for j, lam in enumerate(LAMS))
    record("GnZeroErr", errg, fmt="{:.0e}", desc="max relative deviation of g_n at alpha=0.01 from (1+lam)/2, no slip")

    # ---------------------------------------------------------------- coupling: extremes and sign change
    for j, lam in enumerate(LAMS):
        c = A['Kc'][j, :, ia] / SIX
        out[f"c_{lam}"] = c
    tag = {0.5: 'Half', 1.0: 'One', 2.0: 'Two', 5.0: 'Five'}
    for j, lam in enumerate(LAMS):
        c = A['Kc'][j, :, ia] / SIX
        record(f"CmaxL{tag[lam]}", c[-1], fmt="{:.3f}", desc=f"coupling c at alpha=10, lam={lam}, no slip")
        record(f"CzeroL{tag[lam]}", c[0], fmt="{:.4f}", desc=f"coupling c at alpha=0.01, lam={lam}, no slip")
    a0 = interp_root(al, A['Kc'][LAMS.index(0.5), :, ia])
    record("CrossHalf", a0, fmt="{:.2f}", desc="alpha where c changes sign, lam=0.5, no slip")
    a0b = interp_root(al, A['Kc'][LAMS.index(0.5), :, i1])
    record("CrossHalfSlip", a0b, fmt="{:.2f}", desc="alpha where c changes sign, lam=0.5, beta=1")
    # rolling ratio of a torque-free sphere pushed along the interface: Omega_y / U_x = -Kc/Kpr
    roll = -A['Kc'][:, :, ia] / A['Kpr'][:, :, ia]
    out["roll"] = roll
    k = np.argmax(np.abs(roll[j1]))
    record("RollOne", roll[j1, k], fmt="{:.3f}", desc="extreme rolling ratio Omega_y/U_x, lam=1, no slip")
    record("RollOneAlpha", al[k], fmt="{:.2g}", desc="alpha of the extreme rolling ratio, lam=1, no slip")
    kf = np.argmax(np.abs(roll[LAMS.index(5.0)]))
    record("RollFive", roll[LAMS.index(5.0), kf], fmt="{:.3f}", desc="extreme rolling ratio, lam=5, no slip")
    record("RollFiveAlpha", al[kf], fmt="{:.2g}", desc="alpha of the extreme rolling ratio, lam=5, no slip")

    # ---------------------------------------------------------------- shares, anisotropy, stress jump, slip
    for j, lam in enumerate(LAMS):
        record(f"ShareNtTen{tag[lam]}", A['Knt_P'][j, -1, ia] / A['Knt'][j, -1, ia], fmt="{:.2f}",
               desc=f"porous share of K_n^t at alpha=10, lam={lam}, no slip")
        record(f"SharePtTen{tag[lam]}", A['Kpt_P'][j, -1, ia] / A['Kpt'][j, -1, ia], fmt="{:.2f}",
               desc=f"porous share of K_p^t at alpha=10, lam={lam}, no slip")
        record(f"ShareNtZero{tag[lam]}", A['Knt_P'][j, 0, ia] / A['Knt'][j, 0, ia], fmt="{:.3f}",
               desc=f"porous share of K_n^t at alpha=0.01, lam={lam}, no slip")
    Mp = A['Kpr'] / (A['Kpt'] * A['Kpr'] - A['Kc'] ** 2)
    anis = (1 / A['Knt']) / Mp
    out["anis"] = anis
    record("AnisTenOne", anis[j1, -1, ia], fmt="{:.3f}", desc="D_n/D_p at alpha=10, lam=1, no slip")
    record("AnisTenOneSlip", anis[j1, -1, BET.index(0.1)], fmt="{:.3f}", desc="D_n/D_p at alpha=10, lam=1, beta=0.1")
    record("AnisMin", np.min(anis[:, :, ia]), fmt="{:.3f}", desc="smallest D_n/D_p over lam, alpha, no slip")
    # stress jump: largest relative change of f_p and f_n from beta_s = 0 (lam = 1)
    bss = list(B["beta_s"])
    for n, t in (('Kpt', 'Pt'), ('Knt', 'Nt'), ('Kc', 'C')):
        base = B[n][bss.index(0.0), :, ia]
        rel = B[n][:, :, ia] / base[None, :] - 1 if n != 'Kc' else (B[n][:, :, ia] - base[None, :]) / B['Kpt'][bss.index(0.0), :, ia][None, :]
        k = np.unravel_index(np.argmax(np.abs(rel)), rel.shape)
        record(f"Jump{t}Max", 100 * rel[k], fmt="{:+.1f}", desc=f"largest change (%) of {n} with beta_s in [-1,1], lam=1, no slip")
        record(f"Jump{t}Bs", bss[k[0]], fmt="{:g}", desc=f"beta_s of that change ({n})")
        record(f"Jump{t}Alpha", al[k[1]], fmt="{:.2g}", desc=f"alpha of that change ({n})")
    i0 = bss.index(0.0)
    relp = B['Kpt'][:, :, ia] / B['Kpt'][i0, :, ia][None, :] - 1
    record("JumpPtPlus", 100 * np.max(relp[bss.index(1.0)]), fmt="{:+.1f}", desc="largest change (%) of Kpt at beta_s=+1, lam=1, no slip")
    record("JumpPtPlusAlpha", al[np.argmax(relp[bss.index(1.0)])], fmt="{:.2g}", desc="alpha of that change")
    reln = B['Knt'][:, :, ia] / B['Knt'][i0, :, ia][None, :] - 1
    record("JumpNtMinusTen", 100 * reln[bss.index(-1.0), -1], fmt="{:+.1f}", desc="change (%) of Knt at beta_s=-1, alpha=10")
    # positive definiteness of the parallel block over every computed case (all beta_s, beta)
    det = (B['Kpt'] * B['Kpr'] - B['Kc'] ** 2) / (B['Kpt'] * B['Kpr'])
    record("PosDefMin", np.min(det), fmt="{:.3f}", desc="min of (Kpt Kpr - Kc^2)/(Kpt Kpr) over the beta_s sweep, all beta")
    record("DiagMin", min(np.min(B[n]) for n in ('Knt', 'Kpt', 'Knr', 'Kpr')) / SIX, fmt="{:.3f}",
           desc="smallest diagonal coefficient (/6pi) over the beta_s sweep")
    anB = (1 / B['Knt'][:, :, ia]) / (B['Kpr'][:, :, ia] / (B['Kpt'][:, :, ia] * B['Kpr'][:, :, ia] - B['Kc'][:, :, ia] ** 2))
    out["anis_bs"] = anB
    rollB = -B['Kc'][:, -1, ia] / B['Kpr'][:, -1, ia]
    record("RollBsMinusTen", rollB[bss.index(-1.0)], fmt="{:.3f}", desc="rolling ratio at alpha=10, beta_s=-1, lam=1, no slip")
    record("RollBsPlusTen", rollB[bss.index(1.0)], fmt="{:.3f}", desc="rolling ratio at alpha=10, beta_s=+1, lam=1, no slip")
    record("AnisBsMinusTen", anB[bss.index(-1.0), -1], fmt="{:.3f}", desc="D_n/D_p at alpha=10, beta_s=-1, lam=1, no slip")
    record("AnisBsPlusTen", anB[bss.index(1.0), -1], fmt="{:.3f}", desc="D_n/D_p at alpha=10, beta_s=+1, lam=1, no slip")
    kmax = int(np.argmax(anB[bss.index(1.0)]))
    record("AnisBsPlusMax", anB[bss.index(1.0), kmax], fmt="{:.3f}", desc="largest D_n/D_p for beta_s=+1, lam=1, no slip")
    record("AnisBsPlusMaxAlpha", al[kmax], fmt="{:.2g}", desc="alpha of that maximum")
    record("JumpPtMinusTenth", 100 * relp[bss.index(-1.0), np.argmin(abs(al - 0.01))], fmt="{:+.1f}",
           desc="change (%) of Kpt at beta_s=-1, alpha=0.01")
    record("AnisZeroFive", anis[LAMS.index(5.0), 0, ia], fmt="{:.3f}", desc="D_n/D_p at alpha=0.01, lam=5, no slip")
    record("AnisZeroHalf", anis[LAMS.index(0.5), 0, ia], fmt="{:.3f}", desc="D_n/D_p at alpha=0.01, lam=0.5, no slip")
    for j, lam in enumerate(LAMS):
        record(f"FnTen{tag[lam]}", A['Knt'][j, -1, ia] / SIX, fmt="{:.2f}", desc=f"f_n at alpha=10, lam={lam}, no slip")
        record(f"FpTen{tag[lam]}", A['Kpt'][j, -1, ia] / SIX, fmt="{:.2f}", desc=f"f_p at alpha=10, lam={lam}, no slip")
        record(f"FnZero{tag[lam]}", A['Knt'][j, 0, ia] / SIX, fmt="{:.3f}", desc=f"f_n at alpha=0.01, lam={lam}, no slip")
    # slip: ratio of drag at beta = 0.01 to no slip, and rotation at small beta
    bet = C["beta"]
    for j, a in enumerate(C["alpha"]):
        nm = {0.1: 'PointOne', 1.0: 'One', 3.0: 'Three', 10.0: 'Ten'}[float(a)]
        record(f"SlipNt{nm}", C['Knt'][j, 0] / C['Knt'][j, -1], fmt="{:.3f}",
               desc=f"K_n^t(beta=0.01)/K_n^t(no slip), alpha={a}, lam=1")
    np.savez(RES / "derived.npz", alpha=al, lam=LAMS, beta=BET, **out)

    # ---------------------------------------------------------------- dissipation budget and exchange flow
    f = RES / "creative.npz"
    if f.exists():
        D = np.load(f)
        res, terms, alc = D["res"], list(D["terms"]), D["alpha"]
        # res[alpha, beta, case, 0 = work, 1.. = terms, -2 = rho0, -1 = collar flux]
        work = res[..., 0]
        tot = res[..., 1 + terms.index('total')]
        gap = 1 - tot / work                     # dissipation outside r < 8 (far field) plus quadrature error
        big = alc >= 1.0
        record("BudgetClose", 100 * np.max(np.abs(gap[big])), fmt="{:.1f}",
               desc="largest relative gap (%) between the dissipation in r<8 and the work, alpha>=1")
        record("BudgetFarTenth", 100 * np.max(gap[0]), fmt="{:.0f}",
               desc="share (%) of the work dissipated beyond r=8 at alpha=0.1 (largest over cases)")
        darcy = res[..., 1 + terms.index('darcy')] / work
        record("DarcyShareTenN", darcy[-1, 0, 0], fmt="{:.2f}", desc="Darcy share of the work, normal translation, alpha=10, no slip")
        record("DarcyShareTenP", darcy[-1, 0, 1], fmt="{:.2f}", desc="Darcy share, parallel translation, alpha=10, no slip")
        visP = res[..., 1 + terms.index('visc_P')] / work
        visC = res[..., 1 + terms.index('visc_C')] / work
        record("ViscPShareOneN", visP[list(alc).index(1.0), 0, 0], fmt="{:.2f}", desc="porous viscous share, normal translation, alpha=1")
        record("ViscCShareTenN", visC[-1, 0, 0], fmt="{:.2f}", desc="clear viscous share, normal translation, alpha=10")
        visc = visP + visC
        record("DarcyViscCross", interp_root(alc, darcy[:, 0, 0] - visc[:, 0, 0]), fmt="{:.1f}",
               desc="alpha where Darcy friction overtakes viscous dissipation, normal translation, no slip")
        slip = (res[..., 1 + terms.index('slip_C')] + res[..., 1 + terms.index('slip_P')]) / work
        record("SlipShareTenN", slip[-1, 1, 0], fmt="{:.2f}", desc="slip share, normal translation, alpha=10, beta=1")
        record("SlipShareTenthN", slip[0, 1, 0], fmt="{:.2f}", desc="slip share, normal translation, alpha=0.1, beta=1")
        rho0 = res[..., -2]
        Q = res[..., -1]
        ok = np.where(np.isfinite(Q[:, 0, 0]))[0]
        i0 = ok[0]
        record("CollarAlphaMin", alc[i0], fmt="{:.2f}", desc="smallest alpha with the reversal radius inside rho<8 (no slip)")
        record("CollarQMin", Q[i0, 0, 0] / np.pi, fmt="{:.2f}", desc="collar flux / pi at that alpha, normal translation, no slip")
        record("CollarRMin", rho0[i0, 0, 0], fmt="{:.2f}", desc="reversal radius at that alpha, normal translation, no slip")
        record("CollarQTen", Q[-1, 0, 0] / np.pi, fmt="{:.2f}", desc="collar flux / pi, normal translation, alpha=10, no slip")
        record("CollarRTen", rho0[-1, 0, 0], fmt="{:.2f}", desc="reversal radius, normal translation, alpha=10, no slip")
        record("CollarRSlipFive", rho0[-2, 1, 0], fmt="{:.2f}", desc="reversal radius, normal translation, alpha=5.62, beta=1")
    print("derived: done")


if __name__ == "__main__":
    main()
