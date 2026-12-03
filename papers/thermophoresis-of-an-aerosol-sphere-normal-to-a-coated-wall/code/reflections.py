"""Far-field approximation by one reflection from the wall (method of reflections), independent of solver.py.

The particle is a temperature dipole T' = R1 E a^3 z/r^3 and a potential (source) dipole of the flow,
v = U a^3/(2 r^3)(3 cos(theta) r_hat - z_hat). One reflection from the wall at z = -b, with the thermal reflection
factor Phi(tau) kept exact, gives (lengths in a, velocities in U_s):
  thermal: E_ref/E = R1 int tau^2 Phi e^{-2b tau} dtau
  flow   : v_ref = -(U/2) I_H,  I_H = int tau^2 [1 + (2 + delta) b tau] e^{-2b tau} dtau, delta = -4 C tau/(1 + 2 C tau)
  creep  : v_c = -b int sigma R1 tau^3 (1 + Phi) e^{-2b tau}/(1 + 2 C tau) dtau,   C = C_mw*
  U = [U0 (1 + E_ref/E) + v_c] / (1 + I_H/2);   neglected: Faxen terms and second reflections, O((a/b)^5).
Leading terms: U/U0 = 1 - (a/b)^3 (R1/4 + 1/2) + (a/b)^4 [3/4 R1 C_eff + 3/2 C_mw - 3/2 sigma R1 C_eff/U0] + ...,
with C_eff = C_tw* + d*/k_c*.
"""
import numpy as np
from scipy import integrate


def R1_iso(ks, Ct):
    return (1 - ks + ks * Ct) / (2 + ks + 2 * ks * Ct)


def U0_iso(ks, Ct, Cm):
    return -2.0 * (1 + ks * Ct) / ((1 + 2 * Cm) * (2 + ks + 2 * ks * Ct))


def Phi(t, kc, d, Ctw):
    if d <= 0:
        return -(1 - Ctw * t) / (1 + Ctw * t)
    th = np.tanh(t * d)
    return (th - kc * (1 - Ctw * t)) / (th + kc * (1 + Ctw * t))


def reflections(ab, ks, Ct, Cm, kc, d, Ctw, Cmw, sigma):
    """U/U0 by one reflection."""
    b = 1.0 / ab
    R1, U0 = R1_iso(ks, Ct), U0_iso(ks, Ct, Cm)
    q = lambda f: integrate.quad(f, 0, np.inf, limit=400, epsabs=1e-15, epsrel=1e-12)[0]
    I_T = q(lambda t: t ** 2 * Phi(t, kc, d, Ctw) * np.exp(-2 * b * t))
    I_H = q(lambda t: t ** 2 * (1 + (2 - 4 * Cmw * t / (1 + 2 * Cmw * t)) * b * t) * np.exp(-2 * b * t))
    v_c = -b * q(lambda t: sigma * R1 * t ** 3 * (1 + Phi(t, kc, d, Ctw)) * np.exp(-2 * b * t) / (1 + 2 * Cmw * t))
    return (U0 * (1 + R1 * I_T) + v_c) / (1 + I_H / 2) / U0


def series(ab, ks, Ct, Cm, kc, d, Ctw, Cmw, sigma):
    """Two-term small-(a/b) expansion; valid for b >> C_eff and b >> d."""
    R1, U0 = R1_iso(ks, Ct), U0_iso(ks, Ct, Cm)
    Ce = Ctw + (d / kc if d > 0 else 0.0)
    return 1 - ab ** 3 * (R1 / 4 + 0.5) + ab ** 4 * (0.75 * R1 * Ce + 1.5 * Cmw - 1.5 * sigma * R1 * Ce / U0)
