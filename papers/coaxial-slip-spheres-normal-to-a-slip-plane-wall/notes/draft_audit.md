# 1st-draft audit (Pass 1) — coaxial slip spheres near a slip wall

Snapshot: `versions/v0/`. Scans: `rp.py symbols`, `lint`, `check`, `layout`; tests `tests/test_limits.py` (9 pass);
symbolic checks `notes/checks/check_derivations.py` (53/53 pass). Severity: **C** critical, **M** major, **m** minor.

## 1. Notation

| Symbol | Meaning | Units | Defined | Used | Issue |
|---|---|---|---|---|---|
| a_i, a | sphere radius; a = a1 = a2 for identical spheres | length | formulation.tex:11; a never defined | everywhere; "a" in βa/η, 2a/d12, Tables 4–5, 8 | **M** define a, β for identical spheres (validation/results) |
| h_j | height of centre j above wall | length | formulation.tex:16 | point force | **C** h also = lubrication gap thickness h(r) (two_particle.tex:81ff, App. E) and = wall profile h(k,w) (App. C). Three meanings. Proposal: gap thickness → χ(r)… see Q1; App. C profile → ψ̂_w(k,w) |
| g | flux factor g(h) | – | two_particle.tex:85 | Sec. 4.3, App. E, results | **C** g(k,z) also the Hankel profile (App. B). Proposal: profile → ψ̂(k,z) |
| d_ij / d_jn, d'_jn | centre distances / wall profiles of r^{3-n}G_n | length / – | formulation.tex:14 / solution.tex:43 | | **M** two meanings of d with subscripts. Proposal: b_jn, d_jn, d'_jn → 𝓑_jn, 𝓓_jn, 𝓓'_jn |
| u | ambient axial velocity (point force) / radial gap velocity (App. E) | velocity | two_particle.tex:53 / App. E | | **M** two meanings. Proposal: gap velocity → v_ρ, gap radial coordinate r → ρ, gap normal coordinate ζ → w = z + z0 (as in App. B, C) |
| ζ | z − c (App. B, Eq. app_legendre) / distance from wall (App. E) | length | | | **M** two meanings; resolved by the line above |
| r | spherical radius r_i / radial distance in the gap | length | | | **M** resolved by using ρ in the gap |
| P | field point (Fig. 1) / Legendre P_n / normal stress (App. E) | | | | **M** App. E stress → Π |
| σ, σ_rr, σ_θθ | wall slip function σ(k) / stress components (App. E) | – / stress | solution.tex:54 / App. E | | **M** App. E stresses → τ_ρρ, τ_φφ (τ is the stress tensor of Sec. 2.2) |
| H, H_ij | plug-flow cut-off (App. E) / correction coefficients | length / – | | | **m** cut-off → L |
| ε, ϵ | collocation angle offset / far-field small parameter | – | solution.tex:94 / two_particle.tex:56 | | **m** offset → θ_0 = 0.01° |
| Δ, ΔM | determinant of R / increment of M | | | | **m** drop ΔM (say "in steps of 10") |
| Stokeslet | point-force solution | | solution.tex:27 (mathematical only) | | **M** add the physical definition (flow of a point force) |
| e (exp) vs 𝐞 (strain) | | | | | **m** exponential set upright \mathrm{e} |
| 𝒱, 𝒲, 𝒮 | collocation coefficients | | solution.tex:79 | App. C | ok |
| ρ_f, U_c, Re | density, velocity scale, Reynolds number | | formulation.tex:187 | | ok (Re defined after use of "low Reynolds number" in 2.2: **m** move definition up) |
| f*, ℓ_s, ℓ_w, δ | lubrication | | two_particle.tex:79–90 | | ok |
| F_i, F_j^(0), f_j, R_ij, H_ij, 𝖱 | forces, resistance | | Sec. 2.3, 4.1 | | ok; **m** F_j in Eq. (pf_F1) is the force on the fluid (+6πηafU) while F_j elsewhere is the drag on the sphere — rename to 𝓕_j (Stokeslet strength) |
| C1–C4 | test cases | | validation.tex:11 | | **m** lint "acronym": write "cases C1–C4" in the caption first |

