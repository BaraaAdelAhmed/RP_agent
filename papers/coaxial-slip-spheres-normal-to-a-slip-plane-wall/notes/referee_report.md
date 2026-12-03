# Referee report (2nd draft) — "Wall screening and slip-controlled lubrication of coaxial slip spheres approaching a slip wall"

Reviewed as a severe referee for a fluid-mechanics journal (JFM / Phys. Rev. Fluids / J. Colloid Interface Sci.
level). The first verdict is on the 1st draft (versions/v1); the second, after the fixes, is at the end.

Severity: **fatal** (the result is wrong or unsupported), **major** (a referee would require it), **minor**.

## 1. Method sharpness

| # | Issue | Location | Evidence | Severity | Response |
|---|---|---|---|---|---|
| 1.1 | Every number came from one unpublished code; the figures were images extracted from the co-author's PDF and could not be regenerated. | all figures and tables | `rp.py build` = NOT REPRODUCED in draft 1 | **fatal** | Wrote an independent implementation (`code/solver.py`, log-domain spectral functions, composite Gauss–Legendre quadrature, column scaling). It reproduces the co-author's tables to every printed digit: Brenner column (3.2053903, 9.2533946, 21.58582), convergence table C1–C4 (7 digits), Lai & Keh unbounded pair, free-surface table, H tables, near-contact table. All figures and tables are now regenerated from it (`pipeline.txt`); the text says the results were confirmed by two independent codes. |
| 1.2 | Convergence study gave the truncation needed but not the rate, nor how M was chosen for the curves. | Sec. 5.1, Table convergence | – | major | Added the convergence-rate paragraph at the start of 5.1 (exponential for gaps ≳ 0.1a, algebraic as the gap closes); the curves use M = 12 + 8.5/√g (g the smallest gap over the smaller radius), capped at 290, checked against M + 20 at the end points (tolerance 2×10⁻⁶ for g ≥ 0.05, 10⁻³ at g = 10⁻³). Numerical details of App. F moved to Sec. 3.2. |
| 1.3 | Near contact (δ = 10⁻³a₁), is M = 270 enough? | Table nearcontact | single sphere: M = 240 gives 1002.32 against Brenner's 1002.35 | major | Table nearcontact recomputed at M = 270 and checked against M = 290; the scaled values change by < 0.1 %, well below the 1–2 % difference from the lubrication theory being tested. Stated in the caption/text. |
| 1.4 | Classical limits: Basset, Brenner, Cox–Brenner, free-surface equivalence, unbounded pair of Lai & Keh, point-force theory. | Sec. 5, Table pointforce | `tests/test_limits.py`, `tests/test_solver.py` (15 tests, all pass) | – | Verified with numbers in the tests; the point-force error is O(ε²), recorded as `\valPointForceErr`. |
| 1.5 | Perfect-slip pair at 2a/d₁₂ = 0.999 does not converge with M ≤ 300. | Sec. 5.2 | 2.559 → 2.503 for M = 240 → 300 | minor | Kept as a stated limitation (logarithmic near-contact singularity); the case is excluded from the figures. |

## 2. Physical soundness of the findings

