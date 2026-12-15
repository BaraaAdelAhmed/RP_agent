# First-draft audit — Mobilities of a slip sphere bisected by a permeable fluid–porous interface

Snapshot: `versions/v1/`. Build before any change: REPRODUCED (commit 5406607, `notes/build_report.md`).
Severity: **critical** = wrong or undefined; **major** = breaks the reader's flow or is ambiguous; **minor** = wording.
Line numbers refer to `versions/v1/sections/*.tex`.

## Summary of critical and major items

| # | Sev. | Where | Item |
|---|---|---|---|
| C1 | critical | problem_formulation.tex:4 | "Its upper half is opposed by viscous stresses alone, its lower half also by the Darcy friction": the geometry (line 9, Fig. 1) has the clear liquid in z < 0 (lower) and the porous medium in z > 0 (upper). The halves are swapped. |
| C2 | critical | problem_formulation.tex:79 | Positive definiteness is attributed to "the dissipation argument of Sec. insights", which is never written. The dissipation identity must be stated (and derived in a few lines) where it is used; it is also the basis of the budget of Fig. creative. |
| C3 | critical | symbols | Ω is both the angular velocity (Ω, Ω_y, Ω_z) and the two fluid regions Ω_C, Ω_P (pf:9). |
| C4 | critical | symbols | p is both the pressure and the corner exponent p(λ) (pf:66, app:80-92). |
| C5 | critical | symbols | ϱ is both the corner distance (pf:66, app) and the liquid density ϱ_f (pf:18). |
| C6 | critical | symbols | g is the grading exponent (an:66) and the rotation coefficients g_n, g_p (pf:83); g(κ) in app:24 is a third use. |
| C7 | critical | symbols | c is the coupling coefficient (pf:83), the ring strengths c_i (an:61) and the Hankel amplitudes c_1, c_2 (an:51). |
| C8 | critical | symbols | S is the sphere surface (pf:9) and the Bessel harmonic S = J_m cos mφ (an:24, app:9). |
| C9 | critical | symbols | f is the modal function f(z), f_1, f_2 (an:28-34), next to the coefficients f_n, f_p; \hat f_W means the traction jump in an:49 but the force amplitude in app:39 (opposite sign). |
| C10 | critical | symbols | R is the distance |x − x_0| (an:9) and R_C, R_P the radii of the ring hemispheres (an:64, Table 1). |
| C11 | critical | symbols | ς is the Brinkmanlet variable αR (an:13) and the decay direction ±1 (app:21). |
| C12 | critical | symbols | T is the torque, the temperature (pf:91) and, with subscripts, the modal traction amplitudes T_A, T_W, T_B. |
| C13 | critical | symbols | ρ_0 is the radius of a ring (an:17) and the reversal radius of the interface flow (results, Fig. creative legend). |
| M1 | major | symbols | M is the number of collocation points, M_f, M_t further counts, and M_p, M_n the mobilities. h is the complex step (an:54) and the horizontal index h (pf:55). μ in app:85-90 is the dimensionless wedge viscosity (1 or λ), not the dimensional μ. ψ, F, a_1..a_4 in app:80-82 collide with F (force) and with a (radius); a, b, \hat a in app:39-60 collide with a. k_n (modified spherical Bessel, pf:93) collides with the wavenumber k. |
| M2 | major | structure | 5 main sections (target 6–7); Results has 5 subsections (max 3). |
| M3 | major | analysis.tex:54 | "this identity is verified to a relative error below 1e-8 (Sec. validation)": Sec. validation does not report it; the identical-media limit (2e-12) is what is reported. |
| M4 | major | appendix.tex:92 | "the slow convergence observed for no-slip spheres with λ ≠ 1 in Table convergence": the slowest case in the table is F (β = 1, α = 10), which is limited by the Brinkman layer, not by the corner. The supportable statement is narrower (cases B and C drift in the fourth digit up to N_r = 24; A and D are converged at N_r = 12). |
| M5 | major | appendix B | Mostly prose (lint); the eight wedge conditions that define Δ(p; λ) are described in words, not written. Add them as equations; move the comparison with the free surface and the consequence for convergence to the body (already partly in Sec. 2.2). |
| M6 | major | analysis.tex:24 | d is defined twice in one sentence (distance to the evaluation point, then to the sphere surface). |
| M7 | major | appendix.tex:72-75 | Toroidal system: λ written outside T^P_B but inside T^C_B; make the two tractions uniform. |
| M8 | major | 32 sentences > 50 words | listed by lint; split those in the core sections (e.g. pf:23 69 words, pf:40 65, pf:66 68, pf:79 67, pf:93 69, an:49 73, an:83 83, an:93 73, res:9 61). |
| M9 | major | results | Typed parameter decimals in Results (0.01, 0.25, 0.125) are allowed, but the tidy merged table rows onto `\toprule`/`\midrule` lines; restore one row per line. |
| M10 | major | equations | `gathered`-like layouts in appendix (an aligned with only one alignment point per row is fine; check eq:app_gh and eq:app_pol_system rows are aligned at relation signs). |

