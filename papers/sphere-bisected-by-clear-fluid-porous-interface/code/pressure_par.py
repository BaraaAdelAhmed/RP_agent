"""Pressure field of the translation parallel to the interface (along x) in the plane y = 0, same parameters as
code/streamlines_par.py (lam = 1, beta = 10, beta_s = 0, alpha = 0.1, 1, 3, 10). For the m = 1 problem the pressure
amplitude multiplies cos(phi): p(x, z) = P(|x|, z) sign(x). Also the pressure on the sphere surface and on the
interface, to measure how far the clear liquid holds the interface pressure down. Writes results/pressure_par.npz."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import pathlib, sys
import numpy as np
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mfs import Bisected
from sweep import prod_kw
from fields import chunked_field
from rp_agent.numbers import record

ALPHAS = [0.1, 1.0, 3.0, 10.0]
X = np.linspace(-2.5, 2.5, 161)
Z = np.linspace(-2.5, 2.5, 161)
TH = np.linspace(0.02, np.pi - 0.02, 200)          # polar angle on the sphere, theta < pi/2 in the porous medium
RHO_I = np.linspace(1.02, 4.0, 150)                # interface z = 0 outside the sphere


def job(al):
    pb = Bisected(beta=10.0, lamP=1.0, alphaP=al, beta_s=0.0, **prod_kw(al))
    c, _ = pb.solve('as', 't')
    XX, ZZ = np.meshgrid(X, Z, indexing='xy')
    out = XX ** 2 + ZZ ** 2 > 1.0
    p = np.full(XX.shape, np.nan)
    f = chunked_field(pb, 'as', c, np.maximum(np.abs(XX[out]), 1e-6), ZZ[out])
    p[out] = np.sign(XX[out]) * f['P']
    # sphere surface in the plane phi = 0 (x > 0), slightly outside to stay off the collocation points
    r = 1.0 + 1e-3
    fs = chunked_field(pb, 'as', c, r * np.sin(TH), r * np.cos(TH))
    # interface, approached from each side
    fc = chunked_field(pb, 'as', c, RHO_I, np.full_like(RHO_I, -1e-6))
    fp = chunked_field(pb, 'as', c, RHO_I, np.full_like(RHO_I, 1e-6))
    return p, fs['P'], fc['P'], fp['P']


def main():
    with Pool(min(4, os.cpu_count())) as P:
        res = P.map(job, ALPHAS, chunksize=1)
    p = np.array([r[0] for r in res]); ps = np.array([r[1] for r in res])
    pic = np.array([r[2] for r in res]); pip = np.array([r[3] for r in res])
    np.savez(HERE.parent / "results" / "pressure_par.npz", alpha=ALPHAS, x=X, z=Z, p=p, theta=TH, p_sphere=ps,
             rho_i=RHO_I, p_int_clear=pic, p_int_porous=pip)
    for i, al in enumerate(ALPHAS):
        ratio = np.max(np.abs(pip[i])) / np.max(np.abs(ps[i]))
        print(f"alpha={al}: max|p| sphere {np.max(np.abs(ps[i])):.4g}, interface (porous side) {np.max(np.abs(pip[i])):.4g},"
              f" (clear side) {np.max(np.abs(pic[i])):.4g}, ratio {ratio:.4f}")
        if al in (1.0, 10.0):
            record(f"PressRelief{'One' if al == 1.0 else 'Ten'}", ratio, fmt="{:.2f}",
                   desc=f"max |p| on the interface (|x| > 1.02) / max |p| on the sphere, parallel translation, alpha={al:g}, lam=1, beta=10")


if __name__ == "__main__":
    main()