| # | Finding | Expected from physics | Verdict | Response |
|---|---|---|---|---|
| 2.1 | Wall screens the coupling: −H₁₂ falls by 23 % (identical) and 35 % (a₂/a₁ = 2) between the unbounded fluid and a₁/z₀ = 0.9. | The image system of a Stokeslet normal to a no-slip wall decays as r⁻³ beyond a distance ~z₀, so the wall shortens the range of the interaction; the far-field Eq. (pf_F1) gives the image term opposing the direct one. | sound | Numbers now come from `figures/data/H_equal.csv` and `H_a2.csv` through `\val` macros; reciprocity H₁₂a₂ = H₂₁a₁ checked to 10⁻⁶ in `tests/test_solver.py`. |
| 2.2 | Near-contact regimes 1/δ, 1/(4δ), ln(1/δ). | Reynolds lubrication with slip (Hocking 1973; Vinogradova 1995): a no-slip surface on one side gives 1/(4δ) when the other slips; both slipping removes the 1/δ term. | sound | Lubrication asymptotes now drawn on Fig. contact(a,b); the regime map (c) shows where each holds. |
| 2.3 | Extensional (1/3)ln(a/δ) term when both surfaces slip. | Plug flow in the gap is extensional; the normal-stress contribution is of the same logarithmic order as the shear contribution (cf. Davis, Schonberg & Rallison 1989 for mobile interfaces). | sound | Checked against the bubble-pair data of Lai & Keh (0.494 vs 0.5) and Table nearcontact (within 2 %). |
| 2.4 | Maximum of the drag on sphere 2 with spacing near the wall. | Competition between the wall resistance (rising as sphere 2 approaches the wall) and the shielding by sphere 1. | sound | Location and height now taken from the data (`notes/behaviour_changes.md`). |
| 2.5 | Wall slip acts when ℓ_w ≈ gap. | The slip condition enters through σ(k) = 2/(1 + 2ℓ_w k); the gap selects k ~ 1/δ. | sound | – |
| 2.6 | The draft claimed the formulation holds for chains of any length but showed only pairs near the wall. | – | major | Added the three-sphere chain near a no-slip wall (Sec. 6.2 and Conclusions): the drag on the sphere next to the wall changes by `\valChainChange` % when the third sphere is added, while the middle sphere loses a third of its drag; consistent with Finding 2.4. |

## 3. Realistic parameters

| # | Issue | Severity | Response |
|---|---|---|---|
| 3.1 | Stickiness ranges were not related to measured slip lengths. | major | Added a paragraph to Sec. 2.3: slip lengths of 10–100 nm on smooth hydrophobic surfaces (Neto et al. 2005; Lee, Choi & Kim 2008), tens to hundreds of μm on superhydrophobic walls (Rothstein 2010), and Knudsen-number-based values for aerosols (Sharipov 2003). For particles of 1–10 μm this gives βa/η ≈ 1–10³ for hydrophobic particles, β_wa/η ≈ 0.01–1 for superhydrophobic walls and 10–150 for aerosols; the figure ranges (0.01–10³) cover them. |
| 3.2 | Validity of Stokes flow and continuum slip near contact. | minor | Gaps down to 10⁻³a correspond to 1–10 nm for 1–10 μm particles, where the slip length itself is comparable; stated as a limitation of the continuum model in Sec. 2.3. |

## 4. Scoop check (OpenAlex / arXiv, 2025 onwards)

No work on a chain of slip spheres moving normal to a slip wall was found. Closest, already cited: Lai & Keh (2026,
unbounded slip-sphere chains), Chen & Keh (2025, one slip sphere between slip walls). Found and judged not necessary to
cite (different geometry): Chou & Keh (2025, composite sphere parallel to walls); Zhou, Vlahovska & Miksis (2025, slip
particle at a gas–liquid interface). The novelty claims still hold.

## 5. Number consistency

Every number quoted in the abstract, the conclusion and the screening/vortex/chain statements is now a `\val` macro
recorded by `code/record_numbers.py` or `code/compute_tables.py` (`results/numbers.json`). The remaining hand-typed
numbers in the results prose were checked against `figures/data/*.csv` (`notes/behaviour_changes.md`).

## 6. Reproducibility

`pipeline.txt` regenerates every figure (`code/compute_curves.py`, `code/streamlines.py`, `code/make_figures.py`) and
every table body (`code/compute_tables.py` → `tables/*.tex`). `rp.py build` result: see `notes/draft2_report.md`.

## 7. Verdict

- **Draft 1:** major revision (1.1 fatal for a journal that requires reproducible data; 1.2, 1.3, 2.6, 3.1 major).
- **Draft 2 (after the responses above):** minor revision. The remaining minor items are the perfect-slip pair at
  2a/d₁₂ = 0.999 (stated limitation) and the continuum limit at nanometre gaps (stated).