## 1. Notation table (after the proposed renaming)

| Symbol | Meaning | Units | Defined | Used |
|---|---|---|---|---|
| a | sphere radius | m | pf:9 | scaling |
| μ, μ_e | liquid viscosity; effective viscosity of the pore liquid | Pa s | pf:9, caption Fig. 1 → move into text pf:23 | throughout |
| K | permeability of the matrix | m² | Fig. 1 caption, pf:23 | pf:33, 40, 64; validity |
| x = (x, y, z), e_x, e_y, e_z | Cartesian position and unit vectors, z into the porous medium | – | pf:9 | throughout |
| (r, θ, φ), (ρ, φ, z) | spherical and cylindrical coordinates | – | pf:9 | throughout |
| 𝒟_C, 𝒟_P (was Ω_C, Ω_P) | clear and porous fluid regions | – | pf:9 | eq:stokes, eq:brinkman |
| S, S_C, S_P, S_j | sphere surface and its hemispheres | – | pf:9 | throughout |
| U, Ω (vectors) ; U, Ω (scalars) | translational and angular velocity; characteristic speed | m/s, 1/s | pf:9, pf:18 | |
| ϱ_f, Re | density of the liquid; Reynolds number | kg/m³; – | pf:18 | pf:18 only |
| u, p, σ | velocity (seepage velocity in P), pressure, stress | dimensionless | pf:18-35 | |
| λ = μ_e/μ, α = a(μ/μ_eK)^{1/2} | viscosity ratio, permeability parameter | – | eq:lambda_alpha | |
| λ_j, α_j, j ∈ {C, P} | medium values (λ_C = 1, α_C = 0) | – | pf:33 | |
| I, ⊤, ∇, ∇² | identity, transpose, gradient, Laplacian | – | pf:23, 38 | |
| n, P_n, V | normal into the liquid, tangential projector, rigid-body velocity | – | pf:45, 53 | |
| β = β̂a/μ, β̂ | slip coefficient (dimensionless, dimensional) | –; Pa s/m | pf:53 | |
| β_s | stress-jump coefficient | – | pf:64 | |
| h ∈ {x, y}; u_h | horizontal components | – | pf:55 | |
| ξ (was ϱ) | distance from the contact circle | – | pf:66 | app B |
| ν(λ) (was p) | leading corner exponent | – | pf:66 | app B |
| F, T | force and torque on the sphere | μUa, μUa² | pf:71 | |
| K_n^t, K_p^t, K_n^r, K_p^r, K^c | resistance coefficients | – | eq:resistance | |
| f_n, f_p, g_n, g_p, c | normalised coefficients | – | eq:normalised | |
| M_n, M_p; D_n, D_p | mobilities; translational diffusivities | –; m²/s | eq:mobility, pf:91 | |
| k_B, Θ (was T) | Boltzmann constant, absolute temperature | J/K, K | pf:91 | |
| x_0, X = x − x_0, X = |X| (was R) | source point, relative position and distance | – | an:9 | eq:brinkmanlet |
| G_C, G_P, φ(ς), ς = αX | Stokeslet, Brinkmanlet, its generating function and variable | – | an:9-13 | |
| ρ_0, z_0 | ring radius and height | – | an:17 | |
| m | azimuthal order | – | eq:ring_patterns | |
| N_φ, d | azimuthal nodes; distance from the ring to the sphere surface | – | an:24 | |
| k, J_m | radial wavenumber; Bessel function | – | an:24 | |
| 𝒮, 𝒮_s (was S, S_s) | Bessel–Fourier harmonics J_m cos mφ, J_m sin mφ | – | an:24 | |
| W, A, B | poloidal and toroidal amplitudes | – | eq:modes | |
| ψ, ψ_1, ψ_2 (was f, f_1, f_2) | poloidal generating function and its decaying modes | – | eq:modes, eq:decaying | |
| s = (k² + α_j²)^{1/2} | Brinkman wavenumber | – | an:32 | |
| Σ_A, Σ_W, Σ_B (was T_A, T_W, T_B) | traction amplitudes on planes z = const | – | eq:tractions | |
| F̂_A, F̂_W, F̂_B (was f̂ / a, b) | Hankel amplitudes of the ring force | – | an:49, app A.2 | |
| χ_1, χ_2 (was c_1, c_2) | Hankel amplitudes of the correction | – | eq:hankel | |
| k_max, η (was h) | wavenumber cut-off; complex step | – | an:54 | |
| q_i (was c_i), N | ring strengths; number of rings | – | eq:mfs | |
| N_r, N_c, R_C, R_P, d_ℓ | ring counts, ring-hemisphere radii, corner-ring distances | – | an:64 | Table 1 |
| N_s (was M), t_ℓ, γ (was g), N_f (was M_f), N_t (was M_t), N_k | collocation points, Gauss nodes, grading exponent, load nodes, evaluation points, wavenumber nodes | – | an:66, 76 | Table 1 |
| K_half, Q, ρ_* (was ρ_0) | half-sum estimate; collar flux; reversal radius | – | results | Figs. |
| ε = ±1 (was ς) | direction of decay | – | app A | |
| (ϖ, ω), Ψ, F_w(ω), b_1..b_4, λ_w | corner polar coordinates, stream function, angular function, coefficients, wedge viscosity | – | app B | |