No vector/tensor inconsistencies (𝐯, 𝛕, 𝐞, 𝐈, 𝐔, 𝐅 bold throughout). Dimensional and dimensionless variables are
not mixed (all lengths dimensional, ratios formed explicitly).

## 2. Physical terms

| Term | First use | Physical definition? |
|---|---|---|
| Navier slip, slip length | formulation.tex:156–162 | yes |
| stickiness parameter | formulation.tex:179 | yes (0 = perfect slip, ∞ = no slip) |
| Basset drag | formulation.tex:174 | yes |
| Stokeslet | solution.tex:27 | **M** only "the n = 2 term"; add "the flow of a point force" |
| wall image, image system | two_particle.tex:52 | **m** one clause: the field that the wall adds to cancel the Stokeslet velocity on it |
| lubrication, plug flow, extensional stresses | two_particle.tex:78, 96 | yes |
| screening / shielding | results | **m** distinguish: "shielding" (a sphere in the wake of another) vs "screening" (the wall image weakening the coupling) |
| reciprocal theorem | two_particle.tex:35 | **M** justify that it holds with Navier slip (see §7) |
| collocation | solution.tex | yes |

## 3. Equation checks (verified)

All in `notes/checks/check_derivations.py` (sympy) and `tests/test_limits.py` (numerics):

- Wall spectral functions Eqs. (XY)–(sigma): re-derived from g = 0, ∂g/∂z = (η/β_w)∂²g/∂z² at the wall — exact.
- Wall profiles b, d, d′ (Eq. wall_profiles): exact.
- Hankel representations Eqs. (hankel_B), (hankel_D): quadrature vs closed form for n = 2, 3, 4, 6 at two points, 1e-8.
- App. A velocities and all three strain components for n = 2–5, both kinds: exact. Own-sphere contributions
  (app_own_*) follow (coefficients n²−1 and n(n−2) checked by hand).
- Rotation Eq. (rotation), velocity and e_rθ: exact.
- Isolated sphere D_2 = −(3/2)aUf → Basset drag: verified.
- Brenner exact series: reproduces the "Exact" column of Table 3 (to 5e-6) — the "Present" column equals it.
- Cox–Brenner lubrication column of Table 3: reproduced.
- Point-force theory Eq. (pf_F1): reproduces all 16 point-force entries of Table 1 to 1e-5; single-sphere limits
  9/8 (Lorentz × Basset) and 3/4 (free surface) recovered.
- Slip lubrication: profile, flux factor g(h), f* = 1 (no slip), 1/4 (free surface, and one slipping surface as h/ℓ→0)
  verified; App. E extensional algebra verified.
- Table 8: all "Theory (20)" entries reproduced; the "Reynolds with slip" entries in the logarithmic regime are the
  asymptotic limit (a/6)(1/ℓ_s+1/ℓ_w)/f of Eq. (19), not the finite-gap rate. At δ = 1e-3 the finite-gap rate of
  Eq. (19) for βa/η = 10 is 1.949 (table: 1.986). **M** caption must say this; the conclusion (collocation exceeds
  Eq. (19)) is unchanged.
- Reciprocity of Tables 9–10: H12 a2 = H21 a1 to 1e-5 (rounding).
- Dimensions: every numbered equation checked; consistent. Image velocity Eq. (image): satisfies u = 0 and ∂u/∂z = 0 at
  the no-slip wall (hand check).
- Sign conventions: stream function convention (Eq. stream_cyl) consistent with App. A (checked).

No error found in equations or data. Limits verified: Basset, Brenner, Cox–Brenner, Lorentz, free surface, Lai–Keh
(via the paper's tables, not recomputed: the co-author's solver is not in the project).

## 4. Reverse outline (core sections)

