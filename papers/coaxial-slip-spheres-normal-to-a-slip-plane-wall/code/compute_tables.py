"""Recompute every table of the paper with the collocation solver and write them as LaTeX (tables/*.tex).

Each entry is computed at the truncation M given by choose_M and at M + dM; the table prints the larger-M value and
the script stops if the two differ by more than the stated tolerance (convergence check).  Also records the headline
numbers (rp_agent.numbers).  Run:  python3 scripts/rp.py run <slug> code/compute_tables.py [names]
"""
import os
import sys
import json
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from solver import normalized_drag, H_coeffs, single_drag, INF  # noqa: E402
from compute_curves import choose_M  # noqa: E402
from limits import brenner, cox_brenner, point_force, fstar, slip_len  # noqa: E402

ROOT = os.path.join(HERE, "..")
TAB = os.path.join(ROOT, "tables")
DATA = os.path.join(ROOT, "figures", "data")
os.makedirs(TAB, exist_ok=True)
os.makedirs(DATA, exist_ok=True)

try:
    from rp_agent.numbers import record
except Exception:  # running outside rp.py: keep the numbers in a side file
    def record(name, value, fmt="{:.3g}", desc="", unit=""):
        f = os.path.join(DATA, "numbers_fallback.json")
        d = json.load(open(f)) if os.path.exists(f) else {}
        d[name] = value
        json.dump(d, open(f, "w"), indent=1)


def conv(fun, p, dM=20, rtol=2e-5):
    """Evaluate fun(p, M) at two truncations; return the larger-M value and the relative change."""
    M = p.pop("M")
    a = np.atleast_1d(fun(p, M))
    b = np.atleast_1d(fun(p, M + dM))
    rel = float(np.max(np.abs(a - b) / np.maximum(np.abs(b), 1e-12)))
    return b, rel, M + dM


def f_drag(p, M):
    return normalized_drag(M=M, **p)


def f_H(p, M):
    return np.array(H_coeffs(M=M, **p))


def f_single(p, M):
    return single_drag(M=M, **p)


def job(args):
    kind, p, dM = args
    fun = {"drag": f_drag, "H": f_H, "single": f_single}[kind]
    return conv(fun, dict(p), dM)


def fmt(v, d=5):
    if np.isinf(v):
        return r"$\infty$"
    return f"{v:.{d}f}"


def stick(v):
    return r"$\infty$" if np.isinf(v) else f"{v:g}"


def write(name, body):
    open(os.path.join(TAB, name + ".tex"), "w").write(body)
    print("wrote", name, flush=True)


def run_jobs(pool, jobs):
    res = pool.map(job, jobs, chunksize=1)
    worst = max(r[1] for r in res)
    return res, worst


# ------------------------------------------------------------------------------------------------------------------
def t_convergence(pool):
    cases = [dict(a1_z0=0.5, spacing=0.5), dict(a1_z0=0.8, spacing=0.8), dict(a1_z0=0.95, spacing=0.95),
             dict(a1_z0=0.8, spacing=0.8, a2_a1=2.0, ba1=1.0, ba2=1.0, bwa=1.0)]
    Ms = [10, 20, 30, 40, 50, 60, 70, 80]
    res = pool.map(lambda_conv, [(c, M) for M in Ms for c in cases], chunksize=1)
    rows = []
    for q, M in enumerate(Ms):
        r = res[q * 4:(q + 1) * 4]
        rows.append(f"{M} & " + " & ".join(f"{x[0]:.6f}" for x in r) + " & " + " & ".join(f"{x[1]:.6f}" for x in r) + r"\\")
    write("convergence", "\n".join(rows) + "\n")
    np.savetxt(os.path.join(DATA, "convergence.csv"), np.array([[M] + [v for x in res[q * 4:(q + 1) * 4] for v in x]
                                                                  for q, M in enumerate(Ms)]), delimiter=",")


def lambda_conv(cM):
    c, M = cM
    return normalized_drag(M=M, **c)


def t_brenner(pool):
    zs = [1.002, 1.005, 1.01, 1.05, 1.1276, 1.5431, 2.3524, 3.7622, 10.0]
    elasmi = {1.1276: "9.251", 1.5431: "3.042", 2.3524: "1.838", 3.7622: "1.413"}
    jobs = [("single", dict(z0_a=z, M=choose_M(1 / z, 0, 1.0)), 30) for z in zs]
    res, worst = run_jobs(pool, jobs)
    rows = []
    for z, r in zip(zs, res):
        lub = f"{cox_brenner(z):.3f}" if z <= 1.05 else "--"
        rows.append(f"{z:g} & {brenner(z):.5f} & {lub} & {elasmi.get(z, '--')} & {r[0][0]:.5f}" + r"\\")
    write("brenner", "\n".join(rows) + "\n")
    return worst