Familiar symbols to define at first use in the body (house rule): ∇ and ∇² (done), the differential d (in F and T integrals), the imaginary unit i (done), π (no), e (exponential: write "exp" once), O(·) (an:76).

## 2. Physical terms

| Term | First use | Defined physically? |
|---|---|---|
| Brinkman equation, effective viscosity | pf:23 | yes |
| Darcy friction | pf:4 | meaning given at pf:33 (λα² = a²/K): move a phrase forward |
| screening length | pf:33 | yes |
| seepage velocity | pf:23 | used, not explained: add "volume-averaged velocity" |
| slip (Basset/Navier) | pf:45 | yes, plus slip length at pf:53 |
| stress jump | pf:55 | yes (pf:64) |
| contact circle | pf:9 | yes |
| Brinkmanlet, Stokeslet | an:9 | named; add "velocity of a point force" (already said in the sentence) |
| method of fundamental solutions | an:4 | yes |
| poloidal/toroidal | an:24 | add one clause: poloidal = meridional flow with u_z, toroidal = swirl |
| complex-step differentiation | an:54 | yes |
| half-sum estimate | res | yes |
| collar flux, reversal radius | res | yes |
| rolling ratio | res | yes |
| generalised Stokes–Einstein relation | pf:91 | yes |

## 3. Equation checks (independent)

- `notes/checks/check_brinkmanlet.py` (sympy): the Brinkmanlet eq:brinkmanlet is divergence-free and satisfies λ(∇²u − α²u) = ∇p with p = F·X/(4πX³) at a test point (residual 0); it tends to the Stokeslet divided by λ as α → 0 (xz and zz components exact); its far field decays as X⁻³ (zz·X³ → 1/(2πα²λ) on the axis). Verified.
- Same script: the poloidal ansatz eq:poloidal gives continuity identically, the ρ and z momentum equations reduce to (∂² − k²)(∂² − s²)ψ = 0, and the traction amplitudes eq:tractions are exact. Verified.
- `notes/checks/check_brinkman_sphere.py` (sympy, independent of the solver): for a no-slip sphere in an unbounded Brinkman medium the traction integral gives 6πλ(1 + α + α²/9) and the torque 8πλ(α² + 3α + 3)/[3(1 + α)], eq:brinkman_sphere; the Darcy force on the displaced liquid λα²·4π/3 = 6πλα²·2/9 accounts for the classical α²/3. Verified.
- Dissipation identity (to be added, C2): from the divergence theorem in each medium with ∇·σ = λ_jα_j²u, the interface conditions and the slip condition,
  −(F·U + T·Ω) = Σ_j ∫ (2λ_j e:e + λ_jα_j²|u|²) dV + β∫_S |P_n(u − V)|² dS + β_sα√λ ∫_{z=0} |u_h|² dA,
  derived by hand in this audit (sign of the interface term checked against eq:bc_if_jump); the budget computed in `code/fields.py` uses the same terms and closes to 2.1% for α ≥ 1, which confirms the identity numerically.
