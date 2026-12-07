"""Cap-heated Janus sphere under modulated heating in an unsteady Brinkman medium.

Dimensionless throughout: lengths a, temperature qbar*a/k_e, velocity U_ref = mu_T*qbar/k_e,
stress mu_tilde*U_ref/a, force mu_tilde*a*U_ref, time dependence exp(-i*omega*t).

The heating q(t) = qbar (1 + cos wt) = qbar + Re[qbar exp(-iwt)] is split into a steady harmonic (Omega_T = 0,
Gamma = lambda) and an oscillating harmonic (Omega_T > 0, Gamma = sqrt(lambda^2 - i M^2)); both have unit flux
amplitude, so every function below takes the harmonic's parameters and returns its complex amplitude.

Parameters
    lam    Brinkman screening a*sqrt(mu/(mu_tilde K))
    OmT    thermal Womersley number of the medium a*sqrt(omega/alpha_e)   (0 = steady)
    kap    conductivity ratio k_p/k_e
    gam    diffusivity ratio alpha_p/alpha_e   (Omega_Tp = OmT/sqrt(gam))
    P      M^2/Omega_T^2 = rho*alpha_e/(eps*mu_tilde) = 1/(Pr*eps*eta), Pr = mu/(rho*alpha_e)
    ms_eps particle-inertia group m* eps (m* = rho_p/rho), entering through omega a^2 rho_p/mu_tilde = m* eps M^2
"""
from __future__ import annotations

import numpy as np
from math import comb
from scipy.special import spherical_jn, spherical_yn, spherical_kn, eval_legendre, lpmv
from scipy.integrate import quad

# ----------------------------------------------------------------------------------------------- cap flux

def q_coeff(n: int) -> float:
    """Legendre coefficient of f(theta) = cos(theta) H(cos(theta)) by quadrature."""
    val, _ = quad(lambda m: m * eval_legendre(n, m), 0.0, 1.0, epsabs=1e-14, epsrel=1e-13, limit=200)
    return (2 * n + 1) / 2 * val


def dfact(m: int) -> int:
    """Double factorial with (-1)!! = 1."""
    out = 1
    while m > 1:
        out *= m
        m -= 2
    return out


def q_closed(n: int) -> float:
    """Closed form: q0 = 1/4, q1 = 1/2, odd n >= 3 zero, q_{2k} = (-1)^{k+1}(4k+1)(2k-3)!!/(2^{k+2}(k+1)!)."""
    if n == 0:
        return 0.25
    if n == 1:
        return 0.5
    if n % 2 == 1:
        return 0.0
    k = n // 2
    from math import factorial
    return (-1) ** (k + 1) * (4 * k + 1) * dfact(2 * k - 3) / (2 ** (k + 2) * factorial(k + 1))


# ----------------------------------------------------------------------------------------------- parameters

def wavenumbers(OmT: float, gam: float):
    s = np.exp(1j * np.pi / 4)
    return s * OmT, s * OmT / np.sqrt(gam)


def Gamma(lam: float, OmT: float, P: float) -> complex:
    """Unsteady Brinkman screening, principal root (Re > 0)."""
    M2 = P * OmT ** 2
    g = np.sqrt(complex(lam ** 2, -M2))
    return g if g.real >= 0 else -g


def h1(n, z, derivative=False):
    return spherical_jn(n, z, derivative) + 1j * spherical_yn(n, z, derivative)


# ----------------------------------------------------------------------------------------------- thermal

def _hpoly(n, z):
    """Sum in h_n^(1)(z) = (-i)^(n+1) e^{iz}/z * sum_k i^k (n+k)!/(k!(n-k)!(2z)^k)."""
    from math import factorial
    return sum((1j) ** k * factorial(n + k) / (factorial(k) * factorial(n - k)) / (2 * z) ** k for k in range(n + 1))


def h_ratio(n, z, r):
    """h_n^(1)(z r)/h_n^(1)(z), evaluated without overflow."""
    r = np.asarray(r, float)
    return np.exp(1j * z * (r - 1.0)) / r * _hpoly(n, z * r) / _hpoly(n, z)


