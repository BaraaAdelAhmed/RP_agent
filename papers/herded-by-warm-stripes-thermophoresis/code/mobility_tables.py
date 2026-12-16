"""Pipeline step 2: exact mobility functions on the parameter grids, written to results/mobility.npz.

Tables (all with beta = 1 and the slip coefficients of solver.COEF unless stated):
  A  f_x, f_z, f_O against H for ka in KA_SET; PSL (kappa = 5.7), Kn = 0.03               (Figs. P1, P2)
  B  the same for kappa in KAPPA_SET at ka = 0.3                                           (Fig. P3)
  C  H = 3, ka = 0.2: against kappa (0.1 to 1e4) for Kn in KN_SET; C0 the same with beta = 0  (Fig. P4)
  D  ka = 0.2, H in H_KNSWEEP: against Kn for kappa = 5.7, 53 and C_h = 0, 3                (Fig. P8)
  T  trap tables: for ka on KA_TRAP and (kappa, Kn) in TRAP_CASES, all heights with ka H <= 2.6                 (Figs. P5-P7, T1, D1, S1)
  M  settling mobility m(H) for Kn in KN_SET                                               (all trap figures)
"""
import os, sys, time
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):  # one thread per solve; parallelism is across solves
    os.environ.setdefault(_v, "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import numpy as np
import solver
from params import H_GRID, KN_SET, KAPPA_SET, KA_SET, H_KNSWEEP, KN_SWEEP, KA_TRAP, KA_DESIGN, TRAP_CASES

KAPPA_SWEEP = np.round(np.logspace(-1, 4, 41), 10)


def job(t):
    tag, ka, H, kappa, Kn, Ch = t
    beta = 0.0 if tag == "C0" else 1.0                           # C0: thermal part alone (no wall creep)
    r = solver.mobility(ka, H, kappa, Kn, beta=beta, coef=dict(Ch=Ch))
    return t, (r["fx"], r["fz"], r["fO"], r["sym"])


def trap_heights(ka):
    """All tabulated heights up to Z = ka H = 2.6, down to contact: the trap, the hot-line equilibria and the
    landing all need the mobility functions from the wall to above the trap."""
    return H_GRID[ka * H_GRID <= 2.6]


if __name__ == "__main__":
    tasks = []
    tasks += [("A", ka, H, 5.7, 0.03, 3.0) for ka in KA_SET for H in H_GRID]
    tasks += [("B", 0.3, H, kap, 0.03, 3.0) for kap in KAPPA_SET for H in H_GRID]
    tasks += [("C", 0.2, 3.0, kap, Kn, 3.0) for Kn in KN_SET for kap in KAPPA_SWEEP]
    tasks += [("C0", 0.2, 3.0, kap, 0.03, 3.0) for kap in KAPPA_SWEEP]
    tasks += [("D", 0.2, H, kap, Kn, Ch) for H in H_KNSWEEP for kap in (5.7, 53.0) for Ch in (0.0, 3.0)
              for Kn in KN_SWEEP]
    for kap, Kn in TRAP_CASES:
        for ka in KA_TRAP:
            tasks += [("T", ka, H, kap, Kn, 3.0) for H in trap_heights(ka)]
    tasks = list(dict.fromkeys(tasks))
    tasks.sort(key=lambda t: t[2])
    t0 = time.time()
    # checkpoint: results survive an interrupted run and are reused (keyed by the task tuple)
    import pickle
    ckpt = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "mobility_checkpoint.pkl")
    res = pickle.load(open(ckpt, "rb")) if os.path.exists(ckpt) else {}
    todo = [t for t in tasks if t not in res]
    print(f"{len(tasks) - len(todo)} from checkpoint, {len(todo)} to compute", flush=True)
    with Pool(int(os.environ.get("NPROC", "4"))) as p:
        for i, (t, r) in enumerate(p.imap_unordered(job, todo, chunksize=4)):
            res[t] = r
            if i % 500 == 499:
                pickle.dump(res, open(ckpt + ".tmp", "wb")); os.replace(ckpt + ".tmp", ckpt)
                print(f"[{i + 1}/{len(todo)}] {time.time() - t0:.0f}s", flush=True)
    pickle.dump(res, open(ckpt + ".tmp", "wb")); os.replace(ckpt + ".tmp", ckpt)
    keys = np.array([t[0] for t in tasks])
    num = np.array([t[1:] for t in tasks], dtype=float)          # ka, H, kappa, Kn, Ch
    val = np.array([res[t] for t in tasks], dtype=float)         # fx, fz, fO, sym
    m = {f"m_{Kn}": np.array([solver.settling_mobility(H, Kn) for H in H_GRID]) for Kn in KN_SET}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "mobility.npz")
    np.savez(out, tag=keys, par=num, val=val, H_GRID=H_GRID, KN_SET=np.array(KN_SET), **m)
    resmax = max(max(solver.auxiliary(float(H), float(solver.COEF["Cm"] * Kn))[q]["residual"] for q in "zxo")
                 for H in H_GRID for Kn in KN_SET)
    from rp_agent.numbers import record
    record("AuxResMax", resmax, fmt="{:.0e}", desc="largest collocation residual of the auxiliary problems on H_GRID")
    record("NMob", len(tasks), fmt="{:.0f}", desc="number of mobility sets computed")
    record("SymMax", val[:, 3].max(), fmt="{:.0e}", desc="largest symmetry defect (parts that must vanish) in all tables")
    print(f"{len(tasks)} mobilities in {time.time() - t0:.0f}s; largest symmetry defect {val[:, 3].max():.1e}")
