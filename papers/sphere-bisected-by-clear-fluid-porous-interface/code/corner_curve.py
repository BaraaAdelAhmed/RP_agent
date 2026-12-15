"""Leading corner exponent nu(lambda) at the contact circle for a no-slip sphere, over 1e-3 <= lambda <= 1e3, from
the determinant of code/corner.py. Near lambda = 1 the leading root approaches the double root nu = 1, closer than a
uniform grid can resolve, so the smallest root below one is bracketed on a grid that clusters geometrically at nu = 1.
Writes results/corner_curve.npz."""
import pathlib, sys
import numpy as np
from scipy.optimize import brentq

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from corner import det, leading
from rp_agent.numbers import record


def smallest_below_one(lam):
    """Smallest root of det M(p) in (0, 1), or 1.0 if there is none (lambda = 1: regular flow)."""
    ps = np.unique(np.concatenate([np.linspace(1e-3, 0.99, 3000), 1.0 - np.geomspace(1e-2, 1e-12, 3000)]))
    d = np.array([det(p, lam) for p in ps])
    for i in range(len(ps) - 1):
        if np.sign(d[i]) != np.sign(d[i + 1]) and d[i] != 0:
            return brentq(det, ps[i], ps[i + 1], args=(lam,), xtol=1e-15)
    return 1.0


def main():
    lams = np.geomspace(1e-3, 1e3, 241)
    nu = np.array([smallest_below_one(l) for l in lams])
    # consistency with the production root search of corner.py away from lambda = 1
    for l in (0.2, 2.0, 5.0, 20.0):
        a, b = smallest_below_one(l), leading(l)
        assert abs(a - b) < 1e-10, (l, a, b)
    nu_inf = smallest_below_one(1e-8)
    record("CornerNuInf", nu_inf, fmt="{:.3f}", desc="limit of the leading corner exponent as lambda -> 0 or infinity (lambda = 1e-8)")
    record("CornerStressInf", nu_inf - 1.0, fmt="{:.3f}", desc="stress exponent nu - 1 in that limit")
    np.savez(HERE.parent / "results" / "corner_curve.npz", lam=lams, nu=nu, nu_inf=nu_inf)
    print("nu_inf", nu_inf, "nu(0.99)", smallest_below_one(0.99), "nu(1.01)", smallest_below_one(1.01))


if __name__ == "__main__":
    main()
