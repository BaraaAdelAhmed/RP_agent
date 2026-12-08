"""Record the numbers of Tables 2-6 and the quoted results as \\val macros, and write the LaTeX bodies of the
tables to notes/tables_generated.tex (copied into sections/validation.tex and sections/descent.tex; numbers appear only as macros)."""
import json, pathlib, sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from rp_agent.numbers import record
import validation as V
import benchmarks as B
import derived, sweep

L = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
GEN = []


def rec(name, value, fmt="{:.4f}", desc=""):
    record(name, value, fmt=fmt, desc=desc)
    return "\\val" + name


def brenner(delta):
    a = np.arccosh(1 / delta)
    s = 0.0
    for n in range(1, int(300 / a) + 2):
        k = n * (n + 1) / ((2 * n - 1) * (2 * n + 3))
        s += k * ((2 * np.sinh((2 * n + 1) * a) + (2 * n + 1) * np.sinh(2 * a))
                  / (4 * np.sinh((n + .5) * a) ** 2 - (2 * n + 1) ** 2 * np.sinh(a) ** 2) - 1)
    return 4 / 3 * np.sinh(a) * s


def one(**m):
    r = V.results(**m)
    if not r:
        return None
    return max(r, key=lambda q: q['N'])


def table2():
    rows = []
    worst = 0.0
    for i, h in enumerate((1.0453, 1.1276, 1.5431, 2.3524, 3.7622)):
        I, II = one(table=2, method="I", h=h), one(table=2, method="II", h=h)
        worst = max(worst, abs(II['f_n'] / brenner(1 / h) - 1))
        c = []
        c.append(rec(f"TbTwoBr{L[i]}", brenner(1 / h), desc=f"Brenner f_n, h/a={h}"))
        c.append(rec(f"TbTwoFnII{L[i]}", II['f_n'], desc=f"f_n method II, h/a={h}"))
        for k, nm in (("f_tt", "Ftt"), ("g_rr", "Grr")):
            c.append(rec(f"TbTwo{nm}I{L[i]}", I[k]) if I else "--")
            c.append(rec(f"TbTwo{nm}II{L[i]}", II[k]))
        c.append(rec(f"TbTwoFtrII{L[i]}", II['f_tr'], fmt="{:.5f}"))
        c.append(rec(f"TbTwoGrtII{L[i]}", II['g_rt'], fmt="{:.5f}"))
        rows.append(f"{h} & " + " & ".join(c) + " \\\\")
    rec("BrennerAgree", worst, fmt="{:.0e}", desc="max |f_n(II)/Brenner - 1| over Table 2")
    GEN.append("% Table 2 rows: h/a & Brenner & f_n(II) & f_tt(I) & f_tt(II) & g_rr(I) & g_rr(II) & f_tr(II) & g_rt(II)")
    GEN.extend(rows)


def table3():
    finf = 0.875
    GEN.append("% Table 3 rows: (eta, alpha) source & delta = 0.2 0.4 0.6 0.8 0.9")
    worst = 0.0; agree = 0.0
    for j, ((eta, a), row) in enumerate(B.FALTAS2021_TABLE2.items()):
        lines = {"pub": [], "I": [], "II": []}
        for i, d in enumerate(sorted(row)):
            kw = dict(table=3, src="T2", h=1 / d, eta=eta, alpha=(10.0 if a is None else a),
                      wall=('noslip' if a is None else None))
            I, II = one(method="I", **kw), one(method="II", **kw)
            lines["pub"].append(rec(f"TbThrPub{L[j]}{L[i]}", row[d], desc="Faltas et al. 2021, Table 2"))
            lines["I"].append(rec(f"TbThrI{L[j]}{L[i]}", I['f_n'] / finf))
            lines["II"].append(rec(f"TbThrII{L[j]}{L[i]}", II['f_n'] / finf))
            worst = max(worst, abs(II['f_n'] / finf / row[d] - 1))
            agree = max(agree, abs(I['f_n'] / II['f_n'] - 1))
        lab = f"$\\eta={eta}$, $\\alpha=" + ("\\infty" if a is None else f"{a:g}") + "$"
        GEN.append(f"\\multirow{{3}}{{*}}{{{lab}}} & Faltas et al. & " + " & ".join(lines["pub"]) + " \\\\")
        GEN.append(" & Method I & " + " & ".join(lines["I"]) + " \\\\")
        GEN.append(" & Method II & " + " & ".join(lines["II"]) + " \\\\ \\midrule")
    rec("FaltasMaxDev", 100 * worst, fmt="{:.1f}", desc="max deviation (%) of the 2021 Table 2 from method II")
    import bipolar_wall
    for i, d in ((3, 0.8), (4, 0.9)):
        rec(f"TbThrBipolar{L[i]}", bipolar_wall.solve(d, 5.0)[0], desc="slip sphere at a rigid wall, bipolar stream function")
    rec("FaltasMethodAgree", agree, fmt="{:.0e}", desc="max relative difference I vs II on Table 3 entries")
    w1 = 0.0
    for a, row in B.FALTAS2021_TABLE1.items():
        for d, v in row.items():
            if d > 0.9:
                continue
            II = one(method="II", table=3, src="T1", h=1 / d, alpha=a)
            w1 = max(w1, abs(II['f_n'] / finf / v - 1))
    rec("FaltasTabOneMaxDev", 100 * w1, fmt="{:.1f}", desc="max deviation (%) of the 2021 Table 1 (delta<=0.9)")