def h_logder(n, z):
    """z h_n'(z)/h_n(z), from the polynomial form (exact, no overflow)."""
    from math import factorial
    # derivative of log h_n: d/dz [iz - ln z + ln poly(z)];  z poly'(z) = -sum_k k a_k z^-k
    zdpoly = -sum(k * (1j) ** k * factorial(n + k) / (factorial(k) * factorial(n - k)) / (2 * z) ** k
                  for k in range(n + 1))
    return 1j * z - 1.0 + zdpoly / _hpoly(n, z)


def j_logder(n, z, depth=None):
    """z j_n'(z)/j_n(z) = z j_{n-1}/j_n - (n+1), with j_n/j_{n-1} from the continued fraction
    j_n/j_{n-1} = z/(2n+1 - z^2/(2n+3 - z^2/(2n+5 - ...))) evaluated backwards (converges for all z)."""
    if abs(z) < 1e-8:
        return complex(n)
    depth = depth or int(60 + 2 * abs(z))
    t = 0j
    for k in range(depth, 0, -1):
        t = z * z / (2 * (n + k) + 1 - t)
    ratio = z / (2 * n + 1 - t)          # j_n / j_{n-1}
    if n == 0:
        # z j_0'/j_0 = z cot z ... - 1 ; j_0'/j_0 = -j_1/j_0
        t = 0j
        for k in range(depth, 0, -1):
            t = z * z / (2 * (1 + k) + 1 - t)
        r1 = z / (3 - t)                  # j_1/j_0
        return -z * r1
    return z / ratio - (n + 1)


def thermal_coeffs(n: int, OmT: float, kap: float, gam: float):
    """Surface-normalised coefficients: returns (c_n, c_n) where c_n is the P_n amplitude of the surface
    temperature; Theta_e = c_n [h_n(sig_e r)/h_n(sig_e)] P_n, Theta_p = c_n [j_n(sig_p r)/j_n(sig_p)] P_n.
    c_n = q_n / (kap Lp - Le), Lp = sig_p j_n'/j_n, Le = sig_e h_n'/h_n (= n and -(n+1) at OmT = 0)."""
    qn = q_closed(n)
    if OmT == 0:
        c = qn / (n * kap + n + 1)
        return c, c
    se, sp = wavenumbers(OmT, gam)
    c = qn / (kap * j_logder(n, sp) - h_logder(n, se))
    return c, c


def surface_temp(n: int, OmT: float, kap: float, gam: float) -> complex:
    """c_n: amplitude of P_n in the surface temperature Theta(1, theta)."""
    return thermal_coeffs(n, OmT, kap, gam)[0]


def _j_ratio(n, z, r):
    """j_n(z r)/j_n(z) for r <= 1."""
    r = np.asarray(r, float)
    return spherical_jn(n, z * r) / spherical_jn(n, z)


def theta_e(r, th, OmT, kap, gam, N=40):
    """Medium temperature amplitude (complex) at (r, theta), r >= 1."""
    r = np.asarray(r, float)
    mu = np.cos(th)
    out = np.zeros(np.broadcast(r, mu).shape, complex)
    se, _ = wavenumbers(OmT, gam)
    for n in range(N + 1):
        if q_closed(n) == 0.0:
            continue
        c = surface_temp(n, OmT, kap, gam)
        rad = c * r ** (-(n + 1)) if OmT == 0 else c * h_ratio(n, se, r)
        out = out + rad * eval_legendre(n, mu)
    return out


def theta_p(r, th, OmT, kap, gam, N=40):
    """Particle temperature amplitude (complex) at (r, theta), r <= 1."""
    r = np.asarray(r, float)
    mu = np.cos(th)
    out = np.zeros(np.broadcast(r, mu).shape, complex)
    _, sp = wavenumbers(OmT, gam)
    for n in range(N + 1):
        if q_closed(n) == 0.0:
            continue
        c = surface_temp(n, OmT, kap, gam)
        rad = c * r ** n if OmT == 0 else c * _j_ratio(n, sp, r)
        out = out + rad * eval_legendre(n, mu)
    return out


