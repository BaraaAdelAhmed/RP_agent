"""Darcy limit alpha -> infinity of the translation coefficients, and comparison with the computed sweep.

At leading order the porous medium is a Darcy medium, grad p = -lam alpha^2 u, the pressure is harmonic, and the
clear liquid holds p = 0 on the interface (its stresses are O(1), the porous pressure O(alpha^2)). An odd reflection
of p in z = 0 turns the porous hemisphere into a full sphere whose image half moves with the mirrored velocity:
  normal translation:   the mirror motion equals the motion itself, p is the dipole of a full sphere, and the
                        porous hemisphere carries half its Darcy pressure force: f_n -> lam alpha^2 / 18;
  parallel translation: the image half moves backwards, the Neumann data are sign(mu) sqrt(1 - mu^2) cos(phi),
                        and the force follows from a Legendre series (converging algebraically, Richardson
                        extrapolated in the truncation).
The half-sum estimate gives lam alpha^2/18 for both, so it is asymptotically exact for normal translation and
fails by a finite factor for parallel translation. The leading coefficient c0 of f_P/(lam alpha^2) for the porous
hemisphere is extrapolated from the computed sweep by a fit in powers of 1/alpha on alpha >= 3.
"""
import pathlib
import numpy as np
from math import lgamma
from scipy.special import lpmv
from rp_agent.numbers import record

ROOT = pathlib.Path(__file__).resolve().parents[1]
RES = ROOT / "results"


def darcy_parallel(L):
    """K_p/(lam alpha^2) of the porous hemisphere with the Legendre series truncated at order L (even l only)."""
    x, w = np.polynomial.legendre.leggauss(4000)
    mu, wt = 0.5 * (x + 1.0), 0.5 * w                      # nodes on (0, 1); the data are odd in mu
    g = np.sqrt(1.0 - mu * mu)
    total = np.zeros_like(mu)
    for l in range(2, L + 1, 2):
        P = lpmv(1, l, mu)                                   # Condon-Shortley phase cancels in g_l P_l
        norm = 2.0 / (2 * l + 1) * np.exp(lgamma(l + 2) - lgamma(l))
        gl = 2.0 * np.sum(wt * g * P) / norm                 # odd data: twice the integral over (0, 1)
        total += gl / (l + 1) * P
    return np.pi * np.sum(wt * total * g)


def richardson(f, Ls=(100, 200, 400)):
    a, b, c = (f(L) for L in Ls)
    p = np.log(abs((b - a) / (c - b))) / np.log(2.0)
    return c + (c - b) / (2.0 ** p - 1.0), p, (a, b, c)


def fit_c0(alpha, f, lam, amin=3.0, deg=3):
    m = alpha >= amin
    X = np.vstack([alpha[m] ** -k for k in range(deg + 1)]).T
    return np.linalg.lstsq(X, f[m] / (lam * alpha[m] ** 2), rcond=None)[0]


if __name__ == "__main__":
    Cn = 1.0 / 18.0                                          # f_n/(lam alpha^2) = (pi/3)/(6 pi)
    Kp, order, seq = richardson(darcy_parallel)
    Cp = Kp / (6.0 * np.pi)
    print(f"parallel Darcy coefficient: K/(lam a^2) = {Kp:.6f} (series {seq}, observed order {order:.2f}); "
          f"f_p/(lam alpha^2) -> {Cp:.5f};  normal -> {Cn:.5f}")
    d = np.load(RES / "sweep_alpha_lambda.npz")
    al, lams = d['alpha'], d['lam']
    out = dict(alpha=al, lam=lams, Cn=Cn, Cp=Cp)
    devn, devp = [], []
    for j, lam in enumerate(lams):
        for key, C, dev in (('Knt_P', Cn, devn), ('Kpt_P', Cp, devp)):
            f = d[key][j, :, 0] / (6.0 * np.pi)              # no slip
            c = fit_c0(al, f, lam)
            dev.append(abs(c[0] / C - 1.0))
            out[f"{key}_{j}"] = f / (lam * al ** 2)
            out[f"{key}_fit_{j}"] = c
            print(f"lam={lam}: {key} c0={c[0]:.5f} (Darcy {C:.5f}), c1={c[1]:.3f}")
        for key in ('Knt', 'Kpt'):
            out[f"{key}_{j}"] = d[key][j, :, 0] / (6.0 * np.pi) / (lam * al ** 2)
    np.savez(RES / "asymptotics.npz", **out)
    m3 = al >= 3.0
    spread = max(np.max(np.abs(out[f"{key}_{j}"][m3] / out[f"{key}_1"][m3] - 1.0))
                 for key in ('Knt_P', 'Kpt_P') for j in range(len(lams)))
    record("DarcyLamSpread", 100 * spread, fmt="{:.1f}",
           desc="max spread over lambda of the porous-hemisphere f/(lam alpha^2), alpha >= 3, relative to lambda = 1, %")
    record("DarcyFn", Cn, fmt="{:.4f}", desc="Darcy limit of f_n/(lam alpha^2), porous hemisphere (=1/18)")
    record("DarcyFp", Cp, fmt="{:.4f}", desc="Darcy limit of f_p/(lam alpha^2), porous hemisphere")
    record("DarcyRatio", Cp / Cn, fmt="{:.3f}", desc="limit of f_p/f_n and of f_p/half-sum as alpha -> inf")
    record("DarcyDeficit", 100 * (1 - Cp / Cn), fmt="{:.0f}", desc="asymptotic deficit of f_p below half-sum, %")
    record("DarcyExtrapDev", 100 * max(devn + devp), fmt="{:.1f}",
           desc="max deviation of extrapolated c0 from the Darcy limit over lam, both directions, %")
