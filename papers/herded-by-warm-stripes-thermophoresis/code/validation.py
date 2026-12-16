"""Pipeline step 3: validation data (Fig. V1) written to results/validation.npz.

(a) ka -> 0 (ka = 1e-6), no wall creep, C_h = 0: wall-correction factors of normal and parallel thermophoresis
    in a uniform gradient. Normal: against the independent Hankel-transform solver (hankel_reference.py, the
    Keh-Chang configuration). Parallel: against the direct least-squares collocation (direct.py).
(b) Far from the wall, thermal part only (beta = 0, C_h = 3): f_x / (-F e^{-kh}) and f_z / (F e^{-kh}) -> 1.
"""
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    __import__("os").environ.setdefault(_v, "1")
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
import numpy as np
import solver, direct, hankel_reference
from params import H_GRID, KA_SET
from rp_agent.numbers import record

KAPPA, KN = 5.7, 0.03
C = solver.COEF
KA0 = 1e-6


def ours(args):
    ka, H, Ch = args
    r = solver.mobility(ka, H, KAPPA, KN, beta=0.0, coef=dict(Ch=Ch))
    F = solver.brock_factor(KAPPA, KN, Ch=Ch)
    e = np.exp(-ka * H)
    return -r["fx"] / (F * e), r["fz"] / (F * e)


def hankel(H):
    return hankel_reference.velocity(1.0 / H, ks=KAPPA, Ct=C["Ct"] * KN, Cm=C["Cm"] * KN, d=0.0, Ctw=0.0, Cmw=0.0,
                                     sigma=0.0)


def dir_par(H):
    r = direct.mobility(KA0, H, KAPPA, KN, beta=0.0, coef=dict(Ch=0.0))
    F = solver.brock_factor(KAPPA, KN, Ch=0.0)
    return -r["fx"] / (F * np.exp(-KA0 * H)), r["fz"] / (F * np.exp(-KA0 * H))


if __name__ == "__main__":
    H_HANKEL = H_GRID[(H_GRID >= 1.04) & (H_GRID <= 12)][::6]
    H_DIRECT = np.array([1.25, 1.5, 2.0, 3.0])
    with Pool(4) as p:
        a = np.array(p.map(ours, [(KA0, H, 0.0) for H in H_GRID]))
        b = np.array(p.map(ours, [(ka, H, 3.0) for ka in KA_SET for H in H_GRID])).reshape(len(KA_SET), len(H_GRID), 2)
        hk = np.array(p.map(hankel, H_HANKEL))
        dr = np.array(p.map(dir_par, H_DIRECT))
    ia = [int(np.argmin(abs(H_GRID - H))) for H in H_HANKEL]
    errn = np.max(abs(a[ia, 1] - hk))
    idr = [int(np.argmin(abs(H_GRID - H))) for H in H_DIRECT]
    errp = np.max(abs(a[idr, 0] - dr[:, 0]))
    errpn = np.max(abs(a[idr, 1] - dr[:, 1]))
    record("ValNormalErr", errn, fmt="{:.0e}", desc="max |ours - Hankel solver|, normal wall correction, ka -> 0")
    record("ValParallelErr", max(errp, errpn), fmt="{:.0e}", desc="max |reciprocal - direct| wall corrections")
    record("ValHankelHmin", H_HANKEL.min(), fmt="{:.2f}", desc="smallest H compared with the Hankel solver")
    i3 = int(np.argmin(abs(H_GRID - 3.0)))
    for ka, nm in [(0.05, "Small"), (1.0, "One")]:
        k = list(KA_SET).index(ka)
        record(f"FarDevX{nm}", 100 * (b[k, i3, 0] - 1), fmt="{:.1f}", desc=f"% departure of f_x from -F e^-Z at H=3, ka={ka}")
        record(f"FarDevZ{nm}", 100 * (b[k, i3, 1] - 1), fmt="{:.1f}", desc=f"% departure of f_z from F e^-Z at H=3, ka={ka}")
    k1 = list(KA_SET).index(1.0)
    record("LatEnhanceOne", 100 * (b[k1, :, 0].max() - 1), fmt="{:.0f}",
           desc="largest % excess of the thermal lateral motion over -F e^-Z, ka = 1")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "validation.npz")
    np.savez(out, H=H_GRID, a=a, b=b, H_HANKEL=H_HANKEL, hk=hk, H_DIRECT=H_DIRECT, dr=dr, KA_SET=np.array(KA_SET))
    print("normal error", errn, "parallel error", errp, errpn)
