# 1st-draft audit (Pass 1, no edits)

Snapshot: `versions/v1/`. Baseline build: REPRODUCED (`notes/build_report.md`). Scanners: `rp.py lint`,
`rp.py symbols`, `rp.py check` (clean), `rp.py layout` (no overfull boxes). Severities: **critical** = wrong or
undefined, **major** = breaks the reader's flow or overstates, **minor** = wording.

Author decisions already taken (Pass 0): split Results into two sections (6 main sections); Abstract and
Conclusion stay as guide bullets; Introduction stays as guide points.

## Summary of critical and major items

| # | Sev. | Location | Item | Proposed fix |
|---|---|---|---|---|
| C1 | critical | results.tex:109 | "weak effect for β ≥ 0" contradicts the quoted numbers: at δ=0.05, U* = 0.577 (β=1) vs 0.765 (β=0), a 25 % change | Rewrite as a moderate, monotone effect for β ≥ 0 that becomes strong as β → −√γ |
| C2 | critical | throughout | Symbols with two meanings (notation table below): T (temperature) / T_y (torque); W (channel width) / W (toroidal amplitude, App. A); F (force) / F (poloidal amplitude); G (generators) / G (amplitude); R (thermal reflection factor) / R = √(ρ²+(z+s)²); ρ (gas density) / ρ (polar radius); ν (kinematic viscosity) / ν (Bessel order); Ω (angular velocity) / Ω₁, Ω₂, Ω_p (domains); ℓ (smoothing length) / c_ℓ (generator index); q_k (heat sources) / q (toroidal potential); k (gas conductivity) / **k** (wave vector); κ (wavenumber) / κ_g (thermal diffusivity); a (radius) / a(κ), b(κ) in Eq. (22) | Rename: torque L_y; toroidal/poloidal amplitudes in App. A → 𝒲, ℱ, 𝒢 (or Ψ, Φ, Π̂…); R in the kernel table → R_s; polar radius ρ kept, density → ρ_g; Bessel order ν → μ' … (exact list in the notation table) |
| C3 | critical (to verify) | Fig. 6 left, results.tex:109 | β = −1 is exactly the marginal value β = −√γ at which the long-wave interfacial friction vanishes; the toroidal reflection then behaves like κ⁻² as κ → 0 and the bed reflection becomes long-ranged. U* = 1.717 there may depend on the small-κ quadrature and on the truncated wall patch | Pass 2b: recompute β = −1 (δ = 0.05, 0.2, 1) with refined small-κ quadrature and a larger patch; if not converged, replace β = −1 by β = −0.9 and state that β = −√γ is the limit |
| M1 | major | problem_formulation.tex:65–68 | Sign convention of the stress jump not stated; the admissibility bound β > −√γ holds for this convention only (gas stress − bed stress = +βα·slip, as in Faltas et al. 2021; β > 0 resists slip). Literature values of β (Ochoa-Tapia & Whitaker give values of either sign) must be converted before the bound is applied | State the convention and its physical meaning in one sentence after Eq. (8) |
| M2 | major | results.tex:66 | "a fine fibrous mat … collects markedly faster than an impermeable plate of the same temperature": U* near contact is a deposition velocity at fixed gap, not a collection efficiency; α = 1000 is "nearly impermeable" | Calibrate: "approaches markedly faster in the last tenth of a radius" |
| M3 | major | results.tex:32 | "the difference therefore lies in the truncation of the tabulated reference" is stronger than the evidence | Hedge ("most likely lies in…"), keeping the independent-code agreement as evidence |
| M4 | major | results.tex:75 | "slows the particle when R > 0, that is, when k_b* < 1" holds only for A < 0 (k* > 1/(1−C_tKn) ≈ 1.1) | Add "for the default particle (A < 0)" |
| M5 | major | analysis | 5 subsections (max 3); Appendix B is short (171 words, 4 displays) and belongs in the body (standards §1) | Restructuring table below |
| M6 | major | all sections | Sentences: mean 34.4 words, 34 % over 40 words, 34 sentences over 50 words (longest 135) | Pass 3 split/merge to a 20–30 mean |
| M7 | major | results.tex | Six figures cited after they appear (p2, p4, p5p6, p7, background, arrest); floats placed before the citing paragraph | Move each float after its first-citing paragraph |
| M8 | major | Fig. 2 y-axis | Label reads U* = U/U₀ but the text defines U* = −U/U₀ | Label U* only |
| M9 | major | Fig. 6 | Two panels with "Left/Right" in the caption and no (a)/(b) labels | Panel labels (a), (b), caption "(a) … (b) …" |
| M10 | major | analysis.tex:58, App. A:46 | Bridging steps without justification: "by the structure of the incident spectra it has the form Σ s^a z^b K_ab"; "the difference … is regular at κ=0 (both carry the same total force and the bed conditions involve only derivatives …)" | Give the reason: incident spectra are (a+b(z−s))e^{−κ(s−z)}…, the reflection operator is linear and independent of s, hence the s^a z^b structure; regularity: the bed reflection and the mirror Stokeslet have the same O(κ⁻¹) leading term because the 4×4 system at κ → 0 reduces to the rigid-wall/mirror one (state it, verify numerically) |
| M11 | major | results.tex:152 | U*_full, U*_bed, U*_slit used without definition (U*_bed only in a caption) | Define in the sentence |
| M12 | major | analysis.tex:51–53, 65 | Eqs. (21)–(23) and (8a,b) numbered but never referenced; eq:app-split/eq:app-poloidal never referenced | Reference them where used (or unnumber body equations not referenced) |

