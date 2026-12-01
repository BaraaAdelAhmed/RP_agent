# Outline

Chosen title: Frequency-dependent hydrodynamic interaction of soft particle pairs: damping, added mass and phase-lag effects

Revision (author, stage 3): fewer subsections — merged layout below supersedes the detailed numbering further down.

## Merged layout
- 1 Introduction: 1.1 Soft particles under oscillatory forcing and unsteady Stokes flow; 1.2 Oscillating particle pairs; 1.3 Gap, contributions and organisation.
- 2 Physical Model and Problem Formulation: 2.1 Geometry and governing equations; 2.2 Boundary and interface conditions; 2.3 Dimensionless groups, realistic values and quantities sought.
- 3 Solution by Two-Frame Boundary Collocation: 3.1 General solutions in the shells and the fluid; 3.2 Collocation system and the isolated soft sphere.
- 4 Exact Force Theorems, Impedance and Limits: 4.1 Two exact force expressions; 4.2 Impedance matrix, phase-lag power and limiting cases.
- 5 Validation and Convergence (no subsections).
- 6 Results and Discussion: 6.1 Isolated particle and pair interaction versus frequency (Figs 3-5); 6.2 Phase lag and dissipated power (Fig 6); 6.3 Shell structure, core slip and stress jump (Figs 7-9); 6.4 Flow structure, insights and limitations (Fig 10).
- 7 Conclusion. Appendices A-D unchanged.

Format: generic `\documentclass[11pt]{article}`, 1 in margins, natbib author–year. Time dependence
Re[(.) e^{-i omega t}] throughout. House style of `docs/paper-standards.md` §6.

## Abstract (guide bullets + commented one-paragraph draft)
- Context: soft (core–shell) particles under oscillatory driving — acoustofluidics, optical/magnetic tweezers,
  AFM colloidal probes, oscillatory microrheology, ultrasound-driven drug carriers.
- Gap: oscillating pairs treated only for solid or slip spheres; soft pairs only in steady creeping flow; oscillating
  porous particles only alone.
- What we do: exact two-frame collocation solution (unsteady Stokes outside, unsteady Brinkman in translating shells,
  slip cores, OTW stress jump); exact force theorem; complex impedance matrix for any amplitude ratio and phase lag.
- Key results: to be filled from the figures (crossover Womersley number, phase-lag optimum, where shell / slip /
  jump matter).
- Implication: interpretation of two-probe oscillatory experiments on soft colloids; benchmark.

## 1. Introduction (guide points only)
- 1.1 Soft particles under oscillatory forcing (applications; Brinkman shells; hydrophobic cores).
- 1.2 Unsteady Stokes flow: Stokes drag, added mass and history force; single oscillating porous particles
  (Prakash & Raja Sekhar; Ollila et al.; El Sayed et al.; Faltas et al. 2026); stress jump (Ochoa-Tapia & Whitaker).
- 1.3 Hydrodynamic interaction of oscillating pairs (Stimson–Jeffery and Gluckman et al. for the steady case; Ardekani
  & Rangel; Faltas & El-Sapa; El-Sapa & Alhejaili; Brinkman/micropolar/couple-stress variants; Aamer et al. 2025 steady
  soft pair).
- 1.4 Gap and contributions (bullets of the novelty report).
- 1.5 Organisation.

## 2. Physical Model and Problem Formulation (in full)
- 2.1 Geometry and coordinate systems — Fig. 1 schematic (two soft particles, cores a_k, shells b_k, separation h,
  velocities Re[U_k e^{-i omega t}] e_z, U_2 = U_r U_1 with U_r = |U_r| e^{i phi}); Eqs. relating the two frames.
- 2.2 Governing equations — unsteady Stokes in the fluid, -i omega rho u = -grad p + mu lap u; unsteady Brinkman in
  the shells with the Darcy term on the velocity relative to the oscillating matrix and the pore-fluid inertia;
  complex screening parameters lam^2 = -i omega rho/mu (exterior), alpha_k^2 = phi_k/K_k - i omega rho/mu (shell;
  derive); reduced pressure absorbing the matrix body force. Assumptions in prose: small amplitude (|U|/omega << gap),
  Re << 1 while Wo = O(1) allowed, rigid homogeneous shells, Gamma_k = omega K_k/nu << 1, same fluid everywhere.
- 2.3 Boundary and interface conditions — slip on cores (Navier, oscillating core); continuity of velocity and normal
  stress at r_k = b_k; OTW tangential stress jump; decay at infinity; energy/uniqueness remark for xi.
- 2.4 Dimensionless groups and realistic values — Wo, alpha_k b_1, sigma_k, delta, lambda_k, xi, U_r = |U_r| e^{i phi},
  Gamma_k = Wo^2 phi_k / (alpha_k b_1)^2; table of symbols; table of realistic ranges (AFM probe, optical tweezers,
  acoustofluidics, microgels).