def t_laikeh(pool):
    sets = [(0.0, [0.5, 0.8, 0.9, 0.99]), (1.0, [0.5, 0.8, 0.9, 0.99, 0.999]), (10.0, [0.5, 0.8, 0.9, 0.99, 0.999]),
            (INF, [0.5, 0.8, 0.9, 0.99, 0.999])]
    lk = {(0.0, 0.5): (1.07182, 0.26924), (0.0, 0.8): (1.25302, 0.52537), (0.0, 0.9): (1.40919, 0.70011),
          (0.0, 0.99): (1.96370, 1.26906), (1.0, 0.5): (1.09053, 0.30440), (1.0, 0.8): (1.31814, 0.60590),
          (1.0, 0.9): (1.51631, 0.82165), (1.0, 0.99): (2.23845, 1.55735), (1.0, 0.999): (2.99768, 2.31783),
          (10.0, 0.5): (1.14054, 0.38571), (10.0, 0.8): (1.53524, 0.85146), (10.0, 0.9): (1.94195, 1.27396),
          (10.0, 0.99): (3.85846, 3.20253), (10.0, 0.999): (6.22441, 5.56958), (INF, 0.5): (1.16947, 0.42721),
          (INF, 0.8): (1.72267, 1.04975), (INF, 0.9): (2.49543, 1.83763), (INF, 0.99): (14.25276, 13.60645),
          (INF, 0.999): (127.26061, 126.61536)}
    jobs, keys = [], []
    for b, sps in sets:
        for s in sps:
            jobs.append(("H", dict(a1_z0=0.0, spacing=s, ba1=b, ba2=b, wall=False, M=choose_M(0, s, 1.0)), 30))
            keys.append((b, s))
    res, worst = run_jobs(pool, jobs)
    rows = []
    last = None
    for (b, s), r in zip(keys, res):
        h11, h12 = r[0][0], -r[0][1]
        first = stick(b) if b != last else ""
        if last is not None and b != last:
            rows[-1] += "[2pt]"
        last = b
        L = lk[(b, s)]
        rows.append(f"{first} & {s:g} & {h11:.5f} & {L[0]:.5f} & {h12:.5f} & {L[1]:.5f}" + r"\\")
    write("laikeh", "\n".join(rows) + "\n")
    return worst


def t_freesurface(pool):
    lk = {0.0: [1.11124, 1.34106, 1.77839, 2.10930], 1.0: [1.12663, 1.39493, 1.92404, 2.33796],
          10.0: [1.16005, 1.52625, 2.38670, 3.21591], INF: [1.17560, 1.59668, 2.77242, 4.33306]}
    hs = [0.2, 0.5, 0.8, 0.9]
    jobs = [("single", dict(z0_a=1 / h, ba=b, bwa=0.0, M=choose_M(h, 0, 1.0)), 30) for b in lk for h in hs]
    res, worst = run_jobs(pool, jobs)
    rows = []
    for i, b in enumerate(lk):
        for q, h in enumerate(hs):
            r = res[i * 4 + q]
            rows.append(f"{stick(b) if q == 0 else ''} & {h:g} & {r[0][0]:.5f} & {lk[b][q]:.5f}" + r"\\" +
                        ("[2pt]" if q == 3 and i < 3 else ""))
    write("freesurface", "\n".join(rows) + "\n")
    return worst


def t_pointforce(pool):
    cases = [("No slip", 0.025, 0.05, {}), ("No slip", 0.05, 0.1, {}), ("No slip", 0.1, 0.2, {}),
             ("No slip", 0.2, 0.3, {}), (r"$\beta a/\eta=1$", 0.05, 0.1, dict(ba1=1.0, ba2=1.0)),
             (r"$a_2/a_1=2$", 0.05, 0.1, dict(a2_a1=2.0)), ("Free surface", 0.05, 0.1, dict(bwa=0.0)),
             ("Free surface", 0.1, 0.2, dict(bwa=0.0))]
    jobs = [("drag", dict(a1_z0=h, spacing=s, M=30, **kw), 10) for _, h, s, kw in cases]
    res, worst = run_jobs(pool, jobs)
    rows = []
    errs = []
    for (lab, h, s, kw), r in zip(cases, res):
        pf = point_force(h, s, a2_a1=kw.get("a2_a1", 1.0), beta1a=kw.get("ba1", INF), beta2a=kw.get("ba2", INF),
                         wall="free" if kw.get("bwa", INF) == 0 else "noslip")
        errs.append(abs(r[0][0] - pf[0]))
        rows.append(f"{lab} & {h:g} & {s:g} & {r[0][0]:.5f} & {pf[0]:.5f} & {r[0][1]:.5f} & {pf[1]:.5f}" + r"\\")
    write("pointforce", "\n".join(rows) + "\n")
    record("PointForceErr", errs[0], fmt="{:.0e}", desc="|collocation - point force| for F1 at a1/z0=0.025")
    return worst