Minor items are listed in the sections below.

## 1. Notation table (symbol | meaning | dimension | defined | used) and problems

| Symbol | Meaning | Dim. | Defined | Used | Problem |
|---|---|---|---|---|---|
| a | sphere radius | m | PF:9 | throughout | also a(κ), b(κ) in Eq. (22) and a/b in Table 2 (Keh's wall distance b) → rename Eq. (22) functions α̃, β̃ or c₀, c₁; write Keh rows with h (=b/a) |
| k, k_p, k_b | conductivities of gas, particle, bed | W/(m K) | PF:9 | | **k** (bold) is the wave vector: use **q** or keep **k** and rename gas conductivity k_g |
| μ, μ_e, ν, ρ | viscosities, kinematic viscosity, density | | PF:9 | | ν reused for Bessel order (Eq. 22); ρ reused for polar radius (Sec. 3.2) → density ρ_g |
| x,y,z, O, z₀, d₁, d₂ | coordinates, origin, centre height, wall distances | m | PF:9 | | fine |
| K, ε | permeability, porosity | m², – | PF:9 | | K reused for kernels K_ab → 𝒦_ab |
| E, **e**_z | gradient magnitude, unit vector | K/m, – | PF:9 | | fine |
| **U**, **Ω** | particle velocity, angular velocity | | PF:9 | | Ω₁, Ω₂, Ω_p are domains → 𝒟_g, 𝒟_b, 𝒟_p (or V_g, V_b as App. B already uses: unify) |
| Kn, ℓ_g, κ_g, T₀ | Knudsen number, mean free path, thermal diffusivity, mean temperature | | PF:18 | | κ_g vs κ (wavenumber) → thermal diffusivity D_T or χ_g (χ is taken: use 𝔇); ℓ_g vs ℓ fine |
| h, δ, h₁, h₂, W, x_c | dimensionless geometry | – | PF:20 | | W reused in App. A |
| T, T_p, T_b, T', T_∞, T_{b,∞} | temperatures | – | PF:20, 35 | | T_y (torque) clash → L_y; temperature scaling "by Ea" should say T − T₀ is scaled |
| **v**, p, **v**_b, p_b | velocities and pressures | – | PF:25 | | fine |
| γ, α | viscosity ratio, inverse screening length | – | PF:30 | | fine |
| S_p, r, **n** | particle surface, distance, normal | | PF:45 | | S = βα (App. A) is a different symbol: keep S only for βα and write the surface as 𝒮_p or ∂Ω_p |
| C_t, C_m, C_s, C, C_s^b, C_s^w | jump, slip, creep coefficients | – | PF:47–75 | | generic C used once (PF:52): fine, explained |
| **I**, ∇_s, **τ**, 𝖳 | identity, surface gradient, viscous stress, transpose | | PF:52–57 | | **σ** (total stress) used in Sec. 3.5/App. B but defined only there: define with **τ** in PF |
| τ_zt, t | shear stress, tangential index | | PF:68 | | **t** (traction, App. B) and t̂ (toroidal amplitude, App. A): rename traction **f**_t or **s** |
| χ, ℓ | wall-creep cutoff, smoothing length | – | PF:75 | | c_ℓ (Eq. 23) uses ℓ as an index → c_g |
| **v**^w | wall-creep background flow | – | PF:75 | | fine |
| F_z, T_y | force, torque | – | PF:90 | | T_y → L_y |
| U₀, U*, U*_a, U*_b, U*_w | Brock velocity, normalised velocity and its parts | – | PF:92–102 | | U*_tot, U*_full, U*_bed, U*_slit, C_s^{w*} defined late or never (M11) |
| D, H_mj, P̃_n^m, i, m, j, n | Hobson operator, harmonics | – | AN:9–14 | | fine |
| R | thermal reflection factor | – | AN:16 | | reused AN:58 |
| q_k, **x**_k, A_mj, M, N | heat sources, coefficients, truncation | – | AN:19–24 | | q reused (toroidal potential) → heat sources σ_k? (σ is stress) → s_k |
| **G**^φ, **G**^z, **G**^d, 𝓢, **f** | generators, Stokeslet | – | AN:31–34 | | G reused (App. A amplitude); superscript d undefined in words ("d" for the horizontal force direction: say so) |
| p_{−n−1} | Lamb pressure harmonic | – | AN:34 | | used once, undefined: say "the solid harmonics of degree −n−1 of Lamb's solution" or drop |
| f̂, **k**, κ, φ_k, **x**_h | Fourier transform, wave vector | – | AN:36 | | φ_k vs φ (azimuth) vs ϕ (potential) vs **G**^φ: rename potential ϕ → χ_p or Φ |
| ψ, ϕ, ω, Π, g, q, λ | reflected/transmitted potentials | – | AN:43–48 | | **v**_R, **v**_T, p_R, p_T named implicitly: say "reflected (R) and transmitted (T)" — but T is temperature: use superscripts ref/tr |
| J_m, 𝓘 | Bessel function, Hankel integral | – | AN:51–53 | | fine after ν fix |
| s, K_ab | source height, kernels | – | AN:58 | | fine after K fix |
| c_ℓ, f_{k,i}, **e**_i, **v**^c, 𝖠, **c**, **b** | collocation unknowns | – | AN:65–70 | | **b** vs b(κ) vs subscript b (bed): use **r** for the right-hand side |
| Y, Z, Z_w | patch half-length, height, lid | – | AN:68, 83 | | fine |
| 𝓢₂, ξ | 2D Stokeslet, channel coordinate | – | AN:83 | | fine |
| **σ̂**, **v̂**, F̂_z, ∇_h, **v**_h | drag-problem fields | – | AN:88–93 | | hats also denote Fourier transforms (Sec. 3.2, App. A): use a tilde or a superscript D for the drag problem |
| A | far-field dipole strength | – | RE:75 | | also A_mj, 𝖠: rename the dipole strength 𝒜 or keep and note |
| l̂, t̂, ŵ, p̂, Ψ, F, W, P, G, Q, S | spectral amplitudes | – | App. A | | clashes listed in C2 |
| V_g, V_b | gas and bed regions | – | App. B | | same as Ω₁, Ω₂: unify |

Dimensional vs dimensionless: the text switches to dimensionless variables at PF:20 and keeps the symbols; the
results section quotes dimensional values (µm, m²) only for the parameter choice — consistent.

## 2. Physical terms (first definition; physical meaning given?)

| Term | First use | Defined physically? |
|---|---|---|
| thermophoresis | Abstract / PF:4 | yes (drift down a temperature gradient) |
| slip-flow regime, Knudsen layer | PF:18 | yes |
| thermal creep | PF:52 | yes (gas slides from cold to hot along a surface); add "(Maxwell)" origin — has citation |
| frictional (velocity) slip | PF:52 | partly: say "slip proportional to the wall shear stress" |
| temperature jump | PF:45–50 | partly: give its physical origin in one clause |
| thermal-stress slip | PF:57 | named only to exclude; add one clause (slip driven by the second derivatives of T) |
| Brinkman medium, Darcy drag, screening length | PF:25–30 | yes |
| stress jump | PF:59 | mathematical only; add physical meaning (excess tangential stress carried by the fibres in the transition layer, resisting slip of the gas) — see M1 |
| seepage (Darcy) velocity | PF:25 | yes |
| sealed strips | PF:9, 45 | yes |
| background flow | PF:85 | yes |
| budget | PF:102 | yes |
| Papkovich–Neuber form | AN:41 | named only: give one clause + citation (Happel & Brenner) |
| Lamb's general solution | AN:34 | cited |
| Jacobi–Anger identity | AN:51 | given explicitly |
| method of fundamental solutions | Intro only | the Analysis never names it: say the wall representation is an MFS, cite Fairweather & Karageorghis |
| reciprocal theorem (Stokes–Brinkman) | AN:88 | named; conditions not stated (both flows creeping, same viscosities and same bed; dissipative Brinkman term symmetric) — add |
| interaction term | RE:152 | defined in the sentence; terms undefined (M11) |
| arrest / arresting creep coefficient | RE:150 | yes |

## 3. Equation checks (scripts in `notes/checks/`)

Dimensional consistency: every numbered equation is dimensionless with the scalings of PF:20 (lengths a,
velocities νE/T₀, stresses μνE/(aT₀), temperatures Ea); the creep law v = C ν ∇_sT/T₀ gives C∇_sT in these units;
the stress jump βα(·) follows from βμ/√K·(·) scaled by μνE/(aT₀). Signs and conventions checked below.

| Check | Method | Result |
|---|---|---|
| Brock's velocity Eq. (12) with the slip law Eq. (7) (τ = ∇v + ∇vᵀ) | sympy, axisymmetric Stokes solution, force-free | **exact**, factor (1+2C_mKn), as in Keh & Chen (2003) (`check_brock.py`); the often-quoted (1+3C_mKn) belongs to a different slip definition |
| Dipole strength A = (1/k* − 1 + C_tKn)/(1 + 2C_tKn + 2/k*) | sympy | exact |
| Hobson's formula Eq. (14), m, j = 0…3 | sympy | exact (`check_thermal.py`) |
| Thermal reflection factor Eq. (15) | sympy | exact |
| Far-field estimate AR/(4h³) | sympy | exact (image dipole gradient at the centre) |
| Spectra table (App. A) for **G**^φ, **G**^z, **G**^d, 27 members | Hankel synthesis vs direct evaluation | max relative error 2.5×10⁻¹³ (`check_images.py`) |
| Representations Eqs. (19)–(20) solve Stokes/Brinkman | by hand (div, Laplacian) | yes |
| Poloidal 4×4 system Eq. (28), all four rows incl. the bed-creep forcing | sympy derivation from Eqs. (8), (19), (20) | identical |
| Toroidal closed form Eq. (29) | sympy | identical |
| Rigid limit α → ∞ (App. A) | by hand | correct |
| Long-wave friction κ + γλ + S → α(√γ + β) | sympy limit | correct |
| Regularity of the 4×4 system and the toroidal denominator for β > −√γ | numerical scan κ = 10⁻⁶–10⁴, α = 1–1000, γ = 0.5–2 | no zero (`check_regular.py`) |
| Reciprocal identity Eq. (24) | code, `reciprocal_check.py` | agrees with the force-free solution to 4.6×10⁻⁹ (Table 2) |
| Classical limits recovered | Table 2 | Basset slip drag, Brock, Brenner (two gaps), Faltas et al. (2021), independent axisymmetric code, Keh & Chen (one wall insulated/isothermal, slit) — all verified |

Not verified independently: the two-dimensional background-flow reflection (checked only through the zero-flux
profile and the decay of the fully developed flow, and `tests/test_background.py`); the force from c^z_00 and the torque
quadrature (checked through Table 2 and the resistance-matrix symmetry).

## 4. Reverse outline (one sentence per paragraph)

**Sec. 2 (Problem formulation)**
1. A collector keeps the gas warmer than the bed; the particle sees bed and walls; the question is how fast it
   approaches. (Opens by stating its own purpose: "The question this section makes precise is …" — rewrite as the
   physical question.)
2. Geometry, materials, gradient, unknown U and Ω.
3. Assumptions: slip-flow, creeping, quasi-steady conduction, constant properties, Brinkman bed, isothermal walls.
4. Scalings; domains; Laplace equations (1).
5. Stokes and Brinkman equations (2)–(3); meaning of α.
6. Far-field temperature and wall condition (4).
7. Bed thermal conditions (5); sealed strips; sphere thermal conditions (6).
8. Creep and slip on the particle (7); coefficient values.
9. Bed conditions (8) with bed creep. (Long; the creep interpretation is good.)
10. Wall creep (9) and its smoothing; background flow; zero flux (10).
11. Linearity, decomposition; force-free and torque-free conditions (11); symmetry.
12. Brock normalisation (12).
13. Budget (13).
14. Why the problem is hard. → **jump**: this motivates the method and belongs at the opening of Sec. 3, where it
    is half-repeated ("The difficulty identified at the end of Sec. 2 …").

**Sec. 3 (Analysis)**
1. Strategy: exact bed images, collocation for sphere and walls (repeats Sec. 2 ¶14).
2. Thermal: Hobson harmonics, reflection factor, wall sources, representation (16).
3. Generators (17), completeness via Lamb.
4. Fourier reflection, representations (19)–(20), 4×4/2×2 systems, Hankel integrals (22).
5. Wall point forces: Blake image + tabulated remainder.
6. Collocation representation (23), layout, patch.
7. Least squares, SVD, force/torque, 2×2 system; Algorithm 1.
8. Background flow (2D Stokeslets, lid, flux row).
9. Reciprocal identity (24).
10. Cost and convergence pointers. → cost belongs with ¶7.

**Sec. 4 (Results)**
1. Parameter values and their physical meaning (Table 1).
2. Validation (Table 2).
3. Channel checks: symmetry, N, layout, patch.
4. P1 permeability.  5. P2 bed conductivity (two mechanisms).  6. P3 channel width (crossover, creep screening).
7. P4 off-centre.  8. P5 stress jump.  9. P6 particle conductivity.
10. P7 bed creep.  11. Background flow.  12. P8 wall-creep transport.  13. Arrest.  14. Interaction term. → **jump**:
    it concerns the walls-vs-bed comparison of ¶6 (no creep), not wall creep; move next to ¶6–7.
15. Limitations (good; keep at the end of the results).

Repetition: the δ/U* numbers of P1 repeat in Abstract and Conclusion (fine); the "walls screen bed creep" mechanism
is stated in P1 ¶, P3 ¶ and P4 ¶ — keep its full explanation in P3 only.

## 5. Claim–evidence map

| Claim (location) | Evidence | Verdict |
|---|---|---|
| Permeability sets the near-contact slowdown, U* = 0.310/0.649/0.987 (Abs, RE:66, Concl) | Fig. 2a | supported |
| Walls change near-bed values only by a few hundredths (RE:66) | Fig. 2a vs 2b (0.649 vs 0.616) | supported |
| Fine fibrous mat collects markedly faster than impermeable plate (RE:66) | Fig. 2 | overstated (M2) |
| Bed conductivity: 0.376 vs 0.817 (Abs, RE:75) | Fig. 3 | supported |
| Image estimate exact to leading order (RE:75) | numbers at h = 4, 6, `check_thermal.py` | supported |
| Two mechanisms act in the same direction (RE:75) | U_a* and creep split | supported |
| Narrow channels speed deposition near the bed because walls screen bed creep (Abs, RE:84) | Fig. 4, creep split −0.109 → −0.070 | supported |
| Crossover at δ ≈ 0.40 (RE:84) | Fig. 4b (recorded) | supported |
| Off-centre changes ≤ 1.3 % (RE:93) | Fig. 5 | supported |
| β: weak for β ≥ 0 (RE:109) | numbers in the same sentence | **contradicted (C1)** |
| β: strong as β → −√γ; ill-posed below (RE:109, Abs) | Fig. 6a, toroidal limit, `check_regular.py` | supported for −1 < β; β = −1 itself to verify (C3) |
| k*: maximum near 1.8 on the computed grid (RE:111) | Fig. 6b, recorded | supported (grid-limited; stated) |
| Bed creep cannot arrest deposition (RE:123) | affine extrapolation, C_s^b = 9.2 | supported (exact linearity) |
| Wall creep raises U* to 2.45× (Abs, RE:141) | Fig. 9 | supported |
| Arrest near walls of W = 6 above C_s^w = 1.61 (Abs, RE:150) | Fig. 10, minimum over computed x_c | supported; "smallest over the computed positions" must stay |
| Additive corrections fail in the deposition zone (Abs, RE:152) | interaction term +0.053 at δ = 0.2 vs −0.001 at δ = 3 | supported; "fail" → "miss the coupling" (5 % of U*) |
| Main conclusions insensitive to numerical parameters (RE:154) | Table 2, convergence checks | supported |

## 6. Referencing

- Equations numbered but never referenced: (8a), (8b), (21) λ, (22) Hankel, (23) representation, (25) split, (28)
  poloidal (M12). Body equations: reference (21)–(23) where used; (8a,b) stay as parts of the referenced system (8).
  Appendix equations stay numbered (standards §8) and get referenced from the body.
- Figures cited after they appear (M7). All figures are discussed in the text.
- Captions: Fig. 7 (p7) and Fig. 3 (p2) should state all fixed parameters ("defaults of Table 1 otherwise");
  Fig. 2 caption says "lines are monotone interpolants" — state it once for all sweep figures (first caption) and
  keep it.
- Axes: Fig. 2 y-label sign (M8); every other axis has symbol and is dimensionless.
- Table 2 rows use a/z₀ and Keh's a/b; the text uses δ and h: add δ in parentheses or use h (minor).

## 7. Language and house style

- `rp.py lint`: 0 banned phrases; 0 bold/italic; 0 theorem-like environments; 0 acronyms; 3 `\paragraph` headings
  in App. A (fold into prose); 4 "citation as noun" hits (PF:18, PF:68, PF:104, RE:7) — reviewed: PF:18 "the
  stress-jump condition of \citet{…}" and RE:7 "with the coefficients of \citet{talbot…}" are acceptable author-named
  forms, PF:68 "coefficient of \citet{ochoa…}" acceptable; PF:104 "the classical one of \citet{blake…}" acceptable.
  No change needed beyond wording.
- Citation commands: natbib `\citet` (author-named, "as shown by Faltas et al. [7]") and `\citep` (support at the end
  of a claim) are the two forms the house style asks for; this is not a mixed style. Keep, and justify to the author.
- Section openings: Sec. 2 opens with "The question this section makes precise is …" (announces); Sec. 3 opens with
  "The difficulty identified at the end of Sec. 2 …" (back-reference); Sec. 4 opens directly with a subsection
  (no opening paragraph). Each needs a strong opening paragraph stating the physical question.
- Bridging words: "in general unequal" (PF:9) is plain English, not a step — keep. Steps needing justification:
  M10; "is the only irrotational solution of (3)" (AN:41: Darcy potential flow is *a* solution with harmonic Π; the
  claim "only" needs: an irrotational field of (3) with div v = 0 is a gradient of a harmonic function — one clause);
  "spans the decaying harmonics of every degree n" (AN:14: cite Hobson 1931 or Happel & Brenner); "The force and
  torque … come from the singularities inside it only, because the reflected fields and the wall forces are regular
  there" (AN:70: correct by the divergence theorem applied to the stress of a regular Stokes flow — say so).
- Sentence statistics: M6. Tense: present for what the paper shows, past for computations — mostly respected.
- Register: no textbook scaffolding found.

## 8. Restructuring plan (6 main sections, ≤ 3 subsections each)

| Old | New |
|---|---|
| 1 Introduction (3 subsections, guide points) | 1 Introduction — unchanged guide points; contribution/organisation bullets updated to the new structure. Its first two subsections are short (144 and 134 words); they stay as guide points (author writes the prose) |
| 2 Problem formulation: 2.1 Geometry…; 2.2 Boundary conditions; 2.3 Decomposition | 2 **Thermophoresis of an aerosol sphere between walls above a Brinkman bed** — same three subsections; last paragraph ("why the problem is hard") moves to the opening of Sec. 3 |
| 3 Analysis: 3.1 Thermal; 3.2 Hydrodynamic images; 3.3 Collocation; 3.4 Background flow; 3.5 Reciprocal identity + cost | 3 **Exact bed images and the hybrid image–collocation solution**: 3.1 *Thermal and hydrodynamic images at the stress-jump Brinkman bed* (old 3.1 + 3.2); 3.2 *Wall singularities, collocation and the force-free system* (old 3.3 + 3.4 + cost paragraph); 3.3 *A reciprocal identity for the bed-creep forcing* (old 3.5 + Appendix B derivation, which is short: 4 displays) |
| 4 Results: 4.1 Parameters, validation, convergence; 4.2 Effects of bed and walls; 4.3 Thermal creep… | 4 **Deposition velocity above a permeable, conducting bed in a channel**: 4.1 *Parameters, validation and convergence*; 4.2 *Permeability, conductivity and stress jump of the bed* (P1, P2, P5, P6); 4.3 *Channel width, off-centre paths and the coupling of bed and walls* (P3, P4, interaction term) |
| (4.3 continued) | 5 **Thermal creep and the arrest of deposition**: 5.1 *Bed creep* (P7); 5.2 *The wall-creep flow and the transport it causes* (background flow, P8); 5.3 *Arrest of deposition and the limits of the model* (arrest map, limitations) |
| 5 Conclusion | 6 Conclusion (guide bullets, aligned) |
| App. A Fourier reflection (3 titled paragraphs) | Appendix A — kept, titled paragraphs folded into prose with one-sentence introduction; the only appendix |
| App. B Derivation of the reciprocal identity | moved into Sec. 3.3 (short mathematics stays in the body, standards §1) |

No theorem-like environments exist. Algorithm 1 stays (an algorithm float, not a theorem environment).
No mathematics is cut.

## 9. Candidate physical insights (each to be supported by a well-established reference)

1. **Isothermal side walls screen the bed creep, so narrow slots deposit faster near the bed** (Fig. 4: creep share
   −0.109 → −0.070; crossover δ ≈ 0.40). Not an artefact: persists under the layout refinement (Δ ≤ 1.2×10⁻³),
   creep share is exactly linear. Support: Keh & Chen (2003) for wall pinning of the temperature (already cited);
   for creep screening by isothermal boundaries, Sone's thermal-creep flow analysis (Y. Sone, *Molecular Gas
   Dynamics*, 2007) — to search and confirm.
