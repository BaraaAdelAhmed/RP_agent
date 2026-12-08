"""Referee check: the plane response (poloidal 4x4 system and toroidal factor) stays bounded for sigma > -1/eta and
develops a pole below the bound (alpha = 3, eta = 1, tau on a fine grid)."""
import sys, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "code"))
import method1
t = np.linspace(1e-6, 5, 200001)
for s in (0.3, -0.5, -0.9, -0.99, -1.1):
    P = method1.Plane(3.0, 1.0, s); P._h = 1.1
    r = P.response(t)
    print(f"sigma={s:6}: max|poloidal r|={max(np.max(np.abs(x)) for x in r[:4]):.3g}  max|t_C|={np.max(np.abs(r[4])):.3g}")
