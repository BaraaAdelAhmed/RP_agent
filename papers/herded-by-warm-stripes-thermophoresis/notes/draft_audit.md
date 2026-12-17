# Draft-1 audit: Thermophoretic trapping of a spherical aerosol above a micro-heater array

Snapshot: `versions/v1/`. The build reported REPRODUCED immediately before this audit, and nothing has changed since.
Tools run: `rp.py symbols`, `lint`, `check`, `layout`, `curves`, `render`.
The formula checks are in `notes/checks/check_formulae.py`; every check passes.
Severity: C = critical (wrong or undefined), M = major (breaks the reader's flow), m = minor (wording).

The author's request for this pass: add tables and figures so that every behaviour is shown, and choose parameter values so that every curve is visible. Section 13 below gives the plan for this.

## 1. Notation

| Symbol | Meaning | Units | Defined | Used | Issue |
|---|---|---|---|---|---|
| a | particle radius | m | formulation:9 | all | also appears in a_{lm} (particle temperature coefficients), analysis:31 and appendix:11 (M) |
| m | (i) settling mobility m(H; λ); (ii) azimuthal order | – | (i) formulation:118, (ii) analysis:16 | (i) formulation, trap, results; (ii) analysis, appendix | C: two meanings, which meet in analysis:77 and analysis:90 (the algorithm sets "f_x, f_z, f_Ω and m" inside loops over m = 0, 1) |
| M^{(m)}_{ln}; M | image matrix; diag(1, 1, −1) in the Blake tensor | – | analysis:23; appendix:66 | | M: one letter for two objects; it would collide with M if the settling mobility is renamed |
| μ | (i) dynamic viscosity; (ii) argument of P_l^m | Pa s | formulation:9; analysis:19 | | M |
| F | Brock factor; F_z the scaled weight in eq:uz; F the hydrodynamic force (bold) | – | formulation:76; analysis:72 | | M: F_z (weight) beside F (Brock factor) in the same section |
| k | wavenumber; also "k ≈ 150 W/(m K)" for silicon | 1/m | formulation:14; formulation:30 | | m |
| ℓ subscript | X_ℓ = landing phase; G_ℓ = levitation limit; ℓ = mean free path | – | trap:53; trap:82 | | m: one subscript with two meanings |
| J | Jacobian of eq:dynamics | – | used first at trap:72 | results | m: the symbol is never named in words |
| Ω | angular velocity (bold in the text, not bold in the Fig. 1 caption) | 1/s | formulation:14 | | m |
| c_m, c_1, c_2, c_j | quadrature constants; traction constants; ring amplitudes | – | appendix:34, 77, 90 | | m |
| s | dummy variable in eq:first_integral | – | trap:60 | | ok |
| U_ref, V_a, H, Z, X, τ, G, κ, Kn, λ, C̃_t, β, F, f_x, f_z, f_Ω, Z_c, Z*, G_c, G_ℓ, Z_e, Z_min, I, Ψ | – | – | defined before use | | ok (`rp.py symbols`) |

Every other token in the `rp.py symbols` list is defined at its first appearance. I checked them one by one.

## 2. Physical terms

Thermal creep (formulation:89), thermal stress slip (formulation:99), Navier slip (formulation:99), Brock factor (formulation:79), creep cell (trap:9), focus and node (trap:75 and trap:80), levitation limit (trap:82), first integral (trap:58), and the reflection ratio (analysis:31). Each is defined physically at first use.

"Accommodation" (formulation:99, results:58) is used but never explained: β = C_sw/C_s is a ratio of creep coefficients (m).

## 3. Equation checks

- Dimensions: eq:uref, eq:brock, eq:wall_creep, eq:slip, eq:balance and eq:settling are consistent. The scaling (a, A, V_a) is the same in Sections 2, 4 and the appendices.
- Verified symbolically (`notes/checks/check_formulae.py`):
  - the creep cell is biharmonic, with u = βU_ref cos kx and w = 0 on the wall;
  - df_z^pt/dZ = f_x^pt, and Ψ generates eq:dynamics;
  - Z_c = 1 − F/β, G_c^pt = βe^{F/β−1} and det = β²e^{−2Z_c};
  - the trace formula eq:trace and the determinant at the focus;
  - at the hot line the Jacobian is diagonal, with eigenvalues −f_x and m(f_z/m)′;
  - R_l from the jump and flux conditions, and 1 + R_1;
  - the Brock factor eq:brock from the l = 1 slip;
  - the l = 1 stress-slip coefficient −3R_1.
- Limits: Brenner (normal drag), Faxén (parallel drag and the creep cell), Keh and Chang (normal thermophoresis), isolated Brock and Hankel-solver agreement. These are recovered in `tests/` and Fig. V1.
- trap:80, M. The text says that for a point particle the hot-line equilibrium "lies above the trap". That is incomplete: f_z^pt rises from F at the wall to G_c^pt at Z_c. For F < G < G_c^pt there are two hot-line saddles, one below and one above the trap. Only the one above remains for G < F. Fix: one sentence.
- trap:85, M. The text says that above G_c the node "descends toward the wall as G grows". That is true only when f_z/m is monotone. For silica f_z/m is not monotone, so the hot line carries a stable node and an unstable equilibrium, which merge at G_ℓ. The proposed bifurcation figure (N2) shows this; the text will say it.

## 4. Reverse outline

Problem formulation:
1. The question, and why the wall carries all finite-size effects.
2. The configuration, wall temperature, harmonics, and the y-symmetry of the motion.
3. Scales, U_ref and the dimensionless groups.
4. The assumptions, each with its justification (Table 1).
5. Laplace's equation, jump and flux conditions, T_∞ and its gradient.
6. The isolated velocity (Brock with stress slip), exact for any ka; why the wall breaks this.
7. Stokes equations, wall creep, slip condition, coefficients and linearity in β.
8. Force and torque balance.
9. Phase structure, mobility functions, U_s and m.
10. Dynamics, and why the problem is hard.

Trap section: opening → creep cell → point Hamiltonian → Z_c, centre and orbit time → gravity and G_c^pt, landing phase → first integral → focus and trace → hot-line equilibrium and G_ℓ.

Analysis: opening → imposed-field expansion → images and the thermal system → slip quantities → splitting of the flow and the disturbance slip → reciprocal theorem → three auxiliary problems, U_z, U_x, Ω → Blake rings → algorithm and cost → convergence table → tests.

Results:
- 5.1: questions, parameters (Table 2), validation (Fig. V1) and error budget.
- 5.2: P1 and P2, P3, P4, P8.
- 5.3: P5, P6, P7, T1, D1, S1, limitations.

Jumps:
- results:56, M. The rotation discussion and the P4 discussion share a figure position. P4 is discussed after its float; check the order after the restructuring.
- The settling mobility m enters every trap criterion but is never plotted, so the reader must take on trust that it increases with height and that f_z/m decreases near the wall. Both statements carry the main findings (attracting focus, levitation). M; fixed by the new figure N1.
- Table 1 lists the trap height at the point level only. There is no table of exact trap properties against material and Kn, and the text quotes them one by one. M; fixed by the new table T4.

## 5. Claim–evidence map

| Claim | Location | Evidence | Status |
|---|---|---|---|
| orbits closed at any size without gravity | abstract, trap:63, results | eq:first_integral, T1(b), FirstIntegralDrift | ok |
| focus attracting for all materials computed | abstract, results:95 | P6, TraceMax*, eq:trace | ok |
| levitation above hot lines up to G_ℓ; impossible for a point | abstract, trap:80, results:104 | eq:hot_line, P7(b), T1(d), D1(b) | ok (statement on point hot-line saddles needs completing, §3) |
| A_c values for 1 µm particles | abstract | S1, Acrit* | ok |
| arrays sort by size and conductivity | abstract, results:122 and 131 | D1 (conductivity), S1 (size) | ok, but the size sorting rests on S1 alone; table T5 adds A_c against period |
| the higher harmonic perturbs the trap weakly | results:140 | argument only | m: phrase as an estimate (e^{−2kz} factor), no number claimed |
| a finite-conductance wall mainly lowers A | results:140 | argument only | m: keep as a limitation, worded as expectation |
| f_Ω reverses for κ = 0.5 below a gap of about 0.05a | results:56 | P3 | ok |

## 6. Referencing

Labels never referenced (lint):
- eq:uref, eq:settling, eq:creep_psi and eq:laplace_integral: cite them where they are used.
- Appendix equations (eq:app_harmonic, eq:app_combined, eq:app_integral, eq:app_r1, eq:app_uiso, eq:blake, eq:ring_force, eq:quadrature): cite them in the appendix text, since appendix equations stay numbered.
- Section labels: no action needed.

Figures:
- Every figure is cited before its float, except that P4 sits after the P3 discussion (see §4).
- Captions are self-contained.
- Axes all carry symbols. Dimensional axes (S1) carry units.

## 7. Language and house style

- Long sentences (>50 words): 21. The ones in prose will be split: formulation:4, 14, 28, 30, 72, 79 and 94; trap:4 and 9; analysis:21, 67, 77, 79 and 111; appendix:80 and 90; results:4 and 95. Table rows flagged by the scanner are not sentences.
- No banned phrases, bold, italic, titled paragraphs, theorem-like environments, or mixed citation styles.
- Bridging word: formulation:108 "by linearity". The justification is given in the same sentence (the uniqueness of Stokes flows), so it stays.
- Acronyms: PSL is spelled out in Table 1 and the Introduction. MEMS and DSMC are fixed.
- `aisigns`: only rule-of-three candidates remain, and all are real lists.

## 8. Restructuring plan

The paper already has 6 main sections and 2 appendices. The structure stays; only content moves.

| Old | New |
|---|---|
| 1 Introduction (guide points) | unchanged; bullets updated to the new figures and tables |
| 2 Problem formulation (2.1–2.3) | unchanged; Table 1 unchanged |
| 3 Wall creep cells and the point-particle trap (3.1–3.3) | unchanged; trap:80 and trap:85 completed (§3) |
| 4 Exact solution (4.1–4.3) | unchanged; the test paragraph cites recorded numbers (§10); new benchmark table T6 placed here |
| 5 Results (5.1 validation, 5.2 mobility, 5.3 trapping) | 5.1 unchanged; 5.2 gains N1 (settling mobility and f_z/m) and the deviation panels of P1, P2 and P4; 5.3 gains N2 (bifurcation), T4 (trap properties) and T5 (design amplitudes) |
| 6 Conclusions | unchanged (guide bullets) |
| App. A thermal problem; App. B flow problem | both kept (long mathematics on one topic each). The ρ_s discussion in App. B is method detail and stays. |

## 9. Candidate physical insights (Pass 4, `\finding`)

1. The point-particle trap sits exactly at the maximum of the normal mobility (f_z^pt′ = f_x^pt = 0 at Z_c). The sign of the focus is therefore decided by the height dependence of the wall hindrance of settling, which makes the focus attracting for every material and size. Evidence: eq:trace, P6, N1. Not an artefact: the sign holds over all ka and all four κ, and the convergence and the trace are computed from splines of converged tables. Reference: Brenner (1961) for the hindrance.
2. Hot-line levitation. A force-free phoretic particle is slowed by the wall less than a particle driven by a force, so f_z/m increases toward the wall. Evidence: N1, P7(b), T1(d), D1(b). Reference: Keh and Chang (2006) against Brenner (1961). A classical reference for weaker wall hindrance of phoretic motion will be searched for, for example Keh and Anderson (1985) for electrophoresis.
3. The landing side follows the sign of F. With thermal stress slip, conductors land on the hot stripes. Evidence: D1. Reference: Chang and Keh (2012) for F < 0.
4. The closure of the orbits for any size follows from reversibility. Reference to be searched: reversible dynamical systems (Roberts and Quispel 1992).
5. The trap rises with size because the wall weakens the thermophoretic drift more than the creep advection. Evidence: P1, P5.

## 10. Mathematical sufficiency and reproducibility

- analysis:111 and appendix:80 and 90 type test results that no script records: 10⁻⁸, 2×10⁻⁶, 10⁻⁴, 10⁻⁶, 2×10⁻⁵ and 10⁻⁹. M (standards §7). Plan: a pipeline script `code/solver_checks.py` computes and records each one (thermal BC residual, Brenner agreement, resistance symmetry, traction against force, linearity in β, direct against reciprocal). The text then uses `\val` macros.
- The well-posedness and convergence of the least-squares ring method is shown empirically (Table 3, Brenner agreement). The text says so; this is adequate.
- Neglected terms are given with their order (kℓ, Pe, Ra, Re_p in Table 1).

## 11. Figure review (full entries in `notes/figure_review.md`)

Every figure is physically valid. The quality items are listed here together with the visibility problems the author asked about.

| Figure | Problem | Plan |
|---|---|---|
| P1, P2 | ka = 0.05 and 0.2 lie on the point curve over most of the range (a physical point limit), but small differences cannot be read | add a panel (b): f − f^pt against the gap (h − a)/a on a log axis, where each ka is separate |
| P3, P5, P6, P7 | silica (κ = 53) and alumina (κ = 1000) coincide (both have F ≈ 0) | change the κ family to 0.5, 2, 5.7, 53 (point trap heights 0.21, 0.54, 0.78, 0.99, evenly spread). Alumina moves to tables T4 and T5 and stays in D1, where its F < 0 matters. Needs new tables for κ = 2 (about 1500 cheap tasks; the auxiliary cache is reused). |
| P4 | exact and point curves overlap (agreement within 0.015) | add a panel (b): exact − point against κ for each β |
| T1 | panel label "(c)" touches the tick "3.0" | move the panel labels outside the axes |
| P5 | the legend touches the κ = 0.5 curve | move the legend above the axes |
| D1(b) | hot fractions of κ = 0.5 and PSL are both zero | physics; keep, distinct markers (justified) |
| Fig. 1 | no boundary conditions or equations | ok |

## 12. Layout

No overfull boxes or oversized floats (`rp.py layout`). All 27 pages were rendered and the floats sit within a page of their first citation.

## 13. New figures and tables (author's request): every behaviour shown

New figures (all from the existing solver; parameter values chosen with `rp.py curves` so that no two curves coincide):

- N1, mechanism of the focus sign and of levitation.
  - (a) Settling mobility m against the gap (h − a)/a for Kn = 0.01, 0.03, 0.1, with the no-slip Brenner curve.
  - (b) f_z/m against the gap at the design size for κ = 0.5, 2, 5.7, 53, with the trap height Z* of each marked. G_c and G_ℓ can be read off directly.
- N2, bifurcation diagram: equilibrium heights against G/G_c.
  - The focus height Z*, which exists for G < G_c.
  - The hot-line equilibria Z_e(G): stable node solid, saddle dashed.
  - Two panels, PSL (monotone f_z/m) and silica (non-monotone: a fold and two hot-line branches).
  - This makes the levitation regime and its end at G_ℓ visible.
- N3: the deviation panels for P1, P2 and P4 (above).
- κ-family change for P3, P5, P6 and P7 (above).

New tables (every number a `\val` macro from a pipeline script):

- T4, trap properties at the design size (ka = 0.157).
  - Rows: κ = 0.5, 2, 5.7 (PSL), 53 (silica), 1000 (alumina) at Kn = 0.03, plus PSL and silica at Kn = 0.01 and 0.1.
  - Columns: F, Z_c^pt, Z*, G_c^pt, G_c, G_ℓ, the focus rate at G = 0.2, and the orbit-frequency ratio √det J / ω^pt.
- T5, design amplitudes. A_c (K) for PSL and silica, for heater periods of 50, 100 and 200 µm and radii of 1, 2.5 and 5 µm, with Kn = ℓ/a taken into account. This is the application table a reader designing an array needs.
- T6, benchmark mobility functions. f_x, f_z, f_Ω and m at H = 1.1, 1.5, 2, 3 and 5 for PSL, ka = 0.2, Kn = 0.03. These are reference values for anyone checking another method.

## 14. Proposed corrections to equations, data or figures

- No numerical error was found; all formula checks pass.
- Text corrections:
  - trap:80: the point-particle hot-line equilibria are two saddles (below and above the trap) for F < G < G_c^pt.
  - trap:85: the descent of the node is monotone only when f_z/m is monotone.

## 15. Questions for the author

1. Rename the settling mobility from m to M, so that m is only the azimuthal order. The image matrix then becomes Q^{(m)}_{ln}, the Blake sign matrix 𝒟, the particle coefficients d_{lm}, the Legendre argument ξ, and the scaled weight W. Agree?
2. Replace alumina by κ = 2 in the parametric figures P3 and P5–P7, so that all four curves are visible? Alumina stays in D1, T4 and T5.
3. The new material adds about 3 pages (2 figures, 3 tables, extra panels). Acceptable?