2. **The long-wave interfacial friction α(√γ+β) vanishes at β = −√γ; fitted β must exceed −√γ** (C3 pending).
   Support: Ochoa-Tapia & Whitaker (1995) for β values; Valdés-Parada et al. for the jump coefficients — search
   and confirm.
3. **The bed-conductivity effect has an exact far-field form AR/(4h³)** and a near-field creep amplification (1+R).
   Support: Brock (1962)/Keh & Chen (2003) image arguments; Chen (1999) for a plane — already cited.
4. **Wall creep dominates deposition away from the bed (×2.45) and can reverse it only near walls of wide channels
   for C_s^w > 1.61.** Support: thermal transpiration/creep flow in channels (Sone 2007; Maxwell 1879) — search.
5. **Bed creep alone cannot arrest deposition (would need C_s^b ≈ 9.2)** — exact by linearity; support: Talbot et al.
   (1980) for the range of creep coefficients (cited).

The six existing `\finding` blocks have no citation in their paragraph (lint); Pass 4 adds the supporting references
above where confirmed, else `\TODO{supporting reference needed}`.

## 10. Mathematical sufficiency (standards §1)

- Well-posedness: argued only through the long-wave toroidal limit. Add: for each κ the reflection is regular for
  β > −√γ (numerical scan, `check_regular.py`; state it) and the uniqueness of the force-free solution follows from
  the positive-definite resistance matrix (computed; symmetric to 10⁻⁴).
