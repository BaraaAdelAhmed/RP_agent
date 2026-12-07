"""Streamline data for Fig. 3: lab-frame stream function around prolate and oblate spheroids, alpha = 0 and 5."""
import os; [os.environ.setdefault(v, "1") for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]  # noqa: E702
import numpy as np

from common import HOOK, N_WORK, RESULTS
from solver import solve, stream_function, surface


def field(chi, alpha):
    d = solve(chi, alpha, HOOK["k"], HOOK["Ct"], HOOK["Cm"], HOOK["Ch"], N=N_WORK, full=True)
    x = np.linspace(0.0, 3.0, 241); zz = np.linspace(-3.0, 3.0, 481)
    X, Z = np.meshgrid(x, zz)
    R = np.hypot(X, Z); TH = np.arctan2(X, Z)
    Rs = surface(TH, chi)[0]
    inside = R < Rs * 1.0001
    Rsafe = np.where(inside, 1.5 * Rs, R)
    psi = stream_function(Rsafe, TH, chi, alpha, d["coef"], N_WORK)
    psi[inside] = np.nan
    return dict(x=x, z=zz, psi=psi, U=d["U"])


if __name__ == "__main__":
    out = {}
    for chi in (0.6, 1.6):
        for alpha in (0.0, 5.0):
            f = field(chi, alpha)
            key = f"chi{chi:g}_a{alpha:g}"
            out.update({f"{key}_{k}": v for k, v in f.items()})
            print(key, "U* =", f["U"])
    np.savez(RESULTS / "fields.npz", **out)