# ----------------------------------------------------------------------------------------------- flow modes
# Stream function psi = sum_n f_n(r) Q_n(theta), Q_n = sin^2(theta) P_n'(cos theta);
# v_r = -n(n+1) f P_n / r^2,  v_theta = f' sin(theta) P_n' / r;  f_n = E_n r^-n + F_n g_n(r), g_n = r k_n(Gamma r).

STOKES_TOL = 1e-6


def g_fun(n, G, r):
    """g_n(r) = r k_n(G r) and its first two derivatives; for |G| < STOKES_TOL the Stokes mode r^(2-n)."""
    r = np.asarray(r, float)
    if abs(G) < STOKES_TOL:
        return r ** (2.0 - n), (2.0 - n) * r ** (1.0 - n), (2.0 - n) * (1.0 - n) * r ** (-float(n))
    k, dk = spherical_kn(n, G * r), spherical_kn(n, G * r, True)
    g = r * k
    dg = k + G * r * dk
    d2g = (n * (n + 1) / r ** 2 + G ** 2) * g        # (L_n - G^2) g = 0
    return g, dg, d2g


def mode_coeffs(n, G, cn, U=0.0):
    """E_n, F_n from no penetration and slip: f(1) = -U/2 delta_n1, f'(1) = cn - U delta_n1."""
    f1 = -U / 2 if n == 1 else 0.0
    df1 = cn - (U if n == 1 else 0.0)
    g, dg, _ = g_fun(n, G, 1.0)
    # E + F g = f1 ; -n E + F dg = df1
    F = (df1 + n * f1) / (dg + n * g)
    E = f1 - F * g
    return E, F


def force_closed(G, U, c1):
    """Hydrodynamic force F_z = -6 pi U (1 + G + G^2/9) + 4 pi (1 + G) c1 (traction integral, Appendix B)."""
    return -6 * np.pi * U * (1 + G + G ** 2 / 9) + 4 * np.pi * (1 + G) * c1


# ----------------------------------------------------------------------------------------------- observables

def drift(lam, kap):
    """Steady self-thermophoretic speed U_s/U_ref = (1+lam) / (3 (kap+2)(1+lam+lam^2/9))."""
    return (1 + lam) / (3 * (kap + 2) * (1 + lam + lam ** 2 / 9))


def harmonic_velocity(lam, OmT, kap, gam, P, ms_eps):
    """Complex velocity amplitude of a harmonic (steady if OmT = 0) from F = -i (4pi/3) m* eps M^2 U."""
    G = Gamma(lam, OmT, P) if OmT > 0 else complex(lam)
    c1 = surface_temp(1, OmT, kap, gam)
    M2 = P * OmT ** 2
    den = 6 * np.pi * (1 + G + G ** 2 / 9) - 1j * (4 * np.pi / 3) * ms_eps * M2
    return 4 * np.pi * (1 + G) * c1 / den


def stresslet_closed(lam, OmT, kap, gam, P):
    """Stresslet S (S_ij = S (3 e_z e_z - I)/2) from the mode-2 coefficients, formula of Appendix B."""
    G = Gamma(lam, OmT, P) if OmT > 0 else complex(lam)
    c2 = surface_temp(2, OmT, kap, gam)
    return stresslet_from_c2(G, c2)


def stresslet_from_c2(G, c2):
    """Closed form (Appendix B): S = (8 pi/3) c2 (G^2 + 3G + 3)/(1 + G) = (8 pi/3) G^2 E_2; S -> 8 pi c2 as G -> 0."""
    return 8 * np.pi / 3 * c2 * (G ** 2 + 3 * G + 3) / (1 + G)


def stresslet_quadrature(G, c2):
    """Independent check: Batchelor surface integral of the mode-2 traction and velocity by Gauss quadrature."""
    E, F = mode_coeffs(2, G, c2)
    g, dg, d2g = g_fun(2, G, 1.0)
    return _stresslet_mode2(G, E, F, g, dg, d2g)


