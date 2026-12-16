"""Particle dynamics over the heater array (Section 3 and Section 5.3).

Dimensionless variables: X = k x_c (phase), Z = k h (height of the centre), time tau = t k U_ref.  Then
    dX/dtau = f_x(Z) cos X,    dZ/dtau = f_z(Z) sin X - G m(Z),
with the mobility functions of solver.py (written as functions of Z = ka H) and the settling ratio G.
"""
from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq


# ---------------------------------------------------------------- point particle (closed forms, Sec. 3.2)
def point_mobility(Z, F, beta):
    """f_x, f_z of a point particle (no wall interactions, no Faxen terms) at height Z = kh."""
    e = np.exp(-Z)
    return e * (beta * (1 - Z) - F), e * (beta * Z + F)


def point_streamfunction(X, Z, F, beta, G=0.0):
    """Psi with dX/dtau = dPsi/dZ, dZ/dtau = -dPsi/dX."""
    return np.exp(-Z) * np.cos(X) * (beta * Z + F) + G * X


def point_trap(F, beta):
    """Centre height, orbit period (in tau) and critical settling ratio of the point-particle trap."""
    Zc = 1.0 - F / beta
    omega = beta * np.exp(-Zc)
    return dict(Zc=Zc, period=2 * np.pi / omega, Gc=beta * np.exp(-Zc))


def point_landing(X0, Z0, F, beta):
    """Landing phase of a point particle (G = 0) released at (X0, Z0) outside the trap: the streamline value
    Psi = exp(-Z0) cos X0 (beta Z0 + F) meets the wall Z = 0 where F cos X = Psi, on the side where the drift
    points into the wall (sin X F < 0)."""
    psi = np.exp(-Z0) * np.cos(X0) * (beta * Z0 + F)
    c = psi / F
    if abs(c) > 1:
        return np.nan                        # the streamline never reaches the wall (trapped)
    Xl = np.arccos(c)
    return -Xl if F > 0 else Xl              # F > 0: lands where sin X < 0 (cold half); F < 0: hot half


# ---------------------------------------------------------------- exact mobility functions (tables)
class Mobility:
    """Spline interpolation of tabulated f_x, f_z, f_O and m against s = ln(H - 1), at fixed ka."""

    def __init__(self, ka, H, fx, fz, fO, m):
        self.ka = ka
        s = np.log(np.asarray(H) - 1.0)
        self.Hmin, self.Hmax = float(np.min(H)), float(np.max(H))
        self._sp = {k: CubicSpline(s, np.asarray(v)) for k, v in dict(fx=fx, fz=fz, fO=fO, m=m).items()}

    def __call__(self, key, Z):
        H = np.asarray(Z) / self.ka
        return self._sp[key](np.log(np.clip(H, self.Hmin, self.Hmax) - 1.0))

    def dZ(self, key, Z):
        H = np.asarray(Z) / self.ka
        return self._sp[key](np.log(H - 1.0), 1) / (H - 1.0) / self.ka

    def centre(self):
        """Exact trap-centre height Z* (f_x = 0) on the tabulated range, or nan."""
        Zg = self.ka * np.geomspace(self.Hmin * 1.0001, self.Hmax * 0.999, 2000)
        f = self("fx", Zg)
        idx = np.where(np.sign(f[:-1]) * np.sign(f[1:]) < 0)[0]
        if len(idx) == 0:
            return np.nan
        i = idx[0]
        return brentq(lambda Z: self("fx", Z), Zg[i], Zg[i + 1], xtol=1e-13)

    def Gc(self):
        """Largest settling ratio with a fixed point: G_c = f_z(Z*) / m(Z*)."""
        Zs = self.centre()
        return self("fz", Zs) / self("m", Zs)

    def focus_rate(self, G):
        """Trace of the Jacobian at the fixed point (Sec. 3.3), G m d/dZ ln(f_z/m) at Z*, and the ratio of the
        trace to the square root of the determinant (the orbit frequency of the linearised centre)."""
        Zs = self.centre()
        tr = G * self("m", Zs) * (self.dZ("fz", Zs) / self("fz", Zs) - self.dZ("m", Zs) / self("m", Zs))
        Xs = np.arcsin(np.clip(G * self("m", Zs) / self("fz", Zs), -1, 1))
        det = -self.dZ("fx", Zs) * np.cos(Xs) * self("fz", Zs) * np.cos(Xs)
        return tr, tr / np.sqrt(abs(det)) if det != 0 else np.nan

    def hotline(self, G, gap_min=0.03):
        """Equilibria above the hot line X = pi/2 for the settling ratio G (Sec. 3.3): heights Z_e with
        f_z/m = G. The Jacobian there is diagonal, with eigenvalues -f_x(Z_e) and m (f_z/m)'(Z_e); the point is a
        stable node when both are negative. Returns a list of (Z_e, stable) on gaps >= gap_min."""
        Zg = self.ka * np.geomspace(max(self.Hmin, 1 + gap_min) * 1.0001, self.Hmax * 0.999, 3000)
        r = self("fz", Zg) / self("m", Zg) - G
        out = []
        for i in np.where(np.sign(r[:-1]) * np.sign(r[1:]) < 0)[0]:
            Ze = brentq(lambda Z: self("fz", Z) / self("m", Z) - G, Zg[i], Zg[i + 1], xtol=1e-13)
            slope = self.dZ("fz", Ze) / self("fz", Ze) - self.dZ("m", Ze) / self("m", Ze)
            out.append((Ze, bool(self("fx", Ze) > 0 and slope < 0)))
        return out

    def Glev(self, gap_min=0.03):
        """Largest settling ratio with a stable hot-line equilibrium at a gap >= gap_min: the maximum of f_z/m
        between the smallest admissible height and the trap height Z* (it equals G_c when f_z/m only grows with
        height below the trap)."""
        Zs = self.centre()
        Zlo = self.ka * max(self.Hmin, 1 + gap_min)
        Zg = np.linspace(Zlo, Zs, 2000) if np.isfinite(Zs) else self.ka * np.geomspace(max(self.Hmin, 1 + gap_min),
                                                                                     self.Hmax * 0.999, 2000)
        q = self("fz", Zg) / self("m", Zg)
        return float(q.max()), float(Zg[np.argmax(q)])

    def rhs(self, G=0.0):
        def f(t, y):
            X, Z = y
            return [self("fx", Z) * np.cos(X), self("fz", Z) * np.sin(X) - G * self("m", Z)]
        return f

    def first_integral(self, X, Z):
        """I = cos X exp( int k f_x/f_z dZ ) (G = 0), with the integral from Z* (Sec. 3.3)."""
        Zs = self.centre()
        Zg = np.linspace(Zs, Z, 401)
        val = np.trapezoid(self("fx", Zg) / self("fz", Zg), Zg)
        return np.cos(X) * np.exp(val)

    def trajectory(self, X0, Z0, G=0.0, tmax=200.0, wall_gap=1.0):
        """Integrate until contact (Z = ka * (1 + wall_gap_min)) or tmax."""
        Zmin = self.ka * self.Hmin
        hit = lambda t, y: y[1] - Zmin
        hit.terminal, hit.direction = True, -1
        return solve_ivp(self.rhs(G), [0, tmax], [X0, Z0], events=hit, rtol=1e-9, atol=1e-11,
                         dense_output=True, max_step=0.5)
