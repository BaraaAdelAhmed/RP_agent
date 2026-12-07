# 1st-draft audit (Pass 1, 2026-12-07)

Snapshot: `versions/v0/`. Build: last `rp.py build` (same day, no change since) reported REPRODUCED; not rerun at the
author's request (token economy). Severity: C critical, M major, m minor.

## 1. Notation

| Symbol | Meaning | Units | Defined | Used |
|---|---|---|---|---|
| b | polar semi-axis (length scale) | m | formulation.tex:18 | all |
| ε, χ=1+ε | deformation, aspect ratio (equatorial/polar) | – | formulation.tex:18–19 | all |
| r, θ, φ, ζ=cosθ | spherical coordinates | – | formulation.tex:20–22 | all |
| r₀(ζ), G₂, G₄ | surface, Gegenbauer functions | – | formulation.tex:23–26 | all |
| μ, ρ, ν | gas viscosity, density, kinematic viscosity | Pa s, kg m⁻³, m² s⁻¹ | formulation.tex:34 | |
| μ̃, K | effective viscosity, permeability | Pa s, m² | formulation.tex:35 | |
| k_A, k_p, k* | medium/particle conductivity, ratio | W m⁻¹K⁻¹ | formulation.tex:36–39 | |
| T_m, T_p, T₀, E∞ | temperatures, mean temperature, gradient | K, K m⁻¹ | formulation.tex:16, 38, 52 | |
| ℓ, Kn | mean free path, Knudsen number | m, – | formulation.tex:43 | |
| U, U_c, U* | particle velocity, creep scale, dimensionless velocity | m s⁻¹ | formulation.tex:49, 52, eq:Ustar | |
| C_s, C_t, C_m, C_h and starred | slip coefficients | – | formulation.tex:52, eq:slipcoeffs | |
| α | permeability parameter | – | eq:alpha | all |
| n, s, n_r, n_θ | normal, tangent | – | formulation.tex:99–110 | |
| q, p, ψ, E², Π, I | velocity, pressure, stream function, operator, stress | – | formulation.tex:119–152 | |
| F_z, V_p | axial force, particle volume | – | eq:force | |
| a_n, b_n, A_n, B_n, S_n, K_ν, P_n | modes | – | analysis.tex:27, 56; collocation.tex:17–22 | |
| Δ₁, Δ₃ | denominators | – | analysis.tex:35 | |
| M, R, R₁ | added mass, Brinkman resistance, layer coefficient | – | analysis.tex (sec:limits) | results, abstract |
| φ (varphi) | potential of the disturbance | – | analysis.tex:121, appendix | |
| N, M(=3N) | truncation, number of collocation points | – | collocation.tex:15, 34 | |
| F_U, F_T | forces of translation and slip problems | – | collocation.tex:40 | |

Problems:
- M (major): M means both the number of collocation points (collocation.tex:34, alg:colloc) and the added mass
  (analysis, results). Rename the collocation point count to N_c.
- A (minor): the appendix uses A for the far-field dipole strength while A_n are mode coefficients (A = A₂/2). Rename
  the dipole to D.
- T (minor): T is the transpose superscript and a generic scalar field in app:geometry. Use T for the generic field
  only and ⊤ for the transpose.
- e (minor): the exponential is typed as e (analysis.tex:62, results) while the macro \e exists. Use \e.
- x (minor): the argument of K_ν in the recurrence (collocation.tex:31) is undefined. Say "for any argument x > 0".
- R vs F_U (minor): R = −F_U is not stated. Link them in sec:limits.
- φ/varphi (minor): the azimuth φ and the potential φ (varphi) are close; φ is used once only. Keep both, define each clearly.
- Dimensional/dimensionless: consistent. "All quantities are dimensionless from here on" (formulation.tex:66) is
  followed by dimensional statements in Results (Table/Fig. 12), which are flagged there as dimensional. OK.

## 2. Physical terms
- thermal creep, temperature jump, frictional slip, thermal stress slip: named in formulation.tex:45, 147–158, but the
  physical meaning of the temperature jump (Knudsen-layer discontinuity) and of frictional slip is given only
  briefly (m). Add one clause each.
- Brinkman screening length (formulation.tex:61): defined physically ✓.
- added mass (analysis sec:limits): defined only as "4πa₁ − V_p". Add the physical meaning: the extra fluid
  inertia (or the fluid volume carried by the potential flow) of a body in potential flow (M).
- Brinkman layer (analysis Darcy paragraph): used without a definition. It is the viscous boundary layer of thickness 1/α (M).
- shape invariance: defined in sec:limits ✓.
- Darcy limit (analysis.tex): define it as α → ∞, where the screening length is small compared with the particle ✓ (exists, sec:flow).

