"""Temperature and stream-function fields (Figs. 18-20) and the wall temperatures and axial stagnation points quoted
in Sec. 5.1. Fields in the laboratory frame; origin at the particle centre, z toward the gas, wall at z = -b*."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):  # before numpy: one BLAS thread per process
    os.environ.setdefault(_v, "1")

import os
import numpy as np
from scipy import special
from scipy.optimize import brentq
from solver import solve, legendre, gegenbauer, _pow_coef
from common import COATED, UNCOATED, DATA
from rp_agent.numbers import record

AB = 0.7


class Field:
    def __init__(self, ab, p):
        self.s = solve(ab, full=True, **p)
        self.p = p
        s = self.s
        self.b = s["bs"]
        n = np.arange(s["N"])
        self.Wk = s["R"] @ _pow_coef(n, s["t"], 0.0, 0) * s["Phi"] * s["w"]          # sum_n R_n X_n tau, no exponential
        self.Ak = s["R"] @ _pow_coef(n, s["t"], self.b, 0) * s["w"]                   # A(tau) of Eq. (Tc), times weight

    # ---- temperature (T - T0)/(E a) ----
    def T(self, rho, z):
        rho, z = np.broadcast_arrays(np.asarray(rho, float), np.asarray(z, float))
        out = np.full(rho.shape, np.nan)
        s, b, p = self.s, self.b, self.p
        r = np.hypot(rho, z); mu = np.where(r > 0, z / np.where(r > 0, r, 1), 1.0)
        t = s["t"]; N = s["N"]
        gas = (z >= -b) & (r >= 1)
        if gas.any():
            P = legendre(N - 1, mu[gas])
            multi = (s["R"][:, None] * P * r[gas][None, :] ** (-np.arange(N)[:, None] - 1.0)).sum(0)
            E = np.exp(-np.outer(z[gas] + 2 * b, t)) * special.j0(np.outer(rho[gas], t))
            out[gas] = z[gas] + multi + E @ self.Wk
        inside = r < 1
        if inside.any():
            P = legendre(N - 1, mu[inside])
            out[inside] = (s["Rb"][:, None] * P * r[inside][None, :] ** np.arange(N)[:, None]).sum(0)
        coat = (z < -b) & (z >= -b - p["d"])
        if coat.any() and p["d"] > 0:
            kc, d = p["kc"], p["d"]
            T0 = -(b + p["Ctw"]) + (z[coat] + b) / kc
            fac = (1 - s["Phi"]) / (kc * np.cosh(t * d))
            sh = np.sinh(np.outer(z[coat] + b + d, t))
            out[coat] = T0 + (sh * special.j0(np.outer(rho[coat], t))) @ (self.Ak * fac)
        return out

    # ---- stream function (units U_s a^2), laboratory frame ----
    def psi(self, rho, z):
        rho, z = np.broadcast_arrays(np.asarray(rho, float), np.asarray(z, float))
        s, b = self.s, self.b
        N = s["N"]; nn = np.arange(2, N + 2)
        r = np.hypot(rho, z); mu = z / np.where(r > 0, r, 1)
        out = np.full(rho.shape, np.nan)
        ok = (r >= 1) & (z >= -b)
        G = gegenbauer(N + 1, mu[ok])[nn]
        part = ((s["B"][:, None] * r[ok] ** (1.0 - nn[:, None]) + s["D"][:, None] * r[ok] ** (3.0 - nn[:, None])) * G).sum(0)
        t, w = s["t"], s["w"]
        kern = (np.exp(-np.outer(z[ok], t)) * special.j1(np.outer(rho[ok], t)))
        wall = rho[ok] * ((kern * (s["F"] + t * z[ok][:, None] * s["H"])) @ w)
        out[ok] = part + wall
        return out

    def vz_axis(self, z):
        """v_z on the axis below (z < -1) or above (z > 1) the particle."""
        s = self.s; N = s["N"]; nn = np.arange(2, N + 2)
        mu = np.sign(z); r = abs(z)
        P = legendre(N + 1, np.array([mu]))[nn - 1, 0]
        vr = -np.sum((s["B"] * r ** (-nn - 1.0) + s["D"] * r ** (1.0 - nn)) * P)
        t, w = s["t"], s["w"]
        M = -np.exp(-t * z) * (s["F"] + t * z * s["H"])
        return vr * mu + np.sum(w * t * M)


def check(f):
    """Particle surface is a streamline of the translating sphere, the wall is Psi = 0, and v_z(axis) -> U."""
    th = np.linspace(0.3, np.pi - 0.3, 7)
    ps = f.psi(1.0000001 * np.sin(th), 1.0000001 * np.cos(th))
    ratio = ps / np.sin(th) ** 2
    assert np.ptp(ratio) < 1e-5 * max(1, abs(ratio).max()), ratio
    wall = f.psi(np.linspace(0.2, 3, 6), -f.b + 1e-9)
    assert np.abs(wall).max() < 1e-6, wall
    assert abs(f.vz_axis(-1.0000001) - f.s["U"]) < 1e-5 * max(1, abs(f.s["U"])), (f.vz_axis(-1.0000001), f.s["U"])
    return -np.sign(ratio[0] / f.s["U"])  # orientation: Psi = -sign * U rho^2/2 on the sphere


def axis_roots(f, lo, hi, n=400):
    zz = np.linspace(lo, hi, n); v = np.array([f.vz_axis(z) for z in zz])
    return [brentq(f.vz_axis, zz[i], zz[i + 1]) for i in range(n - 1) if v[i] * v[i + 1] < 0]


cases = {"uncoated_ks10": dict(UNCOATED, ks=10.0), "coated_ks10": dict(COATED, ks=10.0),
         "coated_ks0.1": dict(COATED, ks=0.1), "coated_ks100": dict(COATED, ks=100.0)}
os.makedirs(DATA, exist_ok=True)
rr = np.linspace(0, 3, 151)
summary = {}
for key, p in cases.items():
    f = Field(AB, p)
    check(f)
    b = f.b; d = p["d"]
    zz = np.linspace(-b - d, 3.0, int(round((3 + b + d) * 50)) + 1)
    R2, Z2 = np.meshgrid(rr, zz)
    T = f.T(R2, Z2); P = f.psi(R2, Z2)
    np.savez(os.path.join(DATA, f"field_{key}.npz"), rho=rr, z=zz, T=T, psi=P, b=b, d=d, U=f.s["U"], U0=f.s["U0"])
    Tw = lambda rho: float(f.T(np.array([rho]), np.array([-b]))[0])
    below = axis_roots(f, -b + 1e-4, -1 - 1e-4)
    above = axis_roots(f, 1 + 1e-4, 6.0)
    summary[key] = dict(T0=Tw(0), T24=Tw(2.4), T25=Tw(2.5), stag=[z + b for z in below], above=above, UU0=f.s["UU0"])
    print(key, summary[key])

S = summary
record("TwCoatAxis", S["coated_ks10"]["T0"], "{:.3f}", "gas T on coating surface, axis, ks=10, a/b=0.7")
record("TwCoatFar", S["coated_ks10"]["T25"], "{:.3f}", "gas T on coating surface, rho=2.5a, ks=10")
record("TwCoatVar", S["coated_ks10"]["T0"] - S["coated_ks10"]["T25"], "{:.2f}", "variation 0 -> 2.5a, coated ks=10")
record("TwUncVar", S["uncoated_ks10"]["T0"] - S["uncoated_ks10"]["T25"], "{:.2f}", "variation 0 -> 2.5a, uncoated ks=10")
for k, nm in (("coated_ks0.1", "KsTenth"), ("coated_ks100", "KsHundred")):
    record(f"TwAxis{nm}", S[k]["T0"], "{:.2f}", f"gas T on coating, axis, {k}")
    record(f"TwFar{nm}", S[k]["T24"], "{:.2f}", f"gas T on coating, rho=2.4a, {k}")
for k, nm in (("uncoated_ks10", "Unc"), ("coated_ks10", "Coat"), ("coated_ks100", "KsHundred")):
    if S[k]["stag"]:
        record(f"Stag{nm}", max(S[k]["stag"]), "{:.3f}", f"stagnation point above coating on axis, {k}")
for k, nm in (("uncoated_ks10", "Unc"), ("coated_ks10", "Coat"), ("coated_ks100", "KsHundred")):
    if S[k]["above"]:
        record(f"Divide{nm}", S[k]["above"][0], "{:.2f}", f"axial stagnation above particle (from centre), {k}")
record("TwWarmKsHundred", S["coated_ks100"]["T0"] - S["coated_ks100"]["T24"], "{:.2f}", "axis minus rho=2.4a, ks=100")
record("TwColdKsTenth", S["coated_ks0.1"]["T24"] - S["coated_ks0.1"]["T0"], "{:.2f}", "rho=2.4a minus axis, ks=0.1")