- Dimensional checks: every numbered equation is written in dimensionless variables; eq:lambda_alpha and the scaling of the stress jump (μβ_s/√K → β_sα√λ) are consistent; D = k_BΘ M/(μa) has units m²/s. Verified.
- Exact limits verified by the solver and tests: Basset (2e-12), Brinkman sphere (2e-12), duality (7e-9), independent solver (5e-7), g_n = (1 + λ)/2 at α → 0 (3e-5).

## 4. Reverse outline (current)

Sec. 2 Formulation: (p1) why a bisected particle is a coupled problem; what the section makes precise [C1 swap]. 2.1 (p2) geometry, coordinates, surfaces; (p3) scaling, Reynolds number, Stokes eq.; Brinkman eq., λ, α, stress; (p4) four assumptions. 2.2 (p5) slip condition and its scaling; (p6) interface conditions and the stress jump; (p7) local corner behaviour. 2.3 (p8) linearity, symmetry, resistance matrix, reciprocity, positive definiteness [C2: argument missing]; (p9) normalised coefficients, mobility, diffusivities; (p10) why the four canonical problems are hard (motivates Sec. 3).
Sec. 3 Method: (p1) idea; 3.1 (p2) point forces, Brinkmanlet; (p3) ring patterns; (p4) free-space field, modal flows; (p5) decaying modes, tractions, modal interface conditions; (p6) free-space modal form, correction systems, Hankel inversion, quadrature, complex step. 3.2 (p7) MFS representation and ring placement; (p8) collocation, weighting, loads; Algorithm 1; (p9) cost. 3.3 (p10) accuracy indicators; (p11) exact limits, duality, independent solver, large-α limit.
Sec. 4 Results: (p0) opening; 4.1 setup, Table 1, convergence (Table 2), validation (Table 3); 4.2 f_n, slip, stress jump, rotation; 4.3 half-sum; 4.4 rolling, anisotropy, share, streamlines, dissipation; 4.5 validity.
Jumps: 3.3 (exact limits) is validation material read long before the numbers it promises; the reader sees the checks twice (3.3 and 4.1). Repetition: limits stated in pf:86, an:83 and res. The corner result is stated in pf:66, an:81 and app B.

## 5. Claim–evidence map

| Claim | Evidence | Status |
|---|---|---|
| Abstract: limits to 2e-12, independent solver 5e-7, convergence ≤ 0.23% | Table 3, Table 2, ConvMaxErr | supported |
| porous half carries up to 0.97 at α = 10 | Fig. p8, ShareNtTenFive | supported |
| interaction up to 32% vs half-sum | Fig. halfsum, HalfMaxDev | supported (max is K_p^t for λ = 5 at α = 10; say so) |
| rolls along the more resistive medium; sign change at α = 3.3 for λ = 0.5 | Fig. p6, CrossHalf | supported |
| stress jump −36% to +15% on parallel drag | Fig. p3 | supported |
| D_n/D_p down to 0.65 (β_s = 0), 0.56 (β_s = −1) | Fig. p7 | supported |
| "slip is most effective when the screening length is a fraction of the radius", mechanism via Brinkman layer | SlipNt numbers; mechanism is an interpretation | keep hedged ("a plausible reading") |
| "normal translation forces liquid through the interface while parallel translation mostly shears it" | Fig. streamlines (normal); no figure for parallel | hedge or support with collar flux |
| positive definiteness for β_s < 0 over the computed range | PosDefMin = 0.911 | supported |
| an:54 identity verified to 1e-8 in Sec. validation | not reported there | M3: point to the identical-media limit instead |
| app:92 slow convergence for no-slip λ ≠ 1 in Table 2 | partly | M4: narrow |
| results: anisotropy reversal 1.11 for β_s = 1 "interfacial friction makes motion along the interface harder" | Fig. p7a | supported (mechanism consistent with Fig. p3) |
| conclusion "possible experimental signature" | none | keep as a suggestion, hedged |

