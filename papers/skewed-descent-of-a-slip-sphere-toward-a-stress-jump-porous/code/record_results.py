"""Record the numbers quoted in the Results, abstract and conclusion as \\val macros (cached data only)."""
import json, pathlib, sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from rp_agent.numbers import record
import derived, sweep
import validation as V

D = json.loads((HERE.parent / "data" / "derived.json").read_text())["sets"]
EG = json.loads((HERE.parent / "data" / "effective_gap.json").read_text())
R = lambda name, v, fmt="{:.3g}", desc="": record(name, float(v), fmt=fmt, desc=desc)


def setup():
    R("SweepNGaps", 22, "{:.0f}", "clearances per parametric family")
    fam = [v["holdout"] for k, v in D.items() if not k.startswith("map")]
    R("SplineHoldout", 100 * max(fam), "{:.2f}", "max hold-out spline error (%), families")
    # contact-time error of the 14-gap map sets, every other gap left out
    from scipy.interpolate import CubicSpline
    w = 0.0
    for k in D:
        if not k.startswith("map"):
            continue
        c = derived.Curves(k)
        s = CubicSpline(np.log(c.e[::2]), np.log(c.d['f_n'][::2]))
        e = np.geomspace(derived.EPS_C, c.e[::2][-1], 4000)
        w = max(w, abs(np.trapezoid(np.exp(s(np.log(e))), e) / np.trapezoid(c.fn(e), e) - 1))
    R("TcHoldout", 100 * w, "{:.2f}", "max hold-out error (%) of the contact-time integral, map sets")


def convergence():
    worst_c, worst_1 = 0.0, 0.0
    for k in (0.0, float('inf')):
        for e in (0.03, 0.1):
            ref = V.results(table="conv", kappa=k, h=1 + e, N=56)[0]
            for N in (32, 40, 48):
                r = V.results(table="conv", kappa=k, h=1 + e, N=N)[0]
                d = max(abs(r['f_n'] / ref['f_n'] - 1), abs(r['f_t'] / ref['f_t'] - 1))
                if e == 0.03:
                    worst_c = max(worst_c, d)
                else:
                    worst_1 = max(worst_1, d)
    R("ConvFloor", worst_c, "{:.0e}", "max relative change N=32..56 at eps=0.03")
    R("ConvTenth", worst_1, "{:.0e}", "max relative change N=32..56 at eps=0.1")
    F = {(r['M'], r['panel']): r for r in V.results(table="floor")}
    base = F[(80, 0.5)]
    R("FloorColloc", abs(F[(120, 0.5)]['f_n'] / base['f_n'] - 1), "{:.0e}", "M = 3N vs 2N, eps = 0.03")
    R("FloorQuad", abs(F[(80, 0.25)]['f_n'] / base['f_n'] - 1), "{:.1e}", "panel 0.25/24 nodes vs 0.5/16")
    R("ResidFloor", base['resid_n'], "{:.0e}", "boundary residual, eps = 0.03, N = 40")


