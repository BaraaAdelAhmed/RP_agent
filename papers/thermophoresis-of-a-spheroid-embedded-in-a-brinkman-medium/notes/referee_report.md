# Referee report (2nd draft, 2026-12-07)

Constraint from the author: no existing results were rerun. New checks read only the saved data in `figures/data/`
and `results/`, or use closed forms (`notes/checks/draft2_checks.py` → `draft2_checks.json`).

## Verdict before revision: major revision
## Verdict after revision: minor revision (re-check of items 1–6 below; remaining items are author checks, not flaws in the method)

| # | Location | Issue | Severity | Evidence | Response |
|---|---|---|---|---|---|
| 1 | Formulation, assumption 3; Results tab:params | **Inconsistent regime.** The particle must pass between the fibres (spacing > 2b), yet the Brinkman equation is a continuum on the particle scale. In a sparse fibre array the screening length is comparable with the fibre spacing, so α ≲ 1 for aerosol filters, while results are shown up to α = 30. | major | Howells (1974), Durlofsky & Brady (1987): Brinkman is the ensemble-averaged model, valid for solid fraction < 0.05 | Assumption 3 rewritten on the effective-medium basis, with both references added. Realistic range α ≤ 1 stated; α ≳ 3 described as the asymptotic trend for matrices finer than the particle (nanofibre, aerogel). |
| 2 | Results, coupling | **Magnitudes at realistic α missing.** The headline coupling is large only at α ≳ 3. | major | Saved fig04 data: χ=0.6/1.6 at 1.036/0.931 of the sphere at α=1, 1.144/0.808 at α=3. Closed form: U1/U0 = −0.105 (α=1). fig10: k*=10 coefficient −0.195 → −0.211 for α 0 → 1 | Magnitudes added in the text; the abstract and conclusion are reframed (Stage 3). |
| 3 | Results, validation | **Convergence-order claim was weak.** The fitted slopes were 3.24 (oblate) and 2.41 (prolate), and the text attributed the excess to the fourth-order term without proof. | major | Two-term fit c3\|ε\|³ ± c4ε⁴: c3 = 1.6347e-3 / 1.6352e-3 (identical on both branches), c4 = +0.0215 / −0.0238, misfit < 1% | Text replaced with the fit. This proves third-order convergence (sign structure as required). |
| 4 | Formulation, eq:slip | **Sign of C_h unconfirmed** against Li & Keh (2017). | major (author check) | U* is exactly linear in C_h* (ChNonlin ~ 3e-16), so a sign flip only mirrors fig09; defaults use C_h* = 0 | Kept as \TODO. The author must check the sign against Li & Keh / Sone. No other result depends on it. |
| 5 | Appendix, eq:app-drag | **Free-particle drag** (α²/9) differs from the commonly quoted α²/3. | minor | Independent sympy derivation `notes/checks/sphere_drag.py`; the force formula agrees with the traction integral in the collocation | Kept with Neale et al. as the contrast. A web check (Daddi-Moussa-Ider & Vilfan, JFM 2025) did not state the formula. The author should add a published confirmation (e.g. Hill & Saville or Allison, gel electrophoresis) and check Faltas & Ragab's force balance. |
| 6 | Physical soundness of findings | Darcy exponent; added-mass mechanism and Morrison invariance; shape not size; conducting selectivity; drag | — | Each is explained by a stated mechanism: the added-mass law was verified to 1.6e-7; the limits were checked in sympy (draft 1). Conducting selectivity: U1 at k*=1 is the largest (−0.25 at α=0), consistent with short-circuiting | Sound. The conducting-selectivity finding concerns the prolate/oblate velocity ratio (1.09 → 2.07 at α = 0.5 for k* from 0.01 to 1000). It was qualified as "in relative terms", because the absolute coefficient U1 peaks near k* = 1. |
| 7 | Scoop check | Searches `--year-from 2026` (2 queries) | — | Nothing on non-spherical thermophoresis in porous media | The novelty claim holds. |
| 8 | Number consistency | All quoted values use \val macros from results/numbers.json. The new values are traced to draft2_checks.json | — | `rp.py numbers` mtime warning only (rebase artefact) | OK |
| 9 | Reproducibility | pipeline.txt regenerates every figure; the build was REPRODUCED in Stage 4 of the research-paper skill | — | Not rerun, at the author's request | OK |

## Convergence / error budget
Collocation: N = 40, N_c = 3N. The relative change from N = 40 to 48 is ≤ 5.2e-6 (tables/convergence.tex, worst case). The perturbation error is c3|ε|³ with c3 = 1.6e-3 near the sphere. The expansion is within 1% of the collocation for 0.8 ≤ χ ≤ 1.25 at α ≤ 2. The plotted quantities therefore carry a numerical error < 1e-5, well below the line width.

## Addendum: after reading Faltas & Ragab (2019), supplied by the author
- **Item 4 (C_h sign): RESOLVED.**
  - Their slip condition (eq. 21) has −C_m C_h ∂_r(r⁻¹∂_θT), opposite to our first-draft sign.
  - The paper now uses their convention: −Ch* in eq:slip, with Ch* = C_mC_hℓ/(C_s b).
  - The code entry points (solver.solve, perturbation.velocity) flip the sign, so a future build reproduces the new convention.
  - The saved Fig. 9 data were converted exactly as U_new(c) = 2U(0) − U_old(c), since U* is linear in Ch* to 3e-16. The slopes ChSlopeLow/High were negated.
  - The validation case (Fig. 2) is labelled Ch* = −0.1 (test value), and the code was changed to match.
  - Physical check: in the new sign a conducting particle reverses at Ch* ≈ 0.24 (thermal-stress-slip negative thermophoresis).
- **Item 5 (drag): RESOLVED.**
  - Faltas & Ragab use the moving-body force formula (their eq. 31), and their drag (eq. 41) is the α²/9 value.
  - There is no discrepancy with earlier sphere results. The appendix statement is no longer a "finding"; it credits them.
- **New validation.** eq:U0 equals their eq. (36) identically (sympy difference = 0; notes/checks/faltas2019_compare.py). This is the published-data comparison for χ = 1.
- **Novelty adjustment.** The force formula, free drag and Darcy scalings are prior work (their eqs. 31, 37, 41) and are now credited. Strongest points 4 and 5 were replaced (see strongest_points.md).
- Verdict unchanged: **minor revision**.