- Completeness of the generator set: Lamb's solution argument given; add Hobson's theorem citation.
- Convergence of truncations: given (N spread, layout refinement, patch size) — keep; state the tolerance used for
  the SVD truncation and its effect (relative singular value 10⁻⁸) — given.
- MFS: name the method and cite Fairweather & Karageorghis for its convergence for smooth boundaries; note that
  the wall feet are corners, handled by local refinement.
- Bed-creep flow **v**^c and the heat-source creep kernel: described in one sentence (AN:58, AN:68); add one or two
  sentences: forcing row of Eq. (28) with T̂₀ from Eq. (16), the same Hankel integrals.
- Background flow: the 2D reflection argument (App. A last paragraph) needs the justification of M10.
- Order of neglected terms: the far-field formula states "to leading order" — add O(h⁻⁵)? (the next image term is
  the quadrupole: O(h⁻⁵) for the gradient). Verify numerically from the h = 4, 6 data: difference 1 % at h = 4,
  0.4 % at h = 6 — consistent with a relative O(h⁻²) correction. State it.
- No derivation is long enough to need a new appendix; App. A keeps all coefficient material.

## 11. Figure review (physics → `notes/figure_review.md`; quality here)

Physics verdicts (already in `figure_review.md`): all figures valid; predictions that failed (P2 sign, P4 direction,
far-field 1/δ) were investigated and explained, not explained away. Add: C3 (β = −1 at the marginal value).