def table4():
    GEN.append("% Table 4 rows: kappa & h/a & f_n(I) & f_n(II) & f_t(I) & f_t(II) & f_inf & first reflection n & t")
    for i, k in enumerate((0.0, 1.0, 10.0)):
        fi = derived.finf(k, float('inf'))
        for j, h in enumerate((1.5, 2.0, 3.0, 5.0)):
            I, II = one(table=4, method="I", kappa=k, h=h), one(table=4, method="II", kappa=k, h=h)
            c = [rec(f"TbFouFnI{L[i]}{L[j]}", I['f_n']), rec(f"TbFouFnII{L[i]}{L[j]}", II['f_n']),
                 rec(f"TbFouFtI{L[i]}{L[j]}", I['f_t']), rec(f"TbFouFtII{L[i]}{L[j]}", II['f_t']),
                 rec(f"TbFouRn{L[i]}{L[j]}", fi / (1 - 9 / 8 * fi / h)),
                 rec(f"TbFouRt{L[i]}{L[j]}", fi / (1 - 9 / 16 * fi / h))]
            GEN.append(f"{k:g} & {h:g} & " + " & ".join(c) + " \\\\")


def table5():
    GEN.append("% Table 5 rows: particle & eps & f_n & dN(II) & I-II & f_t & dN(II) & I-II & reciprocity")
    worst = 0.0
    for i, (k, nm) in enumerate(((0.0, "bubble"), (1.0, "drop"), (float('inf'), "slip solid"))):
        for j, e in enumerate((0.03, 0.1, 1.0, 3.0)):
            R2 = sorted(V.results(table=5, method="II", kappa=k, h=1 + e), key=lambda r: r['N'])
            R1 = sorted(V.results(table=5, method="I", kappa=k, h=1 + e), key=lambda r: r['N'])
            c = []
            for q, nmq in (("f_n", "Fn"), ("f_t", "Ft")):
                c.append(rec(f"TbFivVal{nmq}{L[i]}{L[j]}", R2[-1][q], fmt="{:.5f}"))
                c.append(rec(f"TbFivConv{nmq}{L[i]}{L[j]}", abs(R2[-1][q] / R2[-2][q] - 1), fmt="{:.0e}"))
                if R1:
                    dd = abs(R1[-1][q] / R2[-1][q] - 1)
                    worst = max(worst, dd) if e >= 0.1 else worst
                    c.append(rec(f"TbFivDiff{nmq}{L[i]}{L[j]}", dd, fmt="{:.0e}"))
                else:
                    c.append("--")
            if np.isinf(k):
                r = R2[-1]
                c.append(rec(f"TbFivRec{L[j]}", abs(r['f_tr'] - 4 / 3 * r['g_rt']) / abs(r['f_tr']), fmt="{:.0e}"))
            else:
                c.append("--")
            GEN.append(f"{nm} & {e:g} & " + " & ".join(c) + " \\\\")
    rec("MethodAgreeMax", worst, fmt="{:.0e}", desc="max I-II relative difference, eps >= 0.1, Table 5")


def table6():
    """decade elasticities S = d ln Q / d ln p from the parametric families, central where possible."""
    def Q(name):
        c = derived.Curves(name)
        return {"fn_c": c.fn(derived.EPS_C), "fn_1": c.fn(1.0), "ft_c": c.ft(derived.EPS_C), "ft_1": c.ft(1.0),
                "ratio_c": c.fn(derived.EPS_C) / c.ft(derived.EPS_C),
                "dT": c.contact_time() - (derived.EPS_0 - derived.EPS_C)}
    pairs = {"alpha": ("alpha=3.0", "alpha=30.0", np.log(10)), "kappa": ("kappa=0.1", "kappa=10.0", np.log(100)),
             "beta": ("beta=1.0", "alpha=10.0", np.log(10)), "eta": ("eta=0.5", "eta=2.0", np.log(4))}
    GEN.append("% Table 6 rows: output & S_alpha & S_kappa & S_beta & S_eta & dlnQ/dsigma (alpha=3)")
    outs = ["fn_c", "fn_1", "ft_c", "ft_1", "ratio_c", "dT"]
    sig = (Q("alpha=3,sigma=-0.5"), Q("alpha=3,sigma=0.5"))
    res = {o: [] for o in outs}
    for p, (lo, hi, dl) in pairs.items():
        ql, qh = Q(lo), Q(hi)
        for o in outs:
            res[o].append(np.log(qh[o] / ql[o]) / dl)
    for i, o in enumerate(outs):
        c = [rec(f"TbSix{L[i]}{L[j]}", v, fmt="{:.3f}") for j, v in enumerate(res[o])]
        c.append(rec(f"TbSix{L[i]}S", np.log(sig[1][o] / sig[0][o]), fmt="{:.3f}"))  # d ln Q / d sigma, step 1
        GEN.append(f"{o} & " + " & ".join(c) + " \\\\")


if __name__ == "__main__":
    which = sys.argv[1:] or ["2", "3", "4", "5", "6"]
    for t in which:
        {"2": table2, "3": table3, "4": table4, "5": table5, "6": table6}[t]()
    (HERE.parent / "notes" / "tables_generated.tex").write_text("\n".join(GEN) + "\n")
    print("\n".join(GEN))