## 3. Equation checks (notes/checks/draft1_checks.py, sphere_drag.py; tests/test_solver.py)
- eq:surface, eq:normal, r₀′ in app:geometry: sympy series agree exactly to O(ε²) ✓.
- eq:U0: α→0 limit (Brock with 1+2C_m*) ✓; both Darcy limits eq:Darcy ✓ (sympy).
- eq:U1hook: small-α −4α²/15, large-α −72/(5α), U₁/U₀ → −8/5 ✓ (sympy); the finite-difference collocation check is
  a test ✓.
- eq:addedmass reproduces the sphere result exactly (sympy). For spheroids it agrees with collocation to 2×10⁻⁷ (test).
- eq:Tcoef: a₁⁽¹⁾ = 6/5 for k* = 0, reproduced independently from Lamb's added mass (dipole (M+V)/4π) ✓. For
  k*=1, C_t*=0 all coefficients vanish ✓.
- eq:app-drag: sympy stress integration gives −(2π/3)(α²+9α+9) ✓ (sphere_drag.py).
- eq:force: verified against direct traction integration (test) ✓.
- Dimensional consistency: all equations are dimensionless after formulation.tex:66 ✓. One issue (M): the frictional
  slip is written with the stress Π scaled by μ̃, and the text says it is "evaluated with the effective viscosity".
  If the physical law is u_s = (C_m ℓ/μ)τ, then C_m* = C_m ℓ μ̃/(μ b), not C_m ℓ/b. Proposal: state the slip law in terms
  of the tangential rate of strain (u_s = C_m ℓ × shear rate), which gives C_m* = C_m ℓ/b exactly. Say that for
  a stress-based law the coefficient carries the factor μ̃/μ (= 1 for the high-porosity media considered).
- Sign convention of C_h: still TODO (author).

## 4. Reverse outline (core sections)
Formulation: (1) why shape, medium and thermal field must be posed together → (2) geometry, surface → (3) medium,
assumptions with justification → (4) scales and groups → (5) thermal problem → (6) flow, slip → (7) force-free
condition and force formula → (8) why the problem is hard. ✓ coherent.
Analysis: (1) expansion → (2) temperature modes and coefficients → (3) flow modes, force condition → (4) U₀, U₁ for
the creep-only particle → (5) limits → (6) Darcy exponents → (7) added-mass law and mechanism.
- Jump (M): the general U₁, U₂ "too lengthy" sentence sits between eq:U1hook and the limits, which interrupts the
  flow. Move it to the end of sec:pert-flow together with the construction paragraph from Appendix B.
- Jump (m): the U₁ asymptotes are given at the end of sec:limits, after the mechanism. Move them next to eq:U1hook.
Collocation: representation → scheme → algorithm → convergence → validation ✓.
Results: parameters → validation (Fig. 2) → coupling (Figs. 3, 4, 5, 10, 11) → conductivity/slip (Figs. 6–9) →
application (Fig. 12) → limitations ✓. Repetition (m): the mechanism of the added mass is explained in both
sec:limits and sec:coupling. Keep the derivation in the Analysis and only the consequence in the Results.

## 5. Claim–evidence map
| Claim | Evidence | Status |
|---|---|---|
| invariance broken, exact added-mass law | eq:addedmass, test, Fig. 4, AddedMassDev | ✓ |
| prolate faster, ratios 1.83/0.56, 1.41/0.72 at equal volume | quoted.py, Fig. 4 | ✓ |
| conducting particles most shape-selective | KinfRatio vs KzeroRatio (Fig. 6) | ✓ |
| expansion accurate where shape effect < 20 % | Fig. 11 (contours vs dashed line) | M: read off visually; soften to "below about 20 % in the cases computed" |
| expansion quantitative for 0.8 ≲ χ ≲ 1.25 at moderate α | Fig. 2, PertErr values | ✓ |
| default k*=10 "salt or metal-oxide particle in a polymer-fibre filter" | none | M: k*≈10 fits carbonaceous/organic particles; salts give k*~10² |
| elongated particles deposited preferentially in precipitators (finding) | Fig. 12 | m: an implication, mark it as expected, not shown |
| free-particle drag differs from fixed sphere | eq:app-drag, sympy | ✓ (the consequence for earlier papers is a TODO) |
| abstract draft "up to a factor of three" | 0.432/0.132 = 3.3 | ✓ |

## 6. Referencing
- Labels never referenced (14): section labels (fine), eq:slipcoeffs, eq:Ustar, eq:expansion, eq:Tcoef,
  eq:app-ops1, eq:app-F2. Reference eq:slipcoeffs, eq:Ustar and eq:Tcoef where they are used. Unnumber eq:expansion and
  eq:app-F2, or reference them.