def resistance():
    d = D
    R("FnCDrop", d["alpha=10.0"]["fn_c"], "{:.2f}"); R("FtCDrop", d["alpha=10.0"]["ft_c"], "{:.2f}")
    R("FnCAlphaOne", d["alpha=1.0"]["fn_c"], "{:.2f}"); R("FtCAlphaOne", d["alpha=1.0"]["ft_c"], "{:.2f}")
    R("FnCWall", d["alpha=inf"]["fn_c"], "{:.1f}"); R("FtCWall", d["alpha=inf"]["ft_c"], "{:.2f}")
    R("FnRatioWall", d["alpha=inf"]["fn_c"] / d["alpha=1.0"]["fn_c"], "{:.1f}")
    R("FtRatioWall", d["alpha=inf"]["ft_c"] / d["alpha=1.0"]["ft_c"], "{:.2f}")
    R("FnCSolidWall", d["solid,alpha=inf"]["fn_c"], "{:.1f}")
    R("FnCBubble", d["kappa=0.0"]["fn_c"], "{:.2f}"); R("FnCSolid", d["kappa=inf"]["fn_c"], "{:.2f}")
    R("FtCBubble", d["kappa=0.0"]["ft_c"], "{:.2f}"); R("FtCSolid", d["kappa=inf"]["ft_c"], "{:.2f}")
    R("FinfBubble", d["kappa=0.0"]["finf"], "{:.3f}"); R("FinfSolid", d["kappa=inf"]["finf"], "{:.3f}")
    R("FinfDrop", d["alpha=10.0"]["finf"], "{:.3f}")
    s = {x: d[f"alpha=3,sigma={x}"] for x in (-0.9, -0.5, 0.0, 0.5, 0.9)}
    R("SigFtNeg", s[-0.9]["ft_c"], "{:.3f}"); R("SigFtPos", s[0.9]["ft_c"], "{:.2f}")
    R("SigFnNeg", s[-0.9]["fn_c"], "{:.2f}"); R("SigFnPos", s[0.9]["fn_c"], "{:.2f}")
    R("SigFtChange", 100 * (s[0.9]["ft_c"] / s[-0.9]["ft_c"] - 1), "{:.0f}")
    R("SigFnChange", 100 * (s[0.9]["fn_c"] / s[-0.9]["fn_c"] - 1), "{:.0f}")
    c = derived.Curves("alpha=3,sigma=-0.9")
    E = np.geomspace(derived.EPS_C, derived.EPS_0, 2000)
    i = np.argmax(c.ft(E))
    R("SigNegFtMax", c.ft(E)[i], "{:.3f}"); R("SigNegFtMaxEps", E[i], "{:.2f}")
    R("BetaFtLow", d["beta=0.1"]["ft_c"], "{:.2f}"); R("BetaFtHigh", d["beta=inf"]["ft_c"], "{:.2f}")
    R("EtaFnLow", d["eta=0.25"]["fn_c"], "{:.2f}"); R("EtaFnHigh", d["eta=4.0"]["fn_c"], "{:.2f}")


def rolling():
    d = D
    R("ChiSolidTen", d["solid,alpha=10.0"]["chi_c"], "{:.3f}"); R("ChiSolidWall", d["solid,alpha=inf"]["chi_c"], "{:.3f}")
    R("ChiSolidOne", d["solid,alpha=1.0"]["chi_c"], "{:.3f}")
    R("ChiDropWall", d["alpha=inf"]["chi_c"], "{:.3f}"); R("ChiDropThree", d["alpha=3.0"]["chi_c"], "{:.3f}")
    R("ChiBubble", d["kappa=0.0"]["chi_c"], "{:.3f}")
    R("ChiSigNeg", d["alpha=3,sigma=-0.9"]["chi_c"], "{:.3f}"); R("ChiSigPos", d["alpha=3,sigma=0.9"]["chi_c"], "{:.3f}")
    # rolling map extremes at eps = 0.05
    X = {k: [sweep.load_one(sweep.pset(alpha=a, sigma=s, kappa=k), sweep.MAP_EPS)['rolling']
             for a in sweep.MAP_ALPHA for s in sweep.MAP_SIGMA] for k in sweep.MAP_KAPPA}
    R("MapChiSolidMax", max(X[float('inf')]), "{:.3f}"); R("MapChiBubbleMin", min(X[0.0]), "{:.3f}")
    # independent check of the reversal for the drop at a rigid wall (eps = 0.1, both solutions, N = 36/40)
    I = V.results(table="roll", method="I", beta=10.0)[0]; II = V.results(table="roll", method="II", beta=10.0)[0]
    R("ChiDropWallCheck", II['rolling'], "{:.4f}", "kappa=1, beta=10, rigid wall, eps=0.1, method II N=40")
    R("ChiDropWallAgree", abs(I['rolling'] / II['rolling'] - 1), "{:.1e}")
    R("ChiDropWallNoSlip", V.results(table="roll", method="II", beta=float('inf'))[0]['rolling'], "{:.4f}")


