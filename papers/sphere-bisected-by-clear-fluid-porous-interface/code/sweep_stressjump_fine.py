"""Diffusion anisotropy D_n/D_p against the stress-jump coefficient beta_s on a fine grid, -1 <= beta_s <= 1, for
alpha = 0.3, 1, 3, 10, lam = 1, no slip (the beta list of code/sweep.py costs one solve per job and is cached the same
way). D_n/D_p = M_n/M_p with M_n = 1/K_n^t and M_p = K_p^r/(K_p^t K_p^r - K_c^2), as in code/derived.py.
Writes results/sweep_stressjump_fine.npz."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import pathlib, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from sweep import run_jobs, BETAS, RES
from rp_agent.numbers import record

ALS = [0.3, 1.0, 3.0, 10.0]
BSS = np.round(np.linspace(-1.0, 1.0, 41), 10)


def main():
    jobs = [(al, 1.0, float(bs), BETAS, {}) for al in ALS for bs in BSS]
    outs = run_jobs(jobs)
    names = ('Knt', 'Kpt', 'Kpr', 'Kc')
    D = {n: np.array([o[n][0] for o in outs]).reshape(len(ALS), len(BSS)) for n in names}   # beta = inf (no slip)
    Mp = D['Kpr'] / (D['Kpt'] * D['Kpr'] - D['Kc'] ** 2)
    anis = (1.0 / D['Knt']) / Mp
    i0 = int(np.argmin(np.abs(BSS)))
    np.savez(RES / "sweep_stressjump_fine.npz", alpha=ALS, beta_s=BSS, anis=anis,
             Knt_rel=D['Knt'] / D['Knt'][:, [i0]], Kpt_rel=D['Kpt'] / D['Kpt'][:, [i0]], **D)
    for k, al in enumerate(ALS):
        sl = CubicSpline(BSS, anis[k]).derivative()(0.0) / anis[k, i0]
        print(f"alpha={al}: D_n/D_p from {anis[k, 0]:.4f} (bs=-1) to {anis[k, -1]:.4f} (bs=1); "
              f"dlog/dbs at 0 = {sl:.4f}; K_n^t change {D['Knt'][k, -1] / D['Knt'][k, 0] - 1:+.4f}, "
              f"K_p^t change {D['Kpt'][k, -1] / D['Kpt'][k, 0] - 1:+.4f}")
        name = {0.3: 'PointThree', 1.0: 'One', 3.0: 'Three', 10.0: 'Ten'}[al]
        record(f"BsSens{name}", sl, fmt="{:.2f}", desc=f"d ln(D_n/D_p)/d beta_s at beta_s=0, alpha={al:g}, lam=1, no slip")
        s = CubicSpline(BSS, anis[k] - 1.0)
        r = [x for x in s.roots(extrapolate=False) if -1 <= x <= 1]
        if r:
            record(f"BsIso{name}", r[0], fmt="{:.2f}", desc=f"beta_s at which D_n/D_p = 1, alpha={al:g}, lam=1, no slip")
            print("   isotropic at beta_s =", r)


if __name__ == "__main__":
    main()
