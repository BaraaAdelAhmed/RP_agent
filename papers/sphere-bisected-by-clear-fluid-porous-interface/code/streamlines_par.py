"""Velocity field of the translation parallel to the interface (along x) in the symmetry plane y = 0, where u_y = 0 so
the in-plane streamlines are true streamlines, for four permeabilities (lam = 1, beta = 10,
beta_s = 0), in the frame of the liquid at rest far away. Writes results/streamlines_par.npz.
For the m = 1 problem the amplitudes multiply cos(phi): at phi = 0 (x > 0) u_x = Ur, u_z = Uz; at phi = pi (x < 0)
u_x = Ur and u_z = -Uz."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import pathlib, sys
import numpy as np
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mfs import Bisected
from sweep import prod_kw
from fields import chunked_field

ALPHAS = [0.1, 1.0, 3.0, 10.0]
X = np.linspace(-2.5, 2.5, 101)
Z = np.linspace(-2.5, 2.5, 101)


def job(al):
    kw = prod_kw(al)
    pb = Bisected(beta=10.0, lamP=1.0, alphaP=al, beta_s=0.0, **kw)
    c, _ = pb.solve('as', 't')
    XX, ZZ = np.meshgrid(X, Z, indexing='xy')
    out = np.isfinite(XX) & (XX ** 2 + ZZ ** 2 > 1.0)
    ux = np.full(XX.shape, np.nan)
    uz = np.full(XX.shape, np.nan)
    rho = np.abs(XX[out])
    rho = np.maximum(rho, 1e-6)
    f = chunked_field(pb, 'as', c, rho, ZZ[out])
    ux[out] = f['Ur']
    uz[out] = np.sign(XX[out]) * f['Uz']
    return ux, uz


def main():
    with Pool(min(4, os.cpu_count())) as P:
        res = P.map(job, ALPHAS, chunksize=1)
    np.savez(HERE.parent / "results" / "streamlines_par.npz", alpha=ALPHAS, x=X, z=Z,
             ux=np.array([r[0] for r in res]), uz=np.array([r[1] for r in res]))


if __name__ == "__main__":
    main()