def descent():
    d = D
    th = np.radians(45)
    for nm, k in (("AlphaOne", "alpha=1.0"), ("Wall", "alpha=inf"), ("Drop", "alpha=10.0")):
        c = derived.Curves(k)
        R(f"PhiC{nm}", np.degrees(c.approach_angle(th, derived.EPS_C)), "{:.0f}")
        R(f"TanRatio{nm}", d[k]["fn_c"] / d[k]["ft_c"], "{:.2f}")
        R(f"Delay{nm}", d[k]["Tc"] - (derived.EPS_0 - derived.EPS_C), "{:.2f}")
    c, w = derived.Curves("alpha=10.0"), derived.Curves("alpha=inf")
    R("DriftDiff", 100 * (w.drift(th) / c.drift(th) - 1), "{:.1f}", "wall vs default bed, total lateral drift (%)")
    R("FreeTime", derived.EPS_0 - derived.EPS_C, "{:.2f}")
    ref = d["solid,alpha=inf"]["Tc"] - (derived.EPS_0 - derived.EPS_C)
    M = lambda a, k: (d[f"map,alpha={a},kappa={k}"]["Tc"] - (derived.EPS_0 - derived.EPS_C)) / ref
    R("MapMin", M(0.3, 0.0), "{:.2f}"); R("MapBubbleTen", M(10.0, 0.0), "{:.2f}")
    R("MapSolidTen", M(10.0, float('inf')), "{:.2f}"); R("MapSolidHundred", M(100.0, float('inf')), "{:.2f}")
    R("MapBubbleHundred", M(100.0, 0.0), "{:.2f}")
    # near separability: M(kappa, alpha) / M(inf, alpha) hardly depends on alpha
    A = (0.3, 1.0, 3.0, 10.0, 30.0, 100.0)
    sep, rb = 0.0, []
    for k in (0.0, 0.1, 1.0, 10.0, 100.0):
        r = np.array([M(a, k) / M(a, float('inf')) for a in A])
        sep = max(sep, r.max() / r.min() - 1)
        if k == 0.0:
            rb = r
    R("SepErr", 100 * sep, "{:.0f}", "max spread (%) over alpha of the kappa factor of the delay")
    R("SepBubbleMin", rb.min(), "{:.2f}"); R("SepBubbleMax", rb.max(), "{:.2f}")
    # linearity of the delay in kappa/(1+kappa) between the bubble and the slip solid
    K = (0.0, 0.1, 1.0, 10.0, 100.0, float('inf'))
    lin = 0.0
    for a in A:
        y0, y1 = M(a, 0.0), M(a, float('inf'))
        for k in K[1:-1]:
            s = k / (1 + k)
            lin = max(lin, abs(M(a, k) / (y0 + s * (y1 - y0)) - 1))
    R("LinErr", 100 * lin, "{:.1f}", "max departure (%) of the delay from linearity in kappa/(1+kappa)")
    # leave-one-out error of the interpolants drawn in Figs. 10-11 (PCHIP in ln alpha, interior points)
    from scipy.interpolate import PchipInterpolator
    loo = 0.0
    for k in K:
        y = np.array([M(a, k) for a in A]); la = np.log(A)
        for i in range(1, len(A) - 1):
            keep = np.arange(len(A)) != i
            loo = max(loo, abs(PchipInterpolator(la[keep], y[keep])(la[i]) / y[i] - 1))
    R("PchipLoo", 100 * loo, "{:.1f}", "leave-one-out error (%) of the PCHIP interpolant in ln alpha (delay)")
    # delay added by moving the cut-off from eps_c to zero, f_n frozen at its value at eps_c (reference bed)
    R("CutoffAdd", 100 * derived.EPS_C * d["alpha=10.0"]["fn_c"] / d["alpha=10.0"]["finf"]
      / (d["alpha=10.0"]["Tc"] - (derived.EPS_0 - derived.EPS_C)), "{:.0f}")


def effective_gap():
    R("CNormal", EG["c_n"], "{:.2f}"); R("CollapseErr", 100 * EG["collapse_err"], "{:.1f}")
    a = [v["fn"]["mean"] for v in EG["alpha"].values()]
    R("CNormalMin", min(a), "{:.2f}"); R("CNormalMax", max(a), "{:.2f}")
    t = [v["ft"]["mean"] / v["ls_alpha"] for k, v in EG["sigma"].items() if k != "-0.9"]
    t += [v["ft"]["mean"] / v["ls_alpha"] for v in EG["eta"].values()]
    R("CtRatioMin", min(t), "{:.2f}"); R("CtRatioMax", max(t), "{:.2f}")