Sec. 2 Formulation: (opening) several spheres + wall compete → (2.1) geometry, coordinates → Fig. 1 → (2.2) Stokes,
stream function, operator, stress → particle BC → wall BC → far field, slip-length meaning → (2.3) Basset drag →
dimensionless groups → Reynolds estimate.
  - **m** "low Reynolds number" used in 2.2 before Re is defined in 2.3: move the Re paragraph to the start of 2.2.

Sec. 3 Solution: (opening) mixed coordinates → (3.1) general solution → Gegenbauer → Hankel forms → profiles → X, Y,
σ → (3.2) evaluation and rotation → collocation equations → truncation and points.
  - **M** the decision to evaluate fields directly (no re-expansion) lacks its motivation (exact near-field, no
    addition theorems; costs one quadrature per coefficient per point). Add one sentence.

Sec. 4 Two-particle: (opening) → (4.1) force from Stokeslet, H_ij, R_ij, reciprocity, mobility → (4.2) point-force
theory, Table 1 → (4.3) lubrication with slip.
  - **M** 4.2–4.3 are asymptotic theories, not "specialization": the section title should say so.
  - **m** mobility Eq. (mobility) never used afterwards (unreferenced) — keep, but unnumbered.

Sec. 5 Validation: convergence (Table 2) → Brenner (Table 3) → Lai–Keh (Table 4), three spheres → free surface
(Table 5) → internal checks → Elasmi → summary table. Flow good.

Sec. 6 Results: opening + parameter table → 6.1 streamlines equal/unequal → wall distance equal/unequal → wall slip
equal/unequal → approach to contact + Table 8 → 6.2 spacing equal (+ Elasmi disagreement) → spacing unequal → size
ratio → 6.3 particle slip → slip of one sphere (two figs) → velocity ratio equal → Tables 6–7 → velocity ratio
unequal → Tables 9–10.
  - **M** 6.1 is long and mixes four questions (flow, wall distance, wall slip, contact). The approach to contact
    (Fig. 8, Table 8) is the paper's strongest result and is buried at the end of 6.1. Proposal: 6.1 "Flow structure
    and wall confinement" (Figs. 2–7), 6.2 "Near-contact resistance" (Fig. 8, Table 8), 6.3 "Pair interaction:
    spacing, size, slip and wall screening" (Figs. 9–16, Tables 6–7, 9–10). The paragraph-level results read as a
    catalogue of numbers; Pass 4 turns each subsection into main points (observation → mechanism → implication).
  - **m** each figure paragraph repeats the setup already in the caption.

## 5. Claim–evidence map

| Claim | Where | Evidence | Status |
|---|---|---|---|
| six figures for gaps down to 1e-3 radii | abstract, concl. | App. F criterion; M up to 196 | ok |
| reproduces Brenner, Cox–Brenner, Lai–Keh, point-force, lubrication | abstract | Tables 1–5, 8 | ok |
| −H12 reduced 23% at a1/z0 = 0.9 | abstract | Table 6, spacing 0.8 | **m** add "at (a1+a2)/d12 = 0.8" |
| farther sphere changes drag on nearer by < 2% at a1/z0 = 0.95 | abstract | Fig. 9 (1.9%) | ok |
| 1/δ, 1/(4δ), log regimes | abstract | Fig. 8, Table 8 | ok |
| Reynolds eq. underestimates by up to ×3 | abstract | Table 8: ratios 1.16–2.98 | ok |
| maximum of farther-sphere drag only when not larger | abstract | Fig. 10, only a1/z0 = 0.5, five size ratios | **M** abstract overstates: hedge "at a1/z0 = 0.5, for the size ratios computed" |
| near the wall the drag on the nearer sphere is almost independent of spacing, size **and slip** of neighbour | conclusion | spacing: Fig. 9; size: Fig. 5; slip: Fig. 14 is at a1/z0 = 0.5 only (3.4–9% change) | **M** no evidence for "slip" near the wall: drop it |
| "corrects an earlier boundary-integral estimate" | conclusion | converged monotone values vs Elasmi's Stokeslet-number sensitivity | **M** calibrate: "differs from … the difference is within the sensitivity of their results" |
| slip matters when slip length ≈ gap | results 6.1 | half-change points at two positions | ok as "suggests" (already hedged) |
| large sphere 2 "faces a larger part of the wall" | results | none | **m** keep as "may explain" (already hedged) |