## 6. Referencing

- Every numbered equation is referenced? Not referenced: eq:app_div, eq:app_vert, eq:app_trac_pol, eq:app_m1, eq:app_gh, eq:app_tor_system, eq:app_corner_f, eq:app_corner_stress, eq:app_pol_system (appendix equations must stay numbered, §8: reference them from the text where used), sec:introduction, sec:formulation, sec:geometry, sec:conditions, sec:collocation, sec:coefficients, sec:halfsum, sec:validity, app:modes, app:ringforce, app:systems (section labels: fine to leave; or reference in the Introduction organisation bullet).
- Figure order: Fig. halfsum is cited in 4.3 before Fig. p6 in 4.4 but after p5: order in the text is p1, p2, p3, p4, p5, halfsum, p6, p7, p8, streamlines, creative — matches the float order. OK.
- Captions: self-contained except Fig. p6 (say "no slip" in both panels) and Fig. creative (say Q is the collar flux through 1 < ρ < ρ_* ). Axes all labelled with symbols of the text; after renaming, the legend ρ_0 in Fig. creative must become ρ_*.

## 7. Language and house style

- lint: section openers clean after the last fix; 0 banned phrases; 32 sentences > 50 words (M8); mean sentence 33 words (slightly long; target 20–30).
- Bridging words: "by the Lorentz reciprocal theorem" (pf:79, justified in the same sentence: OK); "transversely isotropic" (pf:71, justified by naming the symmetries: OK); "the completeness of such sets of fundamental solutions" (an:64, cited: OK, but state the condition: smooth boundary data, which fails at the corner → link to the corner rings); "can only approximate" (an:81, OK). No remark/lemma environments.
- Citations: author-named everywhere except "happel1983low" cited bare after formulas (general support at end of claim: OK); "the Brinkmanlet~\cite{happel1983low,faltas2021mobilities}" fine.
- Cross-references: \cref throughout; printed forms Eq./Fig./Sec./Table/Appendix set in the preamble. OK.
- No bold/italic, no \paragraph. OK.

## 8. Restructuring plan (5 → 7 main sections; ≤ 3 subsections each)

| Old | New |
|---|---|
| 1 Introduction (guide points) | 1 Introduction (guide points; organisation bullet updated) |
| 2 A slip sphere bisected by a Stokes–Brinkman interface; 2.1, 2.2, 2.3 | 2 Same title; 2.1 Geometry, media and governing equations; 2.2 Conditions on the sphere and at the permeable interface (corner summary kept, short); 2.3 Resistance matrix, symmetries and dissipation (adds the dissipation identity, C2; the "why hard" paragraph moves to the opening of Sec. 3) |
| 3 Fundamental solutions…; 3.1 Ring Green's function; 3.2 Collocation; 3.3 Accuracy, limits and checks | 3 Fundamental solutions that satisfy the interface conditions exactly; 3.1 Ring Green's function; 3.2 Collocation and loads (cost paragraph kept). Sec. 3.3 moves to Sec. 4. |
| 3.3 + 4.1 | 4 Accuracy of the computed resistance (new section): 4.1 Exact limits and error indicators (old 3.3: limits, duality, independent solver, residual and reciprocity indicators, large-α limit); 4.2 Convergence and validation (old 4.1 with Tables 1–3) |
| 4.2 + 4.3 | 5 Resistance coefficients: 5.1 Translation: permeability, viscosity ratio and slip (old 4.2 p1–p2, Figs. p1–p2); 5.2 Stress jump and rotation (old 4.2 p3–p4, Figs. p3–p5); 5.3 Interaction across the interface: the half-sum estimate (old 4.3) |
| 4.4 + 4.5 | 6 Coupling, mobility and flow structure: 6.1 Rolling and anisotropic diffusion (Figs. p6–p7); 6.2 Load sharing, exchange flow and dissipation (Fig. p8, streamlines, creative); 6.3 Range of validity |
| 5 Conclusions (bullets) | 7 Conclusions (bullets, aligned) |
| App. A Modal construction of the ring Green's function | App. A (kept; long mathematics; renamed symbols) |
| App. B Local flow at the contact circle | App. B (kept, made mathematical: the eight wedge conditions written out as equations; the discussion of consequences moves to Sec. 2.2 and Sec. 4.1). Two appendices, each one topic. |