def budget():
    C = json.loads((HERE.parent / "data" / "creative.json").read_text())
    B = C["budget"]
    sh = lambda case, e, mode, k: 100 * B[case][e][mode][k] / B[case][e][mode]["D_tot"]
    R("BedShareN", sh("default", "0.03", "normal", "D_bed"), "{:.0f}")
    R("BedShareT", sh("default", "0.03", "tangential", "D_bed"), "{:.0f}")
    R("BedShareNOne", sh("alpha=1", "0.03", "normal", "D_bed"), "{:.0f}")
    R("BedShareTOne", sh("alpha=1", "0.03", "tangential", "D_bed"), "{:.0f}")
    R("ExtShareN", sh("default", "0.03", "normal", "D_ext"), "{:.0f}")
    R("ExtShareFar", sh("default", "5.0", "normal", "D_ext"), "{:.0f}")
    R("ExtShareWall", sh("wall", "0.03", "normal", "D_ext"), "{:.0f}")
    R("IntShareN", sh("default", "0.03", "normal", "D_int"), "{:.0f}")
    R("SlipShareMax", max(sh(c, e, m, "D_slip") for c in B for e in B[c] for m in ("normal", "tangential")), "{:.0f}")
    R("BedShareNHalf", sh("default", "0.5", "normal", "D_bed"), "{:.0f}")
    # maximum of the interior share of the normal power (spline in ln eps, maximised numerically)
    from scipy.interpolate import CubicSpline
    from scipy.optimize import minimize_scalar
    es = sorted(B["default"], key=float); le = np.log([float(e) for e in es])
    sp = CubicSpline(le, [sh("default", e, "normal", "D_int") for e in es])
    m = minimize_scalar(lambda x: -sp(x), bounds=(np.log(0.05), np.log(1.0)), method="bounded")
    R("IntShareMax", float(sp(m.x)), "{:.0f}", "largest interior share of the normal power (%)")
    R("IntShareMaxEps", float(np.exp(m.x)), "{:.2f}", "clearance of that maximum")
    err = []
    for e, v in C["slip"].items():
        for m in ("normal", "tangential"):
            est = v[m]["f"] - v[m]["I_tt"] / (6 * np.pi * 10.0)
            err.append((abs(est / B["default"][e][m]["f"] - 1), float(e)))
    R("SlipIdErrMax", 100 * max(err)[0], "{:.1f}")
    R("SlipIdErrFar", 100 * min(err)[0], "{:.2f}")
    fsw = derived.Curves("alpha=10.0")
    R("BudgetConsistency", max(abs(v["normal"]["f"] / fsw.fn(float(e)) - 1) for e, v in B["default"].items()),
      "{:.1e}", "f from the budget solves vs the sweep")



def robustness():
    """effect of raising the cut-off to eps_c = 0.1 (the continuum bound eta/alpha of the reference bed)"""
    th = np.radians(45)
    for nm, k in (("AlphaOne", "alpha=1.0"), ("Wall", "alpha=inf"), ("Drop", "alpha=10.0")):
        c = derived.Curves(k)
        R(f"PhiCTenth{nm}", np.degrees(c.approach_angle(th, 0.1)), "{:.0f}")
        d03 = c.contact_time(0, derived.EPS_C) - (derived.EPS_0 - derived.EPS_C)
        d10 = c.contact_time(0, 0.1) - (derived.EPS_0 - 0.1)
        R(f"DelayShift{nm}", 100 * (1 - d10 / d03), "{:.0f}", "reduction (%) of the delay when eps_c = 0.1")
    # separability of the delay with eps_c = 0.1
    A = (0.3, 1.0, 3.0, 10.0, 30.0, 100.0)
    Dl = lambda a, k: (derived.Curves(f"map,alpha={a},kappa={k}").contact_time(0, 0.1) - (derived.EPS_0 - 0.1))
    sep = 0.0
    for k in (0.0, 0.1, 1.0, 10.0, 100.0):
        r = np.array([Dl(a, k) / Dl(a, float('inf')) for a in A])
        sep = max(sep, r.max() / r.min() - 1)
    R("SepErrTenth", 100 * sep, "{:.0f}", "separability spread (%) with eps_c = 0.1")