def _stresslet_mode2(G, E, F, g, dg, d2g):
    # f, f', f'' at r = 1 for f = E r^-2 + F g
    f = E + F * g
    df = -2 * E + F * dg
    d2f = 6 * E + F * d2g
    # traction components at r = 1 for mode n = 2:  t_r = a_r P_2, t_th = a_t sin(th) P_2'
    # p = -G^2 * n E P_n (potential part), sigma_rr = -p + 2 dv_r/dr, dv_r/dr = -6 P2 (f' - 2 f)
    a_r = G ** 2 * 2 * E - 12 * (df - 2 * f)
    a_t = d2f - 2 * df + 6 * f
    # Batchelor: S_ij = int [ (x_i t_j + x_j t_i)/2 - delta_ij x.t /3 - (u_i n_j + u_j n_i) ] dS ; zz component
    # evaluated by quadrature over theta (exact for polynomials) in stresslet_quadrature; closed form:
    #   S = S_zz  with S_zz = 2 pi int_0^pi [ z t_z - (x.t)/3 - 2 u_z n_z ] sin th dth
    th, w = np.polynomial.legendre.leggauss(40)
    mu = th
    s = np.sqrt(1 - mu ** 2)
    P2 = 0.5 * (3 * mu ** 2 - 1)
    dP2 = 3 * mu
    tr = a_r * P2
    tt = a_t * s * dP2
    tz = tr * mu - tt * s
    xt = tr                      # x.t at r = 1
    ur = -6 * f * P2
    ut = df * s * dP2
    uz = ur * mu - ut * s
    integrand = mu * tz - xt / 3 - 2 * uz * mu
    return 2 * np.pi * np.sum(w * integrand)


# ----------------------------------------------------------------------------------------------- fields

def velocity_field(r, th, lam, OmT, kap, gam, P, ms_eps, N=30, U=None):
    """Complex amplitude of (v_r, v_theta) in the laboratory frame at r >= 1."""
    G = Gamma(lam, OmT, P) if OmT > 0 else complex(lam)
    if U is None:
        U = harmonic_velocity(lam, OmT, kap, gam, P, ms_eps)
    r = np.asarray(r, float)
    mu = np.cos(th)
    s = np.sin(th)
    vr = np.zeros(np.broadcast(r, mu).shape, complex)
    vt = np.zeros_like(vr)
    for n in range(1, N + 1):
        cn = surface_temp(n, OmT, kap, gam) if q_closed(n) != 0 else 0.0
        if cn == 0 and n != 1:
            continue
        E, F = mode_coeffs(n, G, cn, U if n == 1 else 0.0)
        g, dg, _ = g_fun(n, G, r)
        f = E * r ** (-n) + F * g
        df = -n * E * r ** (-n - 1) + F * dg
        Pn = eval_legendre(n, mu)
        dPn = -lpmv(1, n, mu) / np.where(s == 0, 1, s)   # P_n'(mu)
        dPn = np.where(s == 0, n * (n + 1) / 2 * np.sign(mu) ** (n + 1), dPn)
        vr = vr - n * (n + 1) * f * Pn / r ** 2
        vt = vt + df * s * dPn / r
    return vr, vt


def stream_function(r, th, lam, OmT, kap, gam, P, ms_eps, N=30, U=None):
    """Complex amplitude of psi in the laboratory frame (r >= 1)."""
    G = Gamma(lam, OmT, P) if OmT > 0 else complex(lam)
    if U is None:
        U = harmonic_velocity(lam, OmT, kap, gam, P, ms_eps)
    r = np.asarray(r, float)
    mu = np.cos(th)
    s2 = np.sin(th) ** 2
    psi = np.zeros(np.broadcast(r, mu).shape, complex)
    for n in range(1, N + 1):
        cn = surface_temp(n, OmT, kap, gam) if q_closed(n) != 0 else 0.0
        if cn == 0 and n != 1:
            continue
        E, F = mode_coeffs(n, G, cn, U if n == 1 else 0.0)
        g, _, _ = g_fun(n, G, r)
        f = E * r ** (-n) + F * g
        # P_n'(mu) via recurrence-free formula: (1-mu^2) P_n' = n (P_{n-1} - mu P_n)
        dPn_s2 = n * (eval_legendre(n - 1, mu) - mu * eval_legendre(n, mu))
        psi = psi + f * dPn_s2
    return psi