## 6. Referencing

- 26 labels never referenced (lint). Section labels: harmless. Equations never referenced:
  eq:local_coordinates, eq:gegenbauer, eq:collocation_normal/_tangential, eq:resistance, eq:mobility, eq:pf_drag,
  eq:app_velocity, eq:app_strain, eq:app_hankel_fields, eq:app_legendre, eq:app_lub_profile, eq:app_lub_momentum,
  eq:app_convergence → reference where used, or leave unnumbered. **m**
- Figures: all cited before they appear and discussed (after the earlier fix). Captions self-contained. ok.
- Axes: every axis labelled; dimensionless; ok.
- Mixed cross-reference styles (\ref + \eqref + literal "Fig."/"Figure"/"Sec.") **M** → cleveref throughout.

## 7. Language and house style

- 31 sentences > 50 words (part are table rows); mean 33 words. **M** split the real ones in Pass 3.
- "very" (results.tex:247). **m**
- Lint "citation as subject" at results.tex:98, 200, 310: false positives ("as Chen and Keh [23] found"). ok.
- Bold: title and "Key words" in main.tex (front matter, allowed). ok.
- No theorem-like environments. ok.
- Bridging steps without justification:
  - two_particle.tex:12 "Only the Stokeslet coefficient contributes to the force" → add why: the other singular
    terms and all fields regular inside sphere i carry no net force (Happel and Brenner). **M**
  - two_particle.tex:33 "symmetric by the Lorentz reciprocal theorem, which holds with Navier slip" → add why: on a
    Navier surface the boundary integrand reduces to (1/β)(τ_rθ τ'_rθ − τ'_rθ τ_rθ) = 0. **M**
  - two_particle.tex:21 "Because the problem is linear in the velocities" → the boundary data are linear in U_i and
    the Stokes problem is linear. ok as is.
  - solution.tex:25 "general solution … that decays" → completeness of the representations (Happel and Brenner). **m**
  - two_particle.tex:56 "To leading order … F = F0 (1 − u/U)" → this is Faxén's law at leading order for a slip
    sphere. **m** say so.
- Well-posedness: not stated. **M** one sentence: Stokes problem with Navier slip (β ≥ 0) on bounded particles and a
  plane, decaying at infinity, has a unique solution (dissipation argument; Happel and Brenner).

## 8. Restructuring plan

Numbered sections stay 7 (lint counts the two unnumbered declarations; they stay as unnumbered back matter).

| Old | New |
|---|---|
| 1 Introduction (3 subs, guide points) | 1 Introduction (unchanged structure; contribution/organisation bullets updated) |
| 2 Mathematical formulation: 2.1 Geometry; 2.2 Governing eqs + BCs; 2.3 Dimensionless parameters | 2 Problem formulation: 2.1 Geometry and coordinates; 2.2 Governing equations and boundary conditions (Re paragraph moved here, well-posedness sentence); 2.3 Dimensionless parameters |
| 3 General analytical solution: 3.1, 3.2 | 3 Method of solution for a chain of spheres: 3.1 Representation and closed-form wall spectral functions; 3.2 Collocation on the particle surfaces; 3.3 Forces, resistance and mobility (moved from 4.1) |
| 4 Specialization to two particles: 4.1 forces; 4.2 point force; 4.3 lubrication | 4 Asymptotic limits: far field and near contact: 4.1 Point-force theory; 4.2 Lubrication with slip and extensional stresses |
| 5 Limiting cases and validation (3 subs) | 5 Convergence and validation (same 3 subs) |
| 6 Results and discussion: 6.1 flow + wall distance + wall slip + contact; 6.2 spacing and size; 6.3 mechanism and resistance | 6 Results for two spheres: 6.1 Flow structure and wall confinement (Figs. 2–7); 6.2 Near-contact resistance (Fig. 8, Table 8); 6.3 Pair interaction and wall screening (Figs. 9–16, Tables 6, 7, 9, 10) |
| 7 Concluding remarks (bullets) | 7 Conclusions (bullets, aligned) |
| Appendices A–F | unchanged; notation renames applied |

