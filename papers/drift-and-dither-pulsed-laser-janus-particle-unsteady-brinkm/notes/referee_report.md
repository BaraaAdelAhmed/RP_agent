# Referee report (2nd draft) — 2026-12-07

Per the author's instruction no existing result was rerun (no `rp.py build`). Independent checks are new scripts
(`notes/checks/referee_checks.py` → `referee_checks.out`; the earlier `stresslet_force_sympy.py` and the 14 solver
tests stand). Only the figures affected by a major issue were regenerated (`make_figures.py fig_dither fig_stresslet
fig_map`; the map was replotted from its stored data, not recomputed).

## 1. Method sharpness
| # | Issue | Evidence | Severity | Response |
|---|---|---|---|---|
| 1.1 | Closed-form force and stresslet need an independent route | sympy traction integration (Stage 4); quadrature in tests | — | stands; no change |
| 1.2 | High-frequency limits Eqs. (Uwhigh), (Sinf) | referee_checks §4: relative error 1.3e-2, 1.3e-3, 1.3e-4 (U) and 6.0e-2, 6.0e-3, 6.0e-4 (S) at Ω_T = 1e2, 1e3, 1e4: first-order convergence, as the stated O(M⁻¹, Ω_T⁻¹) | — | rates added to the report; asymptotes now overlaid on Figs. 4a, 7a |
| 1.3 | Positivity of dissipation | §5: min Re[6π(1+Γ+Γ²/9)] = 18.9 > 0; Re Γ > 0 | — | uniqueness sentence (1st draft) is consistent |
| 1.4 | Convergence of the field series | Table III: N⁻³ᐟ² on the surface (4e-5 at N = 32→64), geometric off it (3e-7) | — | stands |
| 1.5 | Numbers read off a grid instead of root finding | DitherHalfOm 3.46 (grid) vs 3.447; KapCritLamZero 6 vs 5.43; KapCritLamThree 20 vs 19.3; KapAsym 10 vs 10.41 | minor | all recorded by root finding (3.45, 5.4, 19, 10.4) |

## 2. Physical soundness
| # | Issue | Evidence | Severity | Response |
|---|---|---|---|---|
| 2.1 | **Validity of the unsteady Brinkman model.** ωK/ν = εM²/(ηλ²), so the condition ωK/ν ≪ 1 stated in Sec. 2 means M ≲ λ. Figures at λ = 1 ran to Ω_T = 30 (ωK/ν ≈ 130), and the headline amplification (3.5×, onset Ω_T = 4.5, pusher fraction 0.41) was quoted at λ = 1, all beyond M = λ (Ω_T = 2.6), where |S_ω|/S_s is only 1.02. In the λ = 3 map panel the amplified region starts at Ω_T = 8.9 > 7.9 (M = λ); within M ≤ λ no κ ≤ 1000 gives more than 1.076. | referee_checks §1–3 | **major** | Validity stated as M ≲ λ with the dynamic permeability of Johnson et al. (1987); λ = 1 figures of inertia, material dither and material stresslet moved to the liquid (λ = 0), valid at every frequency; open circles mark M = λ on Figs. 4, 7; the map shades M > λ; flow-reach caption flags Ω_T ≥ 10 at λ = 3; finding 3 restated for liquids, with the gel removing it; abstract, conclusion, discussion, intro and title follow. |
| 2.2 | Stirring outlives swimming (finding 1) | λ = 0, valid at all Ω_T; mechanism (force-free mode, Stokes layer ∝ ω^{-1/2}) stated and cited | — | sound |
| 2.3 | Effusivity partition (finding 2) | classical diffusion-wave result | minor | cited Mandelis (2001); TODO removed |
| 2.4 | Puller–pusher alternation (finding 3) | now λ = 0: κ = 300 reaches 4.1 (onset Ω_T = 2.9, lead 32°, limit 6.7), κ = 20 reaches 1.91 (onset 3.3); β > 0.24, pusher fraction 0.42 | major → fixed | reframed; distinguished from Rohde et al. (2026) |
| 2.5 | No reversal of the particle | max |U_ω|/U_s = 1.0000 (quasi-steady limit); dissipative factors only attenuate | — | sound, calibrated wording kept |
| 2.6 | ε = 0.95 in Table I but Π = 1/7 uses εη = 1 | Π differs by 5 % | minor | stated in text; table gives ε = 0.95–1 |

## 3. Realistic parameters
a = 1 μm, water: Ω_T = 1 ↔ 23 kHz; Ω_T ≤ 30 ↔ ≤ 20 MHz (achievable with modulated or pulsed lasers, Khoshzaban et al. 2025).
K = 10⁻¹⁵–10⁻¹² m² (hydrogels; agarose permeabilities measured by Johnson & Deen 1996, now cited) → λ = 1–30;
Brinkman validity Ω_T ≲ λ/√Π (2.6, 7.9, 26, 79 for λ = 1, 3, 10, 30). κ: polystyrene 0.2, silica 2.3, oxide 20,
silicon ≈ 250 (k = 148 W/mK; 300 used). Rotational diffusion 6 s ≫ period. Reynolds 10⁻⁵, Péclet 10⁻⁵. The gel
results at M > λ were the only unphysical ones; now flagged or replaced.

## 4. Scoop check (rp.py search --year-from 2026, three queries)
New: **Rohde et al. 2026, Nat. Commun.** — switching synthetic swimmers between pusher and puller by patterned laser
heating. Closest new work; it uses spatial patterning, not temporal modulation of a uniform beam, and no porous medium
or thermal waves. Cited in the Introduction guide points, Sec. 5.1 and the conclusion. Truong et al. 2026 already
cited. Novelty claim holds.

## 5. Number consistency
All numbers in the text are \val macros from results/numbers.json; `rp.py numbers` reports no typed number except
the model constant 2.6 in γ ≈ 2.6κ (accepted). Abstract, conclusion and body use the same macros.

## 6. Reproducibility
Every figure is made by figures/make_figures.py (schematic.py, convergence.py); `make_figures.py <fig_function>`
now runs single figures; the map replots from figures/data/map.npz (`fig_map(recompute=True)` recomputes).
A full `rp.py build` was not run (author's instruction) — run it before submission.

## 7. Verdict
Before fixes: **major revision** (issue 2.1 undermines the gel interpretation of the headline result).
After fixes and re-check of items 1–6: **minor revision** — remaining: the full build, the term-by-term check against
El-Sapa et al., a radiation-pressure estimate, the biological-gel citation.
