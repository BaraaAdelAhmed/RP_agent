# Draft audit — 1st draft pass (v0 snapshot in versions/v0)

Severity: C = critical (wrong/undefined), M = major (breaks flow), m = minor.
Author's requests for this pass (chat, 2026-12-01): new schematic (new view, nothing overlapping); symbol names
different from the two-soft-in-porous paper; new section titles, structure tweaks allowed; alternative mathematical
forms rather than repeating the porous paper; keep the figures; fewer appendices; shorten reference [2]; smaller
margins; authors M. El Sayed, A. S. Aamer, Samar A. Mahrous, Baraa A. Ahmed; bibliography without ISSN and URL.

## 1. Notation (overlap with the porous paper -> renaming plan)
Current symbols shared with `two-soft-particles-in-brinkman-medium` (same letter, same meaning): a_k, b_k, h,
(r_k, theta_k, phi), zeta_k, U_k, U_r, phi_k, K_k, mu_k, alpha_k, beta_k, lambda_k, xi, delta, psi, E^2, G_n, P_n,
A_n..D_n, c_k, N. Proposed new set (each defined at first use, one meaning each):

| Quantity | v0 | new |
|---|---|---|
| outer (shell) radius | b_k | R_k |
| core radius | a_k | c_k |
| centre distance; gap | h; (h-b1-b2) | d; g = d - R_1 - R_2 |
| separation parameter | delta | s = (R_1+R_2)/d |
| spherical coords, cos | (r_k, theta_k, phi), zeta_k | (r_k, vartheta_k, varphi), eta_k |
| particle velocity amplitude; ratio; phase lag | U_k; U_r = abs e^{i varphi_r} | v_k; Upsilon = v_2/v_1 = abs(Upsilon) e^{i Theta}; Theta |
| porosity; permeability | phi_k; K_k | epsilon_k; kappa_k |
| effective viscosity | mu_k | mu~_k = mu/epsilon_k |
| Darcy screening (dimensional; dimensionless) | alpha_k; alpha-hat | chi_k = sqrt(epsilon_k/kappa_k); chi-hat_k = chi_k R_1 |
| complex wavenumbers fluid / shell | kappa; gamma_k | q; q_k (q_k^2 = chi_k^2 + q^2) |
| slip | beta_k (friction), lambda_k = mu_k/(a beta) | slip length ell_k, Lambda_k = ell_k/c_k (same value as v0 lambda) |
| stress-jump coefficient; group | xi; xi-hat | beta (Ochoa-Tapia–Whitaker's own symbol); beta-hat_k |
| stream function; operator | psi; E^2 | Psi; script-E^2 |
| angular functions | G_n | script-I_n (Gegenbauer function notation of Haberman & Sayre) |
| radial Bessel modes | sqrt(r) K_{n-1/2}, sqrt(r) I_{n-1/2} | r k_{n-1}(q r), r i_{n-1}(q r) (modified spherical Bessel) |
| shell coefficients | A,B,C,D^(k)_n | s^(k)_{n,l}, l = 1..4 with basis f_{n,l} |
| exterior coefficients | script-A_{jn}, script-B_{jn} | M_{jn} (potential multipole), T_{jn} (vortical) |
| pressure constant | c_k | Pi_k |
| flux moment | Phi_k | Q_k |
| isolated dipole per unit velocity | A-hat_k | D_k |
| added-mass (inertial) coefficient | M_kj | m_kj ; C_kj kept |
| collocation points | M = N+1 | N_c = N+1 |
Figures carry delta, alpha-hat, lambda, xi, varphi_r, U_r, b_1 in their labels -> relabel only (same data, same plots).
Other notation items: (m) Re used both for Reynolds number and real part -> Reynolds number written Re_p;
(m) eq. numbering of the force section heavy -> keep only referenced equations numbered.

## 2. Physical terms
Defined physically: viscous penetration depth, history force, added mass, stress jump, Womersley number, pore-scale
unsteadiness Gamma. Missing: "Brinkman layer" (used in Results, not defined) (M); "Stokeslet strength" (Sec. 4, needs a
sentence) (m); "impedance" vs "resistance" (m).

## 3. Equation checks (notes/checks/check1_symbolic.py, all pass)
- Far-field crossover polynomial Im[(1+k+k^2/3)(1+3/k+3/k^2)] and its zero at Wo = sqrt3: verified.
- Rigid-sphere dipole and Stokes force F = -6 pi mu b U (1 + qb + q^2 b^2/9): verified.
- Ambient-flow force -2 pi mu q^2 A V = 6 pi mu b V (1 + qb + q^2b^2/3): verified.
- sqrt(r) K_{n-1/2}(qr) = sqrt(2q/pi) r k_{n-1}(qr) and the radial ODE f'' = (n(n-1)/r^2 + q^2) f: verified.
- Locked-shell added mass 1 + 2(1-a^3)/phi and the 1/phi vs phi difference: verified.
- Numerical limits (validation table): Stokes, Basset, Neale, Stimson–Jeffery, potential flow; reciprocity 1e-8.
Dimensional consistency of all numbered equations checked by hand: no error found. (m) Eq. (3.5) mixes r and r_k.

## 4. Reverse outline (core sections) — jumps
- Sec. 2 opens well but the assumptions paragraph (5 assumptions) is one 200-word block (M): split by idea.
- Sec. 3.1 repeats the porous paper's derivation order (curl, factorisation, Gegenbauer, four radial functions) (M,
  author request): recast around the decomposition u = grad(Phi) + u_v (potential + vortical parts), which explains
  the added-mass physics and gives the exterior solution directly; spherical Bessel functions.