def first_reflection():
    FR = json.loads((HERE.parent / "data" / "first_reflection.json").read_text())
    worst = 0.0
    for k, v in FR.items():
        e = np.array(v["eps"]); j = int(np.argmax(e))
        for q in ("fn", "ft"):
            worst = max(worst, abs(v[q + "_fr"][j] / v[q][j] - 1))
    R("FirstReflTen", worst, "{:.0e}", "largest relative difference, first reflection vs full solution at eps = 10")


def behaviour():
    """exact positions (root finding on the sweep splines) of the sign change of the rolling ratio"""
    from scipy.optimize import brentq
    for nm, k in (("DropWall", "alpha=inf"), ("Bubble", "kappa=0.0"), ("KappaTenth", "kappa=0.1"),
                  ("EtaQuarter", "eta=0.25"), ("BetaTenth", "beta=0.1")):
        c = derived.Curves(k)
        e = np.geomspace(derived.EPS_C, 5.0, 2000); v = c.chi(e)
        i = int(np.nonzero(np.sign(v[:-1]) != np.sign(v[1:]))[0][0])
        R(f"ChiZero{nm}", brentq(c.chi, e[i], e[i + 1]), "{:.2f}", f"clearance where chi changes sign ({k})")



def streamlines():
    """velocities on the plane z = 0 from the flow fields of fig:streamlines (eps = 0.1, reference drop)"""
    D = HERE.parent / "data" / "streamlines"
    L = {c: np.load(D / f"{c}.npz") for c in ("normal_wall", "normal_bed", "tangential_wall", "tangential_bed")}
    R("SlPermN", 100 * np.nanmax(abs(L["normal_bed"]["uz"][0])), "{:.0f}", "largest inflow into the bed (alpha=1), % of U")
    R("SlSlipN", 100 * np.nanmax(abs(L["normal_bed"]["ux"][0])), "{:.0f}", "largest slip of the bed surface, normal motion, % of U")
    R("SlPermT", 100 * np.nanmax(abs(L["tangential_bed"]["uz"][0])), "{:.0f}", "largest normal velocity at the bed (alpha=3), tangential, % of U")
    R("SlSlipT", 100 * np.nanmax(abs(L["tangential_bed"]["ux"][0])), "{:.0f}", "largest slip of the bed surface (alpha=3), tangential, % of U")
    R("SlWallRes", max(np.nanmax(np.hypot(L[c]["ux"][0], L[c]["uz"][0])) for c in ("normal_wall", "tangential_wall")),
      "{:.0e}", "largest velocity on the impermeable wall (check of the no-slip condition)")


def membrane():
    """oil drops on ceramic membranes: the least permeable end of the map (alpha = 100) against the wall"""
    EG = json.loads((HERE.parent / "data" / "effective_gap.json").read_text())
    th, E = np.radians(45), derived.EPS_0 - derived.EPS_C
    R("MemDepth", EG["c_n"] / 100.0, "{:.3f}", "equivalent-wall depth c_n/alpha at alpha = 100 (radii)")
    c, w = derived.Curves("map,alpha=100.0,kappa=1.0"), derived.Curves("alpha=inf")
    R("MemPhi", np.degrees(c.approach_angle(th, derived.EPS_C)), "{:.0f}", "landing angle, drop kappa=1, alpha=100, theta=45")
    R("MemDelay", 100 * (c.contact_time(0) - E) / (w.contact_time(0) - E), "{:.0f}", "delay at alpha=100 as % of the wall delay (kappa=1)")


if __name__ == "__main__":
    setup(); convergence(); resistance(); rolling(); descent(); effective_gap(); budget(); robustness(); first_reflection(); behaviour(); streamlines(); membrane()