- Equation references are 83, sometimes 3–4 in one sentence (analysis Darcy paragraph, collocation scheme) (m).
- Figures: all cited in order and discussed ✓. Captions self-contained ✓. Fig. 12 axes carry units ✓.

## 7. Language and house style
- Mean sentence length 36 words; 31 % of sentences over 40 words; 32 sentences over 50 words (lint list) (M).
  Split them to a mean of about 25–28 words.
- No banned phrases, bold/italic, theorem environments or "Ref. [n]" citations ✓.
- Bridging words: none remain unjustified ✓.
- Long \finding sentences (88–115 words) (M): shorten each finding to one claim.

## 8. Restructuring (6 main sections kept; target 6–7)
| Old | New |
|---|---|
| 1 Introduction (3 subsections, guide points) | unchanged (guide points) |
| 2 Problem formulation (3 subsections) | 2 Problem formulation — unchanged headings, slip-law definition clarified |
| 3 Second-order perturbation (3 subsections) | 3 Second-order perturbation solution and the breaking of shape invariance: 3.1 Temperature field; 3.2 Flow field, migration velocity and construction of the higher orders (absorbs the Appendix B construction paragraph and the U₁ asymptotes); 3.3 Limiting cases and the added-mass law |
| 4 Boundary collocation (2 subsections) | unchanged |
| 5 Results (3 subsections) | 5.1 Parameters, validation and benchmark values (absorbs Table B1 as a benchmark table); 5.2 Coupling of shape and permeability; 5.3 Conductivity, slip and fibrous filters (limitations paragraph stays at the end) |
| 6 Conclusions (guide points) | unchanged |
| App. A Surface operators, transfer, force formula | App. A (only appendix): long mathematics ✓ |
| App. B Construction + reference values (252 words, no equations) | removed: text → 3.2, table → 5.1 |

## 9. Candidate physical insights (references to find in Pass 4)
1. Brinkman screening breaks the clear-gas shape invariance; U* = 1 − α²M/R. Evidence: the derivation, a test at
   2×10⁻⁷, and Fig. 4. Not an artefact: holds at N=40 for every χ, α tested and is exact for the sphere. References:
   Lamb, Hydrodynamics (added mass of spheroids); Morrison (1970) for electrophoretic invariance; Brinkman (1949).
2. Free-particle Brinkman drag 6π(1+α+α²/9) versus the fixed-sphere value. Evidence: sympy. References: Brinkman
   (1949) and a standard fixed-sphere drag source (for example Neale, Epstein and Nader 1973), to be confirmed.
3. Conducting particles are the most shape-selective, and the permeability multiplies the selectivity (Fig. 6). Reference:
   Keh and Ou (2004) for the clear-gas shape effect of conducting spheroids.
4. Darcy-limit exponent changes from α⁻¹ to α⁻² with frictional slip (eq:Darcy). Not yet a \finding; propose one.
5. Prolate particles faster; most of the effect is due to shape and not to size (equal-volume comparison).

## 10. Mathematical sufficiency
- The solvability of the order-j systems ("each system is consistent") is asserted without an argument (M). Add: the
  matrix is that of the sphere problem, which is nonsingular for every α ≥ 0, k* ≥ 0; the force row fixes U^(j).
- Collocation convergence is shown by the table, and the limitation of the Rayleigh hypothesis is stated ✓.
- The order of the neglected terms O(ε³) is confirmed by Fig. 2(b) ✓.
- Perturbation transfer derivation: complete in app:geometry ✓.

## 11. Figures
`notes/figure_review.md` has a verdict for all 12 figures (all physically valid; C_h sign conditional). Quality: Fig. 2(a)
curves overlap by design (validation). Schematic has no boundary conditions or equations ✓. No regeneration needed.

## 12. Layout
No LaTeX here; the static `rp.py layout` estimate found no overflowing equations or tables. eq:Tcoef (two-row aligned
block) and eq:U0 are the widest; confirm on Overleaf (`main.log`).

## 13. Errors to fix in equations, data or figures
None found. The slip-law definition (item 3) is a wording clarification, not a change to the equations.

## 14. Questions for the author
1. Keep the boundary collocation as its own section (6 main sections), or merge it into the Analysis (5 sections)?
   Proposal: keep it.
2. Move Appendix B into the body (construction text → Sec. 3.2, benchmark table → Sec. 5.1), leaving one appendix?
3. Accept stating the frictional slip in terms of the rate of strain (so that C_m* = C_m ℓ/b holds exactly)?
4. Sign of C_h (Li & Keh 2017) remains for you to confirm.
