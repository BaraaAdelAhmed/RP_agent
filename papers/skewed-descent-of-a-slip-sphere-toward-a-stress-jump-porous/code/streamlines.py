"""Velocity fields in the plane y = 0 (lab frame, liquid at rest far away) from the second solution, for the
streamline figure. Cases: normal approach (m = 0, U_z = -1) and tangential motion (m = 1, U_x = 1) of the reference
drop (kappa = 1, beta* = 10) at clearance eps = 0.1, over an impermeable wall and over a permeable bed.
Output: data/streamlines/<case>.npz with x, z grids (absolute coordinates), u_x, u_z (NaN in the bed) and the drop
rotation. Usage: python3 streamlines.py [case ...]"""
import sys, pathlib, time
import numpy as np
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import method1, method2

OUT = HERE.parent / "data" / "streamlines"
EPS, N = 0.1, 32
CASES = {
    "normal_wall": dict(m=0, wall="noslip", alpha=10.0),
    "normal_bed": dict(m=0, wall=None, alpha=1.0),
    "tangential_wall": dict(m=1, wall="noslip", alpha=10.0),
    "tangential_bed": dict(m=1, wall=None, alpha=3.0),
}
NX, NZ = 120, 80  # even NX keeps x = 0 (the axis, singular for m = 1) off the grid
XL, ZL = 2.6, 3.2


def field(case):
    f = OUT / f"{case}.npz"
    if f.exists():
        return case
    c = CASES[case]
    h = 1 + EPS
    t0 = time.time()
    d = method1.Drop(h, 1.0, 10.0, alpha=c["alpha"], eta_t=1.0, sigma=0.3, wall=c["wall"], N=N,
                     zs=method2.focus(h), pts="mixed", M=2 * N)
    U = (0, 0, -1) if c["m"] == 0 else (1, 0, 0)
    co = d.solve(c["m"], U=U)
    ne = d._last["ne"]
    x = np.linspace(-XL, XL, NX)
    z = np.linspace(0.0, ZL, NZ)
    X, Z = np.meshgrid(x, z)
    r = np.hypot(X, Z - h)
    ux = np.full(X.shape, np.nan); uz = np.full(X.shape, np.nan)
    for which, mask in (("ext", (r > 1.0) & (Z >= 0)), ("int", r < 1.0)):
        P = np.stack([X[mask], 0 * X[mask], Z[mask] - h])
        Uf, _, _ = d._fields(P, c["m"], which, chunk=64)
        cc = co[:ne] if which == "ext" else co[ne:]
        u = np.einsum("pib,b->pi", Uf, cc)
        ux[mask], uz[mask] = u[:, 0], u[:, 2]
    rot = co[ne + 2] if c["m"] == 1 else 0.0
    np.savez(f, x=x, z=z, ux=ux, uz=uz, h=h, rot=rot, alpha=c["alpha"], wall=str(c["wall"]), m=c["m"])
    print(case, f"{time.time() - t0:.0f}s", flush=True)
    return case


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    todo = sys.argv[1:] or list(CASES)
    with Pool(min(4, len(todo))) as p:
        list(p.imap_unordered(field, todo))
