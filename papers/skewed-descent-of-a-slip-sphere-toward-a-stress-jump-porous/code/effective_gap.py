"""Effective-gap reading of the near-contact resistance (creative angle 3).

For a permeable bed, the effective clearance eps_eff(eps) is the clearance at which the same particle near an
impermeable no-slip wall has the same coefficient: f^wall(eps_eff) = f^bed(eps). The shift
    c = alpha * (eps_eff - eps)
is the depth (in Brinkman screening lengths 1/alpha) of the equivalent impermeable wall below the bed surface.
It is compared with the slip length of a uniform shear flow over the bed, l_s = eta^2 / (alpha (1 + sigma eta))
(tangential velocity continuous, decay e^{alpha z} in the bed, stress jump sigma alpha/eta).
Writes data/effective_gap.json. Uses only the cached sweep (no new solves)."""
import json, pathlib, sys
import numpy as np
from scipy.optimize import brentq

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import derived

OUT = HERE.parent / "data" / "effective_gap.json"
NEAR = np.geomspace(derived.EPS_C, 0.3, 12)          # near-contact range used for the shift


def eps_eff(curve, wall, e, q):
    f = getattr(curve, q)(e)
    W = getattr(wall, q)
    lo, hi = derived.EPS_C * (1 + 1e-9), derived.EPS_0
    if (W(lo) - f) * (W(hi) - f) > 0:
        return np.nan
    return brentq(lambda x: W(x) - f, lo, hi)


def shift(name, wall_name, alpha):
    c, w = derived.Curves(name), derived.Curves(wall_name)
    out = {}
    for q in ("fn", "ft"):
        s = np.array([alpha * (eps_eff(c, w, e, q) - e) for e in NEAR])
        out[q] = dict(mean=float(np.nanmean(s)), min=float(np.nanmin(s)), max=float(np.nanmax(s)))
    return out


def slip_length_alpha(sigma, eta):
    return eta ** 2 / (1 + sigma * eta)


def main():
    res = {"near": [float(NEAR[0]), float(NEAR[-1])], "alpha": {}, "sigma": {}, "eta": {}}
    for pre, wall, lab in (("alpha=", "alpha=inf", "drop"), ("solid,alpha=", "solid,alpha=inf", "solid")):
        for a in (1.0, 3.0, 10.0, 30.0):
            res["alpha"][f"{lab},{a:g}"] = dict(alpha=a, ls_alpha=slip_length_alpha(0.3, 1.0),
                                                **shift(f"{pre}{a}", wall, a))
    for s in (-0.9, -0.5, 0.0, 0.5, 0.9):
        res["sigma"][f"{s:g}"] = dict(sigma=s, ls_alpha=slip_length_alpha(s, 1.0),
                                      **shift(f"alpha=3,sigma={s}", "alpha=inf", 3.0))
    for et in (0.25, 0.5, 1.0, 2.0, 4.0):
        name = "alpha=10.0" if et == 1.0 else f"eta={et}"
        res["eta"][f"{et:g}"] = dict(eta=et, ls_alpha=slip_length_alpha(0.3, et), **shift(name, "alpha=inf", 10.0))
    # one constant for the normal coefficient at eta = 1, sigma = 0.3: median over alpha and particle type
    cn = float(np.median([v["fn"]["mean"] for v in res["alpha"].values()]))
    res["c_n"] = cn
    # collapse error of f_n with that single constant, eps in [eps_c, 1]
    E = np.geomspace(derived.EPS_C, 1.0, 200)
    worst = 0.0
    for pre, wall in (("alpha=", "alpha=inf"), ("solid,alpha=", "solid,alpha=inf")):
        w = derived.Curves(wall)
        for a in (1.0, 3.0, 10.0, 30.0):
            c = derived.Curves(f"{pre}{a}")
            worst = max(worst, float(np.max(np.abs(c.fn(E) / w.fn(E + cn / a) - 1))))
    res["collapse_err"] = worst
    OUT.write_text(json.dumps(res, indent=1))
    print(json.dumps({k: res[k] for k in ("c_n", "collapse_err")}))


if __name__ == "__main__":
    main()
