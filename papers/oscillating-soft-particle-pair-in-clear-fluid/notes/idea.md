# Stage 1 — Idea notes

## Sources supplied by the author
- `inputs/two_soft_in_porous_draft2.pdf` — Aamer, Faltas, Ahmed, El Sayed, Mahrous, *Hydrodynamic screening of soft
  particle pairs in porous media* (draft 2; same project as `papers/two-soft-particles-in-brinkman-medium/`).
  Supplies the full mathematical machinery: two-frame stream functions, Gegenbauer/half-integer Bessel modes,
  shell pressure constants c_k, overdetermined boundary collocation, two exact drag expressions, the translating
  shell matrix, slip cores, stress jump.
- M. El Sayed et al., *Oscillatory thermocapillary migration of a rigid porous particle*, Int. J. Heat Fluid Flow
  122 (2026) 110806, doi:10.1016/j.ijheatfluidflow.2026.110806 (PDF not stored in the repo: publisher copy).
  Supplies the handling of time-harmonic flow: unsteady Stokes outside, unsteady Brinkman inside,
  complex screening parameters, OTW stress jump at a porous/clear-fluid surface, the Gamma = omega K / nu << 1
  validity condition for the Brinkman description, in-phase / out-of-phase force decomposition.

## The idea (working sentence)
Exact semi-analytical solution (two-frame boundary collocation) for the small-amplitude rectilinear (axial)
oscillations of two coaxial soft particles — slip cores with porous shells whose matrices oscillate with the cores —
in an unbounded clear viscous fluid, with an Ochoa-Tapia–Whitaker stress jump at each shell surface; the outputs are
the complex hydrodynamic force on each particle, split into interaction damping and interaction added mass.

## Mapping onto the porous-medium paper
Time dependence Re[(.) e^{-i w t}] (sign convention to be fixed; El Sayed uses e^{+i w t}).
- Exterior (clear fluid): -i w rho u = -grad p + mu lap u  ->  (lap - lam_f^2) u = grad p / mu,
  lam_f^2 = -i w rho / mu, lam_f b1 = e^{-i pi/4} Wo,  Wo = b1 sqrt(rho w / mu).
  This is exactly the exterior Brinkman equation with alpha_3^2 -> lam_f^2 (purely imaginary), so the
  "alpha_3 -> i-type" substitution of the author is: alpha_3^2 -> -i Wo^2 (alpha_3 -> e^{-i pi/4} Wo).
- Shells: -i w rho/phi_k u = -grad p + mu_k lap u - (mu/K_k)(u - U_k e_z)  ->  complex
  alpha_k^2 = phi_k/K_k - i w rho/(mu_k phi_k)   [pore-fluid inertia form to be agreed].
  The matrix term stays a constant body force, still absorbed in the reduced pressure.
- Interface: OTW jump (the K_3 -> infinity limit of Eq. (2.16) of the draft): tau_krt - tau_3rt = (mu xi/sqrt K_k) u_kt.
- Drag theorem: div tau_3 = -i w rho u_3 = mu lam_f^2 u_3, so Eq. (4.9) of the draft carries over with
  mu_3 alpha_3^2 -> mu lam_f^2; the force contains Stokes drag, added mass and Basset (history) parts.
- Pressure carried by harmonic modes, p_3 = -mu lam_f^2 sum A_jn r^-n P_{n-1}/n: this is the potential-flow
  (added-mass) pressure — the oscillatory analogue of the Darcy dipole of the porous paper.

## Physics expected
- Wo -> 0: quasi-steady creeping pair in clear fluid (Aamer et al., predecessor paper) recovered.
- Wo -> infinity: Stokes layer thin, exterior flow potential; interaction dominated by the r^-3 potential dipole
  -> the analogue of the "Darcy dipole" result: interaction added mass of two spheres (potential theory),
  and a soft shell that lets fluid through should weaken it (testable claim, parallel to the decoupling finding).
- Viscous penetration depth delta_v = sqrt(2 nu / w) vs gap and vs shell screening length 1/alpha_k:
  a regime map (Wo, alpha_k) of interaction damping and interaction added mass, sign changes of the
  interaction added mass (cf. the single-particle-near-interface paper in this repo).
- In-phase vs anti-phase (Ur = +1 / -1) and arbitrary phase lag Ur = e^{i phi}.

## Open questions for the author (asked in chat)
See conversation, Stage 1.
