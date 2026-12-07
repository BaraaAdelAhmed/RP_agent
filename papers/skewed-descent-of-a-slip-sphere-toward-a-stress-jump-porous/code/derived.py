"""Derived quantities from the cached resistance coefficients (sweep.py): smooth interpolants, interpolation
error, trajectories, approach angles, contact times and drift. Writes data/derived.json.

Interpolation: cubic spline of ln f against ln(eps) through the computed gaps (geometric grid). Its accuracy is
measured by refitting on every other point and comparing at the omitted points (max relative error recorded)."""
import json, pathlib, sys
import numpy as np
from scipy.interpolate import CubicSpline

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sweep

EPS_C, EPS_0 = 0.03, 10.0
OUT = HERE.parent / "data" / "derived.json"


def finf(kappa, beta):
    if np.isinf(kappa):
        return 1.0 if np.isinf(beta) else (beta + 2) / (beta + 3)
    if np.isinf(beta):
        return (2 + 3 * kappa) / (3 + 3 * kappa)
    return (2 * beta + 3 * kappa * beta + 6 * kappa) / (3 * (beta + kappa * beta + 3 * kappa))


def table(name):
    p, n = sweep.parameter_sets()[name]
    R = sorted(sweep.load(p, n), key=lambda r: r['eps'])
    if len(R) < n:
        raise RuntimeError(f"set {name}: {len(R)} of {n} gaps computed; run sweep.py first")
    e = np.array([r['eps'] for r in R])
    return p, e, {k: np.array([r[k] for r in R]) for k in ('f_n', 'f_t', 'rolling')}


class Curves:
    """Interpolants of f_n, f_t (log-log spline) and rolling ratio (spline in ln eps) for one parameter set."""

    def __init__(self, name):
        self.name = name
        self.p, self.e, self.d = table(name)
        self.finf = finf(self.p['kappa'], self.p['beta'])
        le = np.log(self.e)
        self.sn = CubicSpline(le, np.log(self.d['f_n']))
        self.st = CubicSpline(le, np.log(self.d['f_t']))
        self.sr = CubicSpline(le, self.d['rolling'])

    def fn(self, e):
        return np.exp(self.sn(np.log(e)))

    def ft(self, e):
        return np.exp(self.st(np.log(e)))

    def chi(self, e):
        return self.sr(np.log(e))

    def holdout_error(self):
        le = np.log(self.e)
        err = 0.0
        for key in ('f_n', 'f_t'):
            s = CubicSpline(le[::2], np.log(self.d[key][::2]))
            err = max(err, np.max(np.abs(np.exp(s(le[1::2])) / self.d[key][1::2] - 1)))
        return err

    def grid(self, n=400):
        return np.geomspace(EPS_C, EPS_0, n)

    def contact_time(self, theta=0.0, eps_c=EPS_C):
        e = np.geomspace(eps_c, EPS_0, 4000)
        return np.trapezoid(self.fn(e), e) / (self.finf * np.cos(theta))

    def drift(self, theta, eps_c=EPS_C):
        e = np.geomspace(eps_c, EPS_0, 4000)
        return np.tan(theta) * np.trapezoid(self.fn(e) / self.ft(e), e)

    def path(self, theta, n=400):
        """lateral position x(eps) measured from the start at eps_0 (x grows as eps falls)"""
        e = np.geomspace(EPS_C, EPS_0, n)
        g = self.fn(e) / self.ft(e)
        cum = np.concatenate([[0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(e))])
        x = np.tan(theta) * (cum[-1] - cum)
        return e, x

    def approach_angle(self, theta, e):
        return np.arctan(self.fn(e) / self.ft(e) * np.tan(theta))


def main():
    S = sweep.parameter_sets()
    out = {"eps_c": EPS_C, "eps_0": EPS_0, "sets": {}}
    worst = (0.0, None)
    for name in S:
        try:
            c = Curves(name)
        except RuntimeError as err:
            print(err)
            continue
        h = c.holdout_error()
        worst = max(worst, (h, name))
        out["sets"][name] = dict(params={k: (None if np.isinf(v) else v) for k, v in c.p.items()},
                                 finf=c.finf, holdout=h, Tc=c.contact_time(),
                                 fn_c=float(c.fn(EPS_C)), ft_c=float(c.ft(EPS_C)), chi_c=float(c.chi(EPS_C)))
    out["holdout_max"] = worst
    OUT.write_text(json.dumps(out, indent=1))
    print("interpolation hold-out error (every other point): max %.2e in %s" % worst)


if __name__ == "__main__":
    main()