- Sec. 4: the far-field result is buried after the energy discussion (M): move to its own subsection and announce it
  in the section opening; the limits paragraph is a list (m).
- Sec. 6.1–6.2: crossover discussion split across two figures (m): group as "history to added mass".

## 5. Claim–evidence map
All abstract/results numbers re-checked against data in Stage 5. Issues: (M) abstract "Z_12 = Z_21 to 1e-8" — table
shows 1e-8 to 1e-12, fine; (m) "tenfold" -> "ninefold" near contact (results say nine); (m) "absorption only for rigid
pairs at Wo > 18" holds for s = 0.95 only — state the separation.

## 6. Referencing
- 10 figures referenced only after the float (lint) (M): move floats after the first citing paragraph.
- 26 labels never referenced (m): unnumber unreferenced displays; drop unused section labels.
- Mixed \ref/\cref (m): all \cref.
- Reference [2] (Volpe et al. roadmap) has ~40 authors (author request): replace by the classic two-author review of
  optical trapping by Neuman and Block (Rev. Sci. Instrum. 2004, doi 10.1063/1.1785844), to be confirmed by search.
- Bibliography style: local copy of unsrtnat.bst with ISSN and URL removed (author request).

## 7. Language and house style
- 39 sentences > 50 words (lint), many in Secs. 2, 4, 6 (M): split.
- One citation used as subject (problem_formulation.tex:124) (m).
- Short paragraph problem_formulation.tex:100 (m).
- No theorem-like environments, no bold/italic, acronyms defined (AFM).

## 8. Restructuring plan (7 main sections + 2 appendices)
| v0 | new |
|---|---|
| 1 Introduction | 1 Introduction (guide points; contributions/organisation updated) |
| 2 Physical Model and Problem Formulation (2.1–2.3) | 2 Oscillating soft particles: configuration and time-harmonic equations — 2.1 Configuration and modelling assumptions; 2.2 Momentum balance in the fluid and in the oscillating shells; 2.3 Conditions on the core and at the porous surface; 2.4 Parameters and the impedance of the pair |
| 3 Solution by Two-Frame Boundary Collocation (3.1–3.2) | 3 Potential–vortical multipole representation — 3.1 Potential and vortical parts of the disturbance; 3.2 Least-squares collocation in two frames |
| 4 Exact Force Theorems, Impedance and Limits | 4 Force on the solid phase, reciprocity and the dipole law — 4.1 Force on the core and matrix; 4.2 Reciprocity and exchange of energy; 4.3 Far-field dipole law and limiting regimes |
| 5 Validation and Convergence | 5 Accuracy of the multipole solution |
| 6 Results (6.1–6.4) | 6 How frequency reshapes the interaction — 6.1 Single particle: from history force to entrained pore fluid; 6.2 Pair coupling: screening, sign change of the mutual added mass; 6.3 Phase lag and energy exchange; 6.4 Role of the shell, the hydrophobic core and the stress jump; 6.5 Flow structure and range of validity |
| 7 Conclusions | 7 Concluding remarks |
| App. A–F (6) | App. A Mode functions, special functions and rotation (old A+B); App. B Force, reciprocity, isolated particle and potential-flow check (old C+D+E+F) |

## 9. Candidate physical insights (for \finding, Pass 4)
1. Far-field dipole law Z_12 = 2 pi i omega rho D_1 D_2/d^3 and Wo_c = sqrt3 (rigid) — exact; supported by classical
   point-dipole added mass (Lamb's Hydrodynamics / Milne-Thomson) and Stokes' oscillating sphere.
2. Galilean-invariant stress jump is required by reciprocity — supported by the Lorentz reciprocal theorem
   (Happel & Brenner) and Ochoa-Tapia & Whitaker's derivation from excess drag.
3. Permeable shells suppress the added-mass coupling (ninefold near contact; absent for chi-hat < 6.5).
4. Slip affects the mutual coupling twice as much as the self drag, increasingly with frequency.
5. Energy exchange by Im Z_12; phase of least power 0 -> pi/2.
Checks: all converged (Sec. 5), limits verified; references to search in Pass 4.

## 10. Mathematical sufficiency
- The ambient-flow force on a soft particle (-2 pi mu q^2 D V) is "confirmed numerically" only (M): add an argument —
  it follows from the reciprocal theorem applied to the isolated particle and the ambient potential flow; give the
  derivation in App. B, or state clearly it is verified numerically (to 1e-5) and exact for rigid spheres.
- Existence/uniqueness: energy argument for beta >= 0 stated only for steady case in porous paper; add one sentence
  (dissipation Re Z positive definite verified for all cases).
- Truncation: convergence documented (Fig. convergence).

## 11. Figure review
See notes/figure_review.md: all figures valid (some after fixes in Stage 5). Quality: good. Schematic: complies with
§5 (no BCs), but the author asks for a new view: proposed — shaded 3-D-looking spheres with a cut-away quarter that
shows the core inside the porous shell (fibre texture), oscillation arrows along z with phase, the penetration depth
delta_v as a dashed halo, a magnified inset of the shell surface (matrix fibres, pore fluid, labels epsilon_k,
kappa_k), and d, g; then render and check that nothing overlaps.

## 12. Layout
No overfull boxes (Stage 5). Margins to be reduced to 0.7 in (author request); recheck layout and floats after.

## 13. Errors to fix in equations/data/figures
None found beyond those fixed in Stage 5 (rigid near-contact cut-offs).

## 14. Questions for the author
- Affiliations: as in the porous draft (El Sayed, Mahrous, Ahmed: AASTMT; Aamer: Alexandria University), corresponding
  author Samar A. Mahrous? (Assumed yes unless told otherwise.)