- 2.5 Quantities sought — complex forces F_k; impedance matrix F_k = -sum_j Z_kj U_j; normalisation by the Stokes
  drag 6 pi mu b_1; damping (Re Z) and added mass (Im Z / omega); time-averaged power
  <P> = (1/2) Re(U^H Z U) as a function of phi; why the problem is hard (two frames, complex Bessel modes with
  oscillating decay, thin Stokes layers at large Wo, stress-jump coupling).

## 3. Solution by Two-Frame Boundary Collocation (in full)
- 3.1 Stream functions; E^2 (E^2 - lam^2) psi = 0 outside, E^2 (E^2 - alpha_k^2) psi_k = 0 in shells; complex
  arguments of K_{n-1/2}, I_{n-1/2} (half-integer: elementary functions; branch Re lam > 0).
- 3.2 General solutions: shells (four families) and exterior (two families in each frame); velocities, pressures
  (harmonic modes carry the pressure: potential-flow part), stresses; pressure constants c_k.
- 3.3 Collocation system (12N + 2 complex unknowns), scaling, overdetermined least squares; Algorithm box.
- 3.4 Isolated soft sphere: closed 6x6 complex system; checks: Stokes' oscillating-sphere force
  F = -6 pi mu b U (1 + lam b + lam^2 b^2/9) (solid limit), porous sphere of Prakash & Raja Sekhar, steady limit.

## 4. Exact Force Theorems and Limiting Cases (in full)
- 4.1 Force from the shell coefficients (Method 1).
- 4.2 Oscillatory force theorem (Method 2): div tau = -i omega rho u outside ⇒ F_k = mu lam^2 (2 pi A_k2 +
  ∮ z u_r dS); physical reading: unsteady Stokeslet + inertia of the fluid volume flux through the particle; solid limit.
- 4.3 Impedance matrix, reciprocity Z_12 = Z_21 (for equal-size pair symmetry and Lorentz reciprocal theorem for
  unsteady Stokes — state and verify numerically), damping and added-mass interaction coefficients, phase-lag power and
  its optimum phi*.
- 4.4 Limits: Wo -> 0 (steady soft pair of Aamer et al.); shells -> core (oscillating slip pair); impermeable shells;
  Wo -> infinity (potential flow, added mass of two spheres; Stokes-layer correction).

## 5. Validation and Convergence (in full)
- Table: isolated solid / slip / porous / soft sphere vs closed forms.
- Table: Wo -> 0 vs steady pair code; two solid spheres at Wo -> 0 vs Stimson–Jeffery.
- Table: large Wo two solid spheres vs potential-flow added mass (independent bispherical or image-series computation).
- Table + Fig. 2: convergence E(N) at Wo = 1, 10 and delta up to 0.99; residuals between points; two force methods.

## 6. Results and Discussion (in full; computed with our scripts)
Parameter table (booktabs) with base case. Γ-invalid region shaded on every frequency figure.
- Fig. 3 — Isolated soft sphere: normalised damping Re Z/(6 pi mu b) and added mass Im Z/(omega m_f) vs Wo, curves for
  alpha_1 b_1 = 1, 5, 20, infinity (solid); baseline for the interaction.
- Fig. 4 — Interaction coefficients vs delta (self Z_11 relative to isolated; mutual Z_12), panels (a) damping,
  (b) added mass, curves Wo = 0.1, 1, 5, 20. Claim: viscous coupling dominates at low Wo, added-mass coupling at high Wo.
- Fig. 5 — Mutual damping and mutual added mass vs Wo for delta = 0.5, 0.8, 0.95: crossover Womersley number where
  the interaction added mass changes sign; scaling of the crossover with the gap (gap ~ penetration depth).
- Fig. 6 — Time-averaged power of the pair vs phase lag phi (|U_r| = 1), curves for Wo, two panels for delta; optimum
  phi*(Wo); inset or second panel phi* vs Wo.
- Fig. 7 — Shell structure: interaction coefficients vs Wo for alpha_1 b_1 (1, 5, 20) and a_1/b_1 (0.3, 0.6, 0.9).
- Fig. 8 — Core slip lambda_1 and stress jump xi: relative change of Z_11 and Z_12 vs Wo; frequency window where each
  matters (expected: when the penetration depth reaches the core / the shell surface layer).
- Fig. 9 — Regime map in the (Wo, alpha_1 b_1) plane of the interaction strength |Z_12|/|Z_11^iso| with
  contours of the dominant mechanism; Γ = 1 line.
- Fig. 10 — Streamlines (Re and Im parts of psi, or psi at omega t = 0 and pi/2), four panels: in-phase / anti-phase,
  Wo = 1 and 10; shows Stokes layers, flow through shells, recirculation.
- Table — sample values of Z_11, Z_12 for benchmarking.
- 6.x Insights, limitations and sensitivity (Γ validity, small amplitude, closure assumptions, xi calibration).

## 7. Conclusion (guide bullets)

## Appendices (in full)
- A. Gegenbauer and complex-argument half-integer Bessel identities.
- B. Fully substituted collocation conditions and rotation of the neighbour's field.
- C. Derivation of the two force expressions in the oscillatory case.
- D. Closed 6x6 system for the isolated soft sphere.
