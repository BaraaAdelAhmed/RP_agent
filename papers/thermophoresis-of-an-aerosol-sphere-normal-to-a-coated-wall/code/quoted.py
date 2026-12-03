"""Every number quoted in the discussion of Figs. 2-17 (Secs. 4 and 5.1), computed directly with the solver."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):  # before numpy: one BLAS thread per process
    os.environ.setdefault(_v, "1")

import numpy as np
from multiprocessing import Pool
from scipy.optimize import brentq, minimize_scalar
from solver import solve
from common import UNCOATED, COATED
from rp_agent.numbers import record

F3, F2, P0 = "{:.3f}", "{:.2f}", "{:.0f}"


def U(ab, base, **kw):
    p = dict(base); p.update(kw)
    if "Ct" in kw and "Cm" not in kw:
        p["Cm"] = kw["Ct"] / 2
    return solve(ab, **p)


def root_ab(base, lo=0.3, hi=0.995, **kw):
    g = np.linspace(lo, hi, 60); u = [U(x, base, **kw) for x in g]
    for i in range(len(g) - 1):
        if u[i] > 0 >= u[i + 1]:
            return brentq(lambda x: U(x, base, **kw), g[i], g[i + 1], xtol=1e-7)
    return np.nan


def root_par(ab, base, key, lo, hi, log=False, **kw):
    f = (lambda q: U(ab, base, **{key: 10 ** q}, **kw)) if log else (lambda q: U(ab, base, **{key: q}, **kw))
    a, b = (np.log10(lo), np.log10(hi)) if log else (lo, hi)
    g = np.linspace(a, b, 40); u = [f(x) for x in g]
    for i in range(len(g) - 1):
        if u[i] * u[i + 1] < 0:
            r = brentq(f, g[i], g[i + 1], xtol=1e-9)
            return 10 ** r if log else r
    return np.nan


def rec(name, v, fmt=F3, desc=""):
    record(name, v, fmt, desc)
    return v


def jobs():
    """Independent groups of numbers, run in parallel; each returns a list of (name, value, fmt, desc)."""
    out = []

    def g_fig02():
        r = []
        for nm, k in (("Tenth", 0.1), ("One", 1.0), ("Ten", 10.0), ("Hundred", 100.0)):
            r.append((f"KpUnc{nm}", U(0.9, UNCOATED, ks=k), F3, f"fig2a a/b=0.9 ks={k}"))
            r.append((f"KpCoat{nm}", U(0.9, COATED, ks=k), F3, f"fig2b a/b=0.9 ks={k}"))
        return r

    def g_fig03():
        return [(f"KpRoot{nm}", root_par(ab, COATED, "ks", 1, 1000, log=True), fmt, f"ks where U=0, coated, a/b={ab}")
                for nm, ab, fmt in (("Nine", 0.9, "{:.0f}"), ("NineFive", 0.95, "{:.1f}"), ("NineNine", 0.99, "{:.1f}"))]

    def g_fig04():
        r = []
        for nm, c in (("Zero", 0.0), ("Small", 0.02), ("Tenth", 0.1), ("Fifth", 0.2)):
            r.append((f"CtUnc{nm}", U(0.9, UNCOATED, Ct=c), F3, f"fig4a a/b=0.9 Ct={c}"))
            r.append((f"CtCoat{nm}", U(0.9, COATED, Ct=c), F3, f"fig4b a/b=0.9 Ct={c}"))
        m = minimize_scalar(lambda x: U(x, COATED, Ct=0.0), bounds=(0.9, 0.99), method="bounded", options={"xatol": 1e-5})
        r += [("CtZeroMin", m.fun, F3, "min U/U0, coated, Ct=0"), ("CtZeroMinAb", m.x, F2, "a/b of the minimum"),
              ("CtZeroNineNine", U(0.99, COATED, Ct=0.0), F3, "coated Ct=0 a/b=0.99")]
        return r

    def g_fig05():
        r = [("CtUncLoNineNine", U(0.99, UNCOATED, Ct=0.0), F3, "uncoated a/b=0.99 Ct=0"),
             ("CtUncHiNineNine", U(0.99, UNCOATED, Ct=0.5), F3, "uncoated a/b=0.99 Ct=0.5"),
             ("CtRootNine", root_par(0.9, COATED, "Ct", 0, 0.5), F3, "Ct where U=0, a/b=0.9"),
             ("CtRootNineNine", root_par(0.99, COATED, "Ct", 0.05, 0.5), F3, "Ct where U=0, a/b=0.99")]
        m = minimize_scalar(lambda c: U(0.99, COATED, Ct=c), bounds=(0.0, 0.1), method="bounded", options={"xatol": 1e-5})
        r += [("CtMinNineNine", m.fun, F3, "min over Ct at a/b=0.99"), ("CtMinAtNineNine", m.x, F3, "Ct of the minimum")]
        return r

    def g_fig06():
        r = []
        for kn, k in (("Tenth", 0.1), ("Ten", 10.0)):
            r.append((f"DUnc{kn}", U(0.9, UNCOATED, ks=k), F3, f"uncoated ks={k} a/b=0.9"))
            for dn, d in (("Hundredth", 0.01), ("Tenth", 0.1), ("Third", 0.3), ("One", 1.0)):
                r.append((f"D{dn}Ks{kn}", U(0.9, COATED, ks=k, d=d), F3, f"fig6 ks={k} d={d}"))
        sat = max(abs(U(x, COATED, ks=k, d=10.0) - U(x, COATED, ks=k, d=1.0))
                  for k in (0.1, 10.0) for x in (0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.99))
        r.append(("DSat", sat, F3, "max |U(d=10)-U(d=1)|"))
        return r

    def g_fig07():
        return [("DLoKsTenthNine", U(0.9, COATED, ks=0.1, d=1e-3), F3, ""), ("DHiKsTenthNine", U(0.9, COATED, ks=0.1, d=10.0), F3, ""),
                ("DLoKsTenthNineNine", U(0.99, COATED, ks=0.1, d=1e-3), F3, ""),
                ("DHiKsTenthNineNine", U(0.99, COATED, ks=0.1, d=10.0), F3, ""),
                ("DRootNineNine", root_par(0.99, COATED, "d", 1e-3, 10, log=True), F3, "d/a where U=0, ks=10, a/b=0.99")]

    def g_fig08():
        r = []
        for sn, sg in (("NoCreep", 0.0), ("Creep", 1.0)):
            vals = [U(0.9, UNCOATED, sigma=sg)] + [U(0.9, COATED, d=10.0, kc=k, sigma=sg) for k in (10, 1, 0.1, 0.01)]
            for vn, v in zip(("Iso", "KcTen", "KcOne", "KcTenth", "KcHundredth"), vals):
                r.append((f"Thick{sn}{vn}", v, F3, f"fig8 sigma={sg}"))
            r.append((f"Thick{sn}Pct", 100 * (vals[-1] - vals[0]) / vals[0], P0, "percent change iso -> kc=0.01"))
        return r

    def g_fig09():
        return [("KcLoKsTenth", U(0.9, COATED, ks=0.1, kc=0.01), F3, ""), ("KcHiKsTenth", U(0.9, COATED, ks=0.1, kc=100.0), F3, ""),
                ("KcRootNineFive", root_par(0.95, COATED, "kc", 0.01, 100, log=True), F3, "kc where U=0, a/b=0.95"),
                ("KcRootNineNine", root_par(0.99, COATED, "kc", 0.01, 100, log=True), F2, "kc where U=0, a/b=0.99")]

    def g_fig10():
        r = []
        for kn, k in (("Tenth", 0.1), ("Ten", 10.0)):
            u0 = U(0.8, UNCOATED, ks=k)
            best = [100 * (U(0.8, COATED, ks=k, d=d, kc=kc) - u0) / u0 for d in np.logspace(-2, 1, 13) for kc in np.logspace(-2, 2, 17)]
            r.append((f"MapMax{kn}", max(best) if k < 1 else -min(best), P0, f"largest |dU| %, ks={k}"))
        u0 = U(0.8, UNCOATED, ks=10.0)
        for nm, kc in (("A", 0.01), ("B", 10 ** -1.5), ("C", 0.1)):
            r.append((f"MapThin{nm}", 100 * (U(0.8, COATED, ks=10.0, kc=kc, d=kc) - u0) / u0, "{:.1f}", f"d/kc=1, kc={kc}"))
        return r

    def g_fig11():
        r = [("SigUncZero", U(0.9, UNCOATED, sigma=0.0), F3, ""), ("SigUncTwo", U(0.9, UNCOATED, sigma=2.0), F3, ""),
             ("SigCoatZero", U(0.9, COATED, sigma=0.0), F3, ""), ("SigCoatTwo", U(0.9, COATED, sigma=2.0), F3, ""),
             ("SigUncTwoNineNine", U(0.99, UNCOATED, sigma=2.0), F3, "")]
        return r

    def g_fig12():
        r = [("SigUncZeroFive", U(0.5, UNCOATED, sigma=0.0), F3, ""), ("SigUncTwoFive", U(0.5, UNCOATED, sigma=2.0), F3, ""),
             ("SigUncZeroNineNine", U(0.99, UNCOATED, sigma=0.0), F3, ""),
             ("SigCoatZeroFive", U(0.5, COATED, sigma=0.0), F3, ""), ("SigCoatTwoFive", U(0.5, COATED, sigma=2.0), F3, "")]
        for nm, ab in (("Nine", 0.9), ("NineFive", 0.95), ("NineNine", 0.99)):
            u0, u1 = U(ab, COATED, sigma=0.0), U(ab, COATED, sigma=1.0)
            r.append((f"SigRoot{nm}", -u0 / (u1 - u0), F2, f"sigma where U=0 (linear), a/b={ab}"))
        return r

    def g_fig13():
        return [("CmwUncZero", U(0.9, UNCOATED, Cmw=0.0), F3, ""), ("CmwUncFifth", U(0.9, UNCOATED, Cmw=0.2), F3, ""),
                ("CmwCoatZero", U(0.9, COATED, Cmw=0.0), F3, ""), ("CmwCoatFifth", U(0.9, COATED, Cmw=0.2), F3, ""),
                ("CmwUncRoot", root_ab(UNCOATED, 0.9, 0.999, Cmw=0.0), F3, "uncoated no-slip wall, a/b where U=0")]

    def g_fig14():
        r = [("CmwUncQuarter", U(0.9, UNCOATED, Cmw=0.25), F3, ""), ("CmwCoatQuarter", U(0.9, COATED, Cmw=0.25), F3, "")]
        for nm, ab in (("Nine", 0.9), ("NineFive", 0.95), ("NineNine", 0.99)):
            r.append((f"CmwRoot{nm}", root_par(ab, COATED, "Cmw", 0, 0.25), F3, f"Cmw where U=0, a/b={ab}"))
        r.append(("CmwUncRootNineNine", root_par(0.99, UNCOATED, "Cmw", 0, 0.05), F3, "uncoated, a/b=0.99"))
        return r

    def g_fig15():
        return [("CtwUncZero", U(0.9, UNCOATED, Ctw=0.0), F3, ""), ("CtwUncFour", U(0.9, UNCOATED, Ctw=0.4), F3, ""),
                ("CtwThinZero", U(0.9, COATED, d=0.01, Ctw=0.0), F3, "thin coating d/kc=0.1, Ctw=0"),
                ("CtwUncTenth", U(0.9, UNCOATED, Ctw=0.1), F3, "uncoated Ctw=0.1")]

    def g_fig16():
        return [("CtwUncHalf", U(0.9, UNCOATED, Ctw=0.5), F3, ""),
                ("CtwUncZeroNineNine", U(0.99, UNCOATED, Ctw=0.0), F3, ""), ("CtwUncHalfNineNine", U(0.99, UNCOATED, Ctw=0.5), F3, ""),
                ("CtwCoatZero", U(0.9, COATED, Ctw=0.0), F3, ""), ("CtwCoatHalf", U(0.9, COATED, Ctw=0.5), F3, ""),
                ("CtwCoatZeroNineNine", U(0.99, COATED, Ctw=0.0), F3, ""), ("CtwCoatHalfNineNine", U(0.99, COATED, Ctw=0.5), F3, "")]

    def g_fig17():
        r = []
        for kn, k in (("Ten", 10.0), ("Tenth", 0.1)):
            uB, uA = U(0.9, UNCOATED, ks=k, sigma=0.0), U(0.9, UNCOATED, ks=k, sigma=1.0)
            cB, cA = U(0.9, COATED, ks=k, sigma=0.0), U(0.9, COATED, ks=k, sigma=1.0)
            r += [(f"SepUncNoCreep{kn}", uB, F3, ""), (f"SepUncCreep{kn}", uA, F3, ""),
                  (f"SepCoatNoCreep{kn}", cB, F3, ""), (f"SepCoatCreep{kn}", cA, F3, ""),
                  (f"SepThermal{kn}", abs(cB - uB), F3, "coating effect without creep"),
                  (f"SepCreepUnc{kn}", abs(uA - uB), F3, "creep effect, uncoated"),
                  (f"SepCreepCoat{kn}", abs(cA - cB), F3, "creep effect, coated"),
                  (f"SepTotal{kn}", abs(cA - uA), F3, "total coating effect")]
            if k == 10.0:
                tot = uA - cA
                r += [("SepThermalPct", 100 * (uB - cB) / uB, P0, "% reduction without creep"),
                      ("SepCreepShare", 100 * ((uA - cA) - (uB - cB)) / tot, P0, "% of the total from the extra creep"),
                      ("SepThermalShare", 100 * (uB - cB) / tot, P0, "% of the total from the thermal effect")]
            else:
                r += [("SepFactorNine", cA / uA, F2, "coated/uncoated, ks=0.1, a/b=0.9"),
                      ("SepFactorNineNine", U(0.99, COATED, ks=k) / U(0.99, UNCOATED, ks=k), F2, "a/b=0.99")]
        return r

    def g_neutral():
        f = lambda q: U(0.9, COATED, ks=10 ** q) - U(0.9, UNCOATED, ks=10 ** q)
        return [("KsCross", 10 ** brentq(f, -1, 1.5, xtol=1e-10), F3, "ks where coated = uncoated, a/b=0.9 (computed)"),
                ("KsNeutral", 1 / (1 - COATED["Ct"]), F3, "1/(1-Ct*), reference Ct*")]

    def g_kmax():
        # bare wall: the maximum of U/U0 over k* passes through the neutral conductivity 1/(1 - Ct*) at this a/b
        kn = 1 / (1 - UNCOATED["Ct"])
        sl = lambda ab: U(ab, UNCOATED, ks=kn * (1 + 1e-4)) - U(ab, UNCOATED, ks=kn * (1 - 1e-4))
        out = [("KsMaxNeutralAb", brentq(sl, 0.3, 0.8, xtol=1e-7), F3, "a/b where dU/dk* = 0 at k* = 1/(1-Ct*), bare wall")]
        for nm, ab in (("Half", 0.5), ("NineNine", 0.99)):
            m = minimize_scalar(lambda q: -U(ab, UNCOATED, ks=10 ** q), bounds=(-1, 1), method="bounded",
                                options={"xatol": 1e-6})
            out.append((f"KsMax{nm}", 10 ** m.x, "{:.2f}", f"k* of the maximum of U/U0 over k*, bare wall, a/b={ab}"))
        return out

    def g_deposit():
        dep = dict(COATED, kc=1.5, d=10.0)
        return [("DepKsTen", U(0.9, dep), F3, "U/U0 at a/b=0.9, deposit kc=1.5 d=10, ks=10"),
                ("DepKsTenth", U(0.9, dep, ks=0.1), F3, "U/U0 at a/b=0.9, deposit, ks=0.1"),
                ("DepKsTenNineNine", U(0.99, dep), F3, "U/U0 at a/b=0.99, deposit, ks=10"),
                ("UncKsTenNineNine", U(0.99, UNCOATED), F3, "U/U0 at a/b=0.99, uncoated, ks=10")]

    return [g_neutral, g_kmax, g_deposit, g_fig02, g_fig03, g_fig04, g_fig05, g_fig06, g_fig07, g_fig08, g_fig09, g_fig10, g_fig11, g_fig12, g_fig13,
            g_fig14, g_fig15, g_fig16, g_fig17]


def run(i):
    return jobs()[i]()


if __name__ == "__main__":
    with Pool(4) as pool:
        res = pool.map(run, range(len(jobs())))
    vals = {}
    for group in res:
        for name, v, fmt, desc in group:
            vals[name] = rec(name, v, fmt, desc)
            print(f"{name:24s} {fmt.format(v)}")
    rec("CreepRatio", vals["SepCreepCoatTen"] / vals["SepCreepUncTen"], "{:.1f}", "creep effect coated/uncoated, ks=10")
    rec("CmwUncRootGap", 1 / vals["CmwUncRoot"] - 1, "{:.3f}", "gap (b-a)/a at the uncoated no-slip sign change")