## 9. Candidate physical insights (Pass 4, blue \finding)

1. Wall screening of the pair coupling (−H12 down 23% identical, 35% for a2/a1 = 2 at a1/z0 = 0.9); mechanism:
   the wall image of each Stokeslet opposes the direct interaction (point-force Eq. pf_F1, fourth bracket).
   Not an artefact: Tables 6, 9 converged (M listed), reciprocal to 5e-7, trend also in the far-field theory.
   Support: Blake (1971) image system; Elasmi et al. (2003) proposed the screening.
2. Three near-contact regimes set by which surfaces slip, 1/δ → 1/(4δ) → ln(1/δ). Converged to δ = 1e-3, matches
   Eq. (19). Support: Vinogradova (1995), whose correction factor gives 1/4 for one slipping surface; Hocking (1973),
   logarithmic resistance with slip.
3. Extensional stresses of the plug flow add (1/3) ln(a/δ), so the Reynolds equation with slip underestimates the
   growth up to ×3. Evidence: Table 8 within 2%, bubble-pair data of Lai and Keh (0.494 vs 0.5). Support: search for
   the lubrication force between mobile-interface drops/bubbles (e.g. Davis, Schonberg and Rallison 1989) in Pass 4;
   otherwise \TODO.
4. Slip acts when the slip length is comparable with the gap (half-change at ℓ_w ≈ δ). Support: Vinogradova (1995)
   (transition of the film-drainage correction at h ~ b).
5. The maximum of the farther-sphere drag with spacing exists only if that sphere is not the larger one (a1/z0 = 0.5).
   Support: Elasmi et al. (2003) for equal spheres; hedge to the computed range.

## 10. Mathematical sufficiency (standards §1)

- Missing: well-posedness sentence; justification that only the Stokeslet carries force; reciprocity with slip (§7).
- Truncation: convergence criterion and Table 2 — sufficient. Collocation-point choice justified.
- Asymptotics: orders stated (O(ε²), O(1)); App. D gives the source of the O(ε²) error. Sufficient.
- What a referee cannot reproduce: the 𝒱, 𝒲, 𝒮 integrals are described, not written out — acceptable (they are
  App. C integrals with X, Y from Eq. XY); the solver itself is not provided (data availability statement covers it).
- Lubrication with extensional stresses (App. E): the cut-off L enters only the O(1) term; say so explicitly. **m**

## 11. Figure review

See `notes/figure_review.md` (all 16 valid). Quality (§4): the curves are the co-author's (25–45 computed points per
curve, plotted smoothly; no edges visible at print size); legends are inside the axes above the data and do not cover
curves; fonts readable at 0.8\textwidth; colours consistent across figures (same palette for the same parameter
family). Data CSVs are not available, so `rp.py curves` cannot run. Schematic (§5): no boundary-condition or equation
elements; contains the slip parameters as region properties (allowed) — ok.

## 12. Layout

`rp.py layout`: no overfull boxes, no oversized floats; two displays were split during the build. Table 8 and the
summary table fit the text width. ok.

## 13. Errors to fix in equations, data or figures

None in equations or data. Only the Table 8 caption (theory columns are asymptotic limits) and the notation
collisions of §1.

## 14. Questions for the author

Q1. Lubrication gap thickness: rename h(r) → χ(r) so that h is only a height above the wall (the gap h is
    conventional, but h_j is already the centre height)? Alternative: keep h for the gap and rename the heights h_j to
    H_j... (H is taken by H_ij) — recommend χ(r).
Q2. Section titles of the plan (§8), in particular splitting the Results into flow/confinement, near contact, pair
    interaction.
Q3. Abstract stays prose (it is the co-author's); the Conclusion stays bullets. Confirm.
