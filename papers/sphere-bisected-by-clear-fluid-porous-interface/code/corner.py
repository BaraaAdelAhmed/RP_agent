"""Local flow at the contact circle: the two-fluid Stokes corner formed by the sphere surface and the interface.

In the meridian plane, close to the contact circle, the sphere is the straight wall omega = +-pi/2 and the interface the
ray omega = 0 (polar coordinates varrho, omega about the corner; clear fluid omega < 0 with viscosity 1, porous medium
omega > 0 with viscosity lam). The Darcy term (alpha^2 u) and the stress jump (Sj u) are one order of varrho smaller
than the viscous terms and drop out at leading order. Stream function psi = varrho^(p+1) f(omega) with
f = a cos((p+1) w) + b sin((p+1) w) + c cos((p-1) w) + d sin((p-1) w) in each medium; velocity ~ varrho^p and
stress ~ varrho^(p-1). Wall: no penetration f = 0 and either no slip f' = 0 (beta = inf) or, for finite beta, zero
shear stress (the slip term beta u ~ varrho^p is of lower order than the stress ~ varrho^(p-1)).
Interface: u_varrho, u_omega, shear and normal stress continuous. Nontrivial solutions <=> det M(p) = 0.
"""
import numpy as np
from scipy.optimize import brentq


def rows(p, mu, w):
    A, B = p + 1, p - 1
    f = np.array([np.cos(A * w), np.sin(A * w), np.cos(B * w), np.sin(B * w)])
    f1 = np.array([-A * np.sin(A * w), A * np.cos(A * w), -B * np.sin(B * w), B * np.cos(B * w)])
    f2 = np.array([-A * A * np.cos(A * w), -A * A * np.sin(A * w), -B * B * np.cos(B * w), -B * B * np.sin(B * w)])
    shear = mu * (f2 + (1 - p * p) * f)
    P = np.array([0.0, 0.0, 4 * p * mu * np.sin(B * w), -4 * p * mu * np.cos(B * w)])
    normal = -P - 2 * p * mu * f1
    return f, f1, shear, normal


def det(p, lam, wall='noslip'):
    M = np.zeros((8, 8))
    for blk, (mu, w) in enumerate(((1.0, -np.pi / 2), (lam, np.pi / 2))):
        f, f1, sh, _ = rows(p, mu, w)
        M[2 * blk, 4 * blk:4 * blk + 4] = f
        M[2 * blk + 1, 4 * blk:4 * blk + 4] = f1 if wall == 'noslip' else sh
    a, b = rows(p, 1.0, 0.0), rows(p, lam, 0.0)
    for r in range(4):
        M[4 + r, :4] = a[r]
        M[4 + r, 4:] = -b[r]
    return np.linalg.det(M)


def exponents(lam, wall='noslip', pmax=2.5, n=4000):
    """Real roots 0 < p < pmax of det M(p) (sign changes on a fine grid, refined by Brent's method)."""
    ps = np.linspace(1e-3, pmax, n)
    d = np.array([det(p, lam, wall) for p in ps])
    return [brentq(det, ps[i], ps[i + 1], args=(lam, wall), xtol=1e-14)
            for i in range(n - 1) if np.sign(d[i]) != np.sign(d[i + 1])]


def leading(lam, wall='noslip'):
    """Smallest exponent p of the corner flow (velocity ~ varrho^p); p = 1 means a regular (linear) flow."""
    r = exponents(lam, wall)
    return min(r) if r else np.nan


if __name__ == "__main__":
    import json, pathlib
    from rp_agent.numbers import record
    table = {}
    for wall in ('noslip', 'slip'):
        for lam in (0.2, 0.5, 1.0, 2.0, 5.0, 20.0):
            r = exponents(lam, wall)
            table[f"{wall} {lam}"] = r
            print(wall, lam, [round(x, 6) for x in r])
    for name, lam in (("CornerPtwo", 2.0), ("CornerPfive", 5.0), ("CornerPtwenty", 20.0)):
        record(name, leading(lam), fmt="{:.3f}", desc=f"leading corner exponent, no slip, lambda={lam}")
    out = pathlib.Path(__file__).resolve().parents[1] / "results"
    out.mkdir(exist_ok=True)
    (out / "corner.json").write_text(json.dumps(table, indent=1))