## 9. Candidate physical insights (Pass 4, each to be supported by a confirmed reference)

1. A torque-free sphere rolls along the more resistive medium, and the direction reverses for λ < 1 at α = 3.3 (Fig. p6). Checks: converged (ConvCoupErr 0.02% of K_p^t), sign consistent with the duality K^c(λ) = −λK^c(1/λ) at α → 0; classical counterpart: rotation of a sphere translating parallel to a wall (Goldman, Cox and Brenner 1967) — reference to search and confirm.
2. With β_s = +1 the diffusion anisotropy reverses (D_n/D_p up to 1.11 at α ≈ 0.5). Checks: B sweep at uniform N_r = 16; consistent with Fig. p3 (f_p raised by up to 15%) and the weak effect on f_n; support: Ochoa-Tapia and Whitaker (stress jump) and the parallel-wall anisotropy of near-wall diffusion (Faucheux and Libchaber 1994, or Happel and Brenner) — to search.
3. The relative drag reduction by slip is non-monotonic in α (largest near α ≈ 3). Checks: C sweep, four α values only → state with the four values; support: Brinkman layer drag ∝ α (Brinkman 1949; Faltas et al. 2021).
4. The half-sum estimate is exact for rotation about the normal at α → 0, and the interaction raises normal drag and lowers parallel drag (Fig. halfsum). Checks: identity verified to 3e-5; support: Ranger (1978) / interface sphere literature: the exact two-fluid result for rotation about the normal (Danov et al. 2000; Dörr et al. 2016 already cited).
5. A recirculating eddy forms in the clear liquid next to the interface for α ≥ 3, with an exchange flow that reverses at ρ_* (Figs. streamlines, creative). Checks: seen at two resolutions of the streamline grid? (only one run) → rerun streamlines.py check at a finer grid in Pass 2b; support: flow over permeable beds (Beavers and Joseph 1967) — to search.
6. The stress-jump effect decays only slowly as α → 0 (−2.7% at α = 0.01): to present as an observation (mechanism hypothesised), not a finding.

## 10. Mathematical sufficiency

- Well-posedness: argue uniqueness from the dissipation identity (for β_s ≥ 0, a solution with V = 0 has zero dissipation, hence u = 0); add one sentence in Sec. 2.3.
- Completeness of the MFS basis: cite Fairweather and Karageorghis for smooth data and state that the corner rings address the non-smooth part; convergence is shown by Table 2 (stated tolerance 0.23%).
- Corner analysis: write the eight conditions and the determinant (M5).
- Free-space modal problem (app A.3): the 4×4 jump system is described in words; write it as an equation (matrix rows: continuity of A and W, jumps of Σ_A and Σ_W).
- Large-α statements (an:93) are scaling estimates; label them as such ("of order").

## 11. Figure review

See `notes/figure_review.md` (all 12 figures have entries and verdicts; all valid). First-draft additions:
- Fig. streamlines: the α label of panel (a) sits on streamlines; move labels outside the data (title strip) — quality fix. Re-check the eddy at a finer grid (insight 5).
- Fig. creative: legend symbol ρ_0 → ρ_* after renaming.
- Fig. p5: accepted overlap at small β (physics).
- Schematic: no boundary-condition or equation elements; meets §5.

## 12. Layout

`rp.py layout` static estimate: 0 overflowing rows after the last fix. No LaTeX here; Overleaf `main.log` needed for the final check. Table 2 has 8 columns in `\small`: fits one-column article width.

## 13. Errors in equations, data or figures

None in the computations. Text errors: C1 (swapped halves); M3, M4 (claims beyond the evidence). Appendix sign convention: \hat f_W has opposite signs in Sec. 3.1 and App. A (C9) — notational, the code and tests are unaffected.

## 14. Questions for the author

1. The renaming of symbols (C3–C13, M1) changes many familiar letters; the proposed set is in the notation table. Agree, or prefer other letters?
2. The new Sec. 4 "Accuracy of the computed resistance" separates validation from the physics. Agree, or keep validation inside the Results section?
3. Keep the temperature as Θ (k_BΘ), or write k_BT and rename the torque? (Proposed: Θ.)