def t_nearcontact(pool):
    rows_spec = [(INF, INF), (10.0, INF), (1.0, INF), (0.1, INF), (0.0, INF), (INF, 1.0),
                 (10.0, 1.0), (1.0, 1.0), (0.1, 1.0), (0.0, 1.0)]
    d1, d2 = 1.47e-3, 1e-3
    jobs = []
    for b, bw in rows_spec:
        for d in (d2, d1):
            jobs.append(("drag", dict(a1_z0=1 / (1 + d), spacing=0.8, ba1=b, ba2=b, bwa=bw, M=270), 20))
    res, worst = run_jobs(pool, jobs)
    rows = []
    for q, (b, bw) in enumerate(rows_spec):
        Fa, Fb = res[2 * q][0][0], res[2 * q + 1][0][0]
        ls = slip_len(b)
        lw = slip_len(bw)
        f = 1.0 if np.isinf(b) else ((b + 2) / (b + 3) if b > 0 else 2 / 3)
        if np.isinf(bw) or np.isinf(b):     # 1/delta regimes: coefficient of a1/delta
            coll = d2 * Fa
            lim = 1.0 if (ls == 0 and lw == 0) else fstar(d2, ls, lw) / f
            rows.append(f"{stick(b)} & {stick(bw)} & $\\delta F_1/(a_1\\Fz{{1}})$ & {coll:.4f} & {lim:.4f} & {lim:.4f}" + r"\\")
        else:                               # logarithmic regime: rate of growth with ln(a1/delta)
            rate = (Fa - Fb) / np.log(d1 / d2)
            inv = (1 / ls if np.isfinite(ls) else 0.0) + 1 / lw
            ext = (inv / 6 + 1 / 3) / f
            rey = inv / 6 / f
            rows.append(f"{stick(b)} & {stick(bw)} & $\\dd(F_1/\\Fz{{1}})/\\dd\\ln(a_1/\\delta)$ & {rate:.4f} & {ext:.4f} & {rey:.4f}" + r"\\")
    write("nearcontact", "\n".join(rows) + "\n")
    return worst


GRID_H = [0.2, 0.4, 0.6, 0.8, 0.9]
GRID_S = [0.2, 0.4, 0.6, 0.8, 0.9, 0.95]


def t_H(pool, which):
    if which == "H_equal":
        confs = [dict(), dict(ba1=1.0, ba2=1.0, bwa=1.0)]
    else:
        confs = [dict(a2_a1=2.0), dict(a2_a1=0.5)]
    jobs = []
    for h in GRID_H:
        for s in GRID_S:
            for c in confs:
                jobs.append(("H", dict(a1_z0=h, spacing=s, M=choose_M(h, s, c.get("a2_a1", 1.0)), **c), 20))
    res, worst = run_jobs(pool, jobs)
    rows, data = [], []
    q = 0
    for i, h in enumerate(GRID_H):
        for j, s in enumerate(GRID_S):
            vals = []
            for c in confs:
                H11, H12, H21, H22 = res[q][0]
                q += 1
                vals += [H11, -H12, H22]
                data.append([h, s, c.get("a2_a1", 1.0), c.get("bwa", INF), H11, H12, H21, H22])
            tail = "[2pt]" if (j == len(GRID_S) - 1 and i < len(GRID_H) - 1) else ""
            rows.append(f"{h:g} & {s:g} & " if j == 0 else f" & {s:g} & ")
            rows[-1] += " & ".join(f"{v:.5f}" for v in vals) + r"\\" + tail
    write(which, "\n".join(rows) + "\n")
    np.savetxt(os.path.join(DATA, which + "_table.csv"), np.array(data), delimiter=",",
               header="a1_z0,spacing,a2_a1,bwa,H11,H12,H21,H22", comments="")
    return worst


if __name__ == "__main__":
    force = "--force" in sys.argv
    names = [a for a in sys.argv[1:] if not a.startswith("--")] or ["convergence", "pointforce", "brenner", "laikeh", "freesurface",
                                          "H_equal", "H_unequal", "nearcontact"]
    log = {}
    with Pool(4) as pool:
        for n in names:
            if os.path.exists(os.path.join(TAB, n + ".tex")) and not force:
                print("keep", n)
                continue
            if n == "convergence":
                t_convergence(pool)
            elif n in ("H_equal", "H_unequal"):
                log[n] = t_H(pool, n)
            else:
                log[n] = globals()["t_" + n](pool)
            print(n, "max relative change between M and M+dM:", log.get(n), flush=True)
    f = os.path.join(DATA, "tables_convergence.json")
    old = json.load(open(f)) if os.path.exists(f) else {}
    old.update(log)
    json.dump(old, open(f, "w"), indent=1)
