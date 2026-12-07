# First-draft audit (Pass 1, no edits) — 2026-12-07

Snapshot: `versions/v0/`. Baseline build: REPRODUCED. Per the author's instruction, no existing result is recomputed
in this pass. The checks below reuse the 14 solver tests, the Stage-4 sympy derivations (`notes/checks/`) and
`notes/figure_review.md`.

Severity: **C** = critical (wrong or undefined), **M** = major (breaks the flow), **m** = minor (wording).

## 1. Notation

| Symbol | Meaning | Units | Defined | Issue |
|---|---|---|---|---|
| μ | fluid viscosity | Pa s | problem_formulation:36 | **C** μ is also used for cos θ in appendix.tex:62–110 (two meanings). Proposed fix: write ξ = cos θ |
| σ_e, σ_p vs σ, σ_rr, σ_rθ | thermal wavenumbers vs stress tensor | – | pf:156 / pf:199 | **M** two meanings of σ. Proposed fix: stress tensor becomes τ (τ_rr, τ_rθ) |
| P vs P_n | inertia group 1/(εηPr) vs Legendre polynomial | – | pf:77 / pf:165 | **M** two meanings of P. Proposed fix: rename the group Π |
| F_n vs F_z | flow coefficient vs force | – | an:87 / pf:198 | **M** two meanings of F. Proposed fix: rename the coefficient G_n |
| φ vs φ_n | azimuth vs velocity potential | – | pf:17 / an:98 | **M** two meanings of φ. Proposed fix: write the potential as Φ_n |
| a_r, a_t | traction amplitudes | – | app:78 | m: they clash visually with the radius a. Proposed fix: b_r, b_t |
| Im | imaginary part | – | used at an:22 | m: not defined (Re is). Define it at first use |
| α (bare) | in "k/√α" (effusivity) | – | an:53 | m: undefined generic symbol. Write k_p/√α_p and k_e/√α_e |
| e (Euler's number), \ii | – | – | pf:148 | m: e is not defined; \ii is defined |
| k_n vs k_p, k_e, k_B, index k | Bessel function, conductivities, Boltzmann constant, index | – | – | m: distinguishable by subscript. Keep, and say "modified spherical Bessel function k_n" at each first use |
| x | integration variable (q_n) vs position components x_i | – | pf:168 / pf:222 | m: acceptable; could switch to ξ, which also fixes the μ clash |
| Γ, c_n | – | – | Table I (pf:121) before the text definition | m: a table float precedes the text; the text defines both |

Every other symbol is defined at first use: r, θ, t, H, q̄, β, ω, K, ε, ρ, η, μ̃, k_e, α_e, μ_T, ν, U, T_∞, U_ref, λ, Ω_T, κ, γ, Pr, m*, M, δ_T, Θ, σ_e, σ_p, q_n, p, σ, dA, S_ij, δ_ij, j_n, h_n, Λ, B_n, ψ, Q_n, D_n, E_n, F_n, k_n, i_n, N.

## 2. Physical terms

- Drift and dither: pf (flow section). OK.
- Thermo-osmotic slip: pf:40. OK.
- Womersley numbers and penetration depths: pf:83. OK.
- Stresslet: pf:220. OK.
- **M** Puller and pusher are defined only by sign (S U > 0). Add the physical meaning: a puller draws fluid in along its axis of motion and expels it at the sides; a pusher does the opposite.
- **m** Added mass and Basset history force (an:118) are named but not explained physically. Add half a clause each.
- Thermal effusivity: an:52. OK, but uses a bare α (see notation).
- "Mechanical factor" and "thermal factor": an:176. OK.

## 3. Equation checks (no recomputation)

- **Dimensions:** consistent in every numbered equation of the dimensionless system. The scales are stated at pf:70; the coefficient of particle inertia was re-checked by hand, (4π/3)ωa²ρ_p/μ̃ = (4π/3)m*εM².
- **Already verified independently:**
  - force (traction quadrature: tests);
  - stresslet closed form (sympy plus quadrature: test);
  - E_n and G_n (sympy);
  - thermal flux jump (mpmath test);
  - high-frequency limits of U_ω and S_ω/S_s (test);
  - Brinkman drag (Brinkman 1949), Landau oscillating sphere, Anderson drift, Nganguia–Pak speed, Stokes stresslet 8πc₂ (all tests).
- **Not verified:** the term-by-term comparison with El-Sapa et al.'s rigid limit (TODO remains, author).
- **M** Modelling point a referee will raise: the slip is imposed on the superficial (Darcy–Brinkman) velocity, whereas thermo-osmosis acts on the pore fluid. These differ by a factor ε. State it as an assumption: an error of order 1−ε, small for hydrogels with ε ≈ 0.95–0.99; this is the convention of Nganguia and Pak.
- **M** Well-posedness is not argued. Add one sentence: an energy identity for the harmonic problem, ∫(|∇v|² + Γ²|v|²) = boundary terms, gives uniqueness, because its real part (λ²) and imaginary part (M²) are both nonnegative.

## 4. Reverse outline (one line per paragraph)

**Formulation:**
1. Question: which effects to keep, and the observables.
2. Geometry and cap flux.
3. Modulation and pulse trains.
4. Brinkman medium and slip.
5. Six assumptions with estimates.
6. Scales and groups.
7. Thermal BVP.
8. Harmonic split and Helmholtz form.
9. Cap Legendre content.
10. Flow equations and boundary conditions.
11. Newton's law.
12. Harmonic split of the flow.
13. Stresslet and medium temperature.
14. Why the problem is hard.

- **m** Paragraph 3 (pulse trains) interrupts the geometry. Move it to the end of paragraph 2.

**Analysis:**
1. Triangular coupling.
2. Thermal series.
3. Admittances, steady and high-frequency limits.
4. Numerics and slip modes.
5. Stream function and modes.
6. Coefficients and pressure.
7. Far field.
8. Force.
9. Stresslet.
10. Drift.
11. Dither.
12. Stresslet ratio and limit.
13. Heating.
14. Truncation.

- **M** Paragraph 4 mixes numerics with the slip result. Split them, and move the numerics sentence next to the appendix pointer.

**Results:**
- A: setup, Table II, validation and convergence.
- B: drift, then dither (λ), inertia, material.
- C: stresslet (silica), material and map, reach and streamlines, heating, limits.

- **M** Section C carries five topics plus the limitations. The story is clearer if the medium (C) and the limitations get their own sections (see §8).

## 5. Claim–evidence map

| Claim | Evidence | Status |
|---|---|---|
| Particle never reverses | DitherMax over 4 materials and λ ≤ 30 (numerical) | **M** In results:96 it is stated as if general ("each only attenuates"). Calibrate to "in every case computed", or prove the bound |
| Stirring outlives swimming | Figs 4, 7; Eq. Sratio, Eq. Sinf | supported |
| Amplification for κ ≳ 6, suppressed by λ | Figs 8, 9; Eq. Sinf | supported; the threshold depends on the γ = 2.6κ assumption, so say so in the abstract and conclusion |
| Heating confined within δ_T | Figs 10, 13; Eq. analysis:197 | supported |
| Peak temperature excess ≤ 1+β | numerical only | worded as "in every case computed". OK |
| Drift decreases with λ | Eq. Us (monotone, shown analytically) | supported |
| Abstract: "inertia filters the dither above Ω_T ≈ 3.5" | Fig. 4 | supported |

## 6. Referencing

- **Unreferenced labels (22):**
  - Section labels: harmless.
  - Equations never cited: eq:fdef, eq:groups, eq:Mdef, eq:thermal, eq:sigma, eq:hpoly, eq:kn, eq:srr, eq:srt, eq:Fstep, eq:Fstep2, eq:Sstep.
  - Fix: cite those used later (groups, thermal, sigma, Mdef, hpoly, srr/srt, Fstep, Sstep); unnumber the rest (fdef, kn, Fstep2).
- **Figures:** each is cited before its float, in order, and discussed. **m** Captions 4–8 restate fixed parameters in part only; make each self-contained (κ, γ, m*ε, Π).
- **Citations:** author-named throughout. OK.

## 7. Language and house style

- **Lint clean:** no banned phrases, no bold or italic, no environments, no announcing openers.
- **M** 30 sentences exceed 50 words; about half are prose (the rest are tables or captions). Split the prose ones. Mean sentence length is 35.6 words; target about 25–30.
- **m** Some textbook phrasing to tighten: "this is what allows", "The answers depend on how…".
- **m** Fold Introduction subsection 3 (136 words) into a fuller bullet list. Guide points only, so this is low priority.
- **Bridging words:** none flagged. "Legendre orthogonality" is used with its integrals shown in the appendix. OK.

## 8. Restructuring plan: 5 → 7 main sections

| Old | New |
|---|---|
| 1 Introduction (3 subsections) | 1 Introduction (guide points, unchanged structure; organisation bullet updated) |
| 2 Problem formulation (A, B, C) | 2 Problem formulation: a cap-heated Janus sphere in an unsteady gel (same A, B, C) |
| 3 Analysis (A, B, C) | 3 Exact solution: thermal waves, screened modes and closed forms (same A, B, C, plus a well-posedness sentence) |
| 4.A Parameters, validation, convergence; 4.B Drift and dither | 4 Motion of the particle: drift and dither (A parameters and validation; B drift; C dither, inertia and material) |
| 4.C Stirring and heating (first part) | 5 Action on the medium: stirring and heating (A stresslet vs frequency and material, regime map; B reach of the stirring and streamlines; C heating) |
| 4.C last paragraph (limits) plus a new synthesis | 6 Discussion: what modulation can and cannot do, and the limits of the model (no subsections) |
| 5 Conclusions | 7 Conclusions (bullets kept) |
| Appendix A (A.1 coefficients, A.2 traction, force, stresslet, convergence) | Unchanged: one appendix, long mathematics only |

## 9. Candidate physical insights (proposed \finding, references to be confirmed with addref)

1. **Stirring outlives swimming.** The force-free stresslet mode is not filtered by particle inertia, and the thinning viscous layer compensates the thermal decay, so S_ω/S_s tends to a finite real constant.
   - Evidence: Eq. Sinf (test), Figs 4 and 7.
   - Not an artefact: closed form, and the asymptote test passes.
   - Support: Stokes-layer scaling of the oscillating sphere (Landau–Lifshitz, or Stokes 1851, DOI to be searched); unsteady squirmer (Wang and Ardekani 2012, in the bibliography).
2. **High-frequency thermal response is set by the effusivity ratio,** not the conductivity ratio.
   - Evidence: Eq. cnhigh (test).
   - Support: the classical contact-temperature result (Carslaw and Jaeger; search for a DOI or OpenAlex ID).
3. **Fluid-inertia-driven puller–pusher alternation for conducting particles,** suppressed by Brinkman screening.
   - Evidence: Figs 8 and 9, criterion √Π(2κ+3) > 3(1+κ/√γ).
   - Support: puller and pusher hydrodynamics (Lauga and Powers 2009, 10.1088/0034-4885/72/9/096601; Ishikawa et al. 2006, 10.1017/S0022112006002631).
4. **The particle never reverses** (dither ≤ drift).
   - Numerical over the explored space. Keep as a calibrated statement, without blue highlighting unless proved.

## 10. Mathematical sufficiency

- Missing: the well-posedness sentence (§3), the superficial-velocity slip assumption (§3), and the order of neglected terms in Eq. cnhigh. That order is given (relative 1/Ω_T); add it to Eqs. Uwhigh and Sinf, as relative O(λ/M, 1/M).
- Everything else can be reproduced. The derivations are in Appendix A with every step.

## 11. Figures

- Physics: `notes/figure_review.md` gives every figure a verdict of valid (after the Stage-4 correction of Π).
- Quality items:
  - (m) Streamline caption: say that dashed lines are ψ < 0.
  - (m) Fig. 4 and Fig. 7 legends use "λ = 0, 2, 6, 30"; the text earlier mentioned a different set. Check consistency in the rewrite.
- No figure needs regenerating. Per your instruction, figures stay as they are.

## 12. Layout

- No overfull boxes; 21 pages rendered and inspected in Stage 4.
- One `subequations` block (the thermal BVP) is a single system, so it is justified.

## 13. Corrections to equations, data or figures

- None needed. The symbol renames (P→Π, F_n→G_n, σ→τ for stress, μ→ξ for cos θ, φ_n→Φ_n) are notation only; they do not change the code or the numbers.

## 14. Questions for the author

1. Do you approve 7 sections (§8), or do you prefer to keep Results as one section?
2. Do you approve the renames: Π for the inertia group, G_n, τ for stress, ξ = cos θ, Φ_n?
3. Do you approve blue \finding highlighting of insights 1–3, with references added via addref?
