"""Pipeline step 1: solve and cache the auxiliary resistance problems on the height and Knudsen-number grids."""
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    __import__("os").environ.setdefault(_v, "1")
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import numpy as np
import solver
from params import H_GRID, KN_SET, H_KNSWEEP, KN_SWEEP

def job(args):
    H, Kn = args
    t = time.time()
    a = solver.auxiliary(float(H), float(solver.COEF["Cm"] * Kn))
    return H, Kn, time.time() - t, a["z"]["residual"]

if __name__ == "__main__":
    jobs = [(H, Kn) for Kn in KN_SET for H in H_GRID] + [(H, Kn) for H in H_KNSWEEP for Kn in KN_SWEEP]
    jobs.sort(key=lambda j: j[0])          # slow (small-gap) problems first, for load balance
    with Pool(int(os.environ.get("NPROC", "4"))) as p:
        for i, (H, Kn, dt, res) in enumerate(p.imap_unordered(job, jobs)):
            if dt > 1.0 or i % 50 == 0:
                print(f"[{i+1}/{len(jobs)}] H={H:.4f} Kn={Kn:.4f} {dt:.0f}s res={res:.1e}", flush=True)
    print("done")