Quality (standards §4):
- Curves: computed points (10–20 per curve) as markers plus PCHIP interpolants; smooth at print size. Densifying
  would cost 1–2 min per point; the markers show the honest sampling. Keep, and state in the first caption.
- Fig. 2 (p1): y-label sign (M8); "walls only" label sits on the α = 1 curve near δ = 10 — move it below the line.
- Fig. 3 (p2): fine; legend outside.
- Fig. 4 (p3): fine.
- Fig. 5 (p4): fine after the headroom fix.
- Fig. 6 (p5/p6): panel labels missing (M9); right panel legend "δ = 0.2, 1, 5" OK.
- Fig. 7 (p7): fine; caption parameters.
- Fig. 8 (background): fine.
- Fig. 9 (p8): legends below the panels, fine.
- Fig. 10 (arrest): (a) legend below has five entries, fine.
- `rp.py curves`: 0 visibility warnings.
- Schematic (§5): no boundary conditions or equations; symbols match the text (k_p, d₁, d₂, z₀, U, ∇T_∞, K, μ_e,
  k_b, μ, k). Uses "hot/cold" words and "wall", "gas", "Brinkman bed" labels — acceptable minimal words. Width 0.4
  linewidth: labels legible.

## 12. Layout

`rp.py layout`: no overfull boxes; no oversized floats; static estimate clean. Equation blocks: (8) is one coupled
system (subequations justified); (2)–(3) one system; (19)–(20) two related representations — keep together; the
4×4 matrix (28) fits. Table 2 fits after the p-column change.

## 13. Errors to fix in equations, data or figures

- None in the equations (all checks pass).
- Fig. 2 axis label sign (M8).
- Possibly the β = −1 values (C3), pending the refinement check.

## 14. Questions for the author

1. **β = −1 (C3):** if the refined computation at the marginal value does not converge, do you prefer β = −0.9 as
   the most negative value plotted (with β = −√γ described as the limit), or keep β = −1 with a statement of its
   sensitivity?
2. **Notation renames (C2):** I propose torque L_y, Fourier amplitudes in App. A in calligraphic letters, density ρ_g,
   gas conductivity k_g (keeping **k** for the wave vector), domains V_g, V_b, V_p. Any symbols you want kept as
   they are (for consistency with your earlier papers)?
3. **Sign convention of β (M1):** confirm that you want the Faltas et al. (2021) convention (β > 0 resists slip).
