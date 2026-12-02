# Referee report (2nd draft) — "Thermophoresis of two dissimilar aerosol spheres side by side with
# thermal-stress slip" (1st draft, snapshot versions/v1)

Reviewer stance: find what is wrong. Checks are scripts in `notes/checks/` with saved outputs.

## 1. Method sharpness
| # | Issue / check | Evidence | Severity | Response |
|---|---|---|---|---|
| 1.1 | **Independent re-derivation of the temperature solver.** Exact bispherical solution for two perfectly conducting spheres in a transverse field (k* → ∞, no jump) compared with the collocation field at exterior points. | `check3_bispherical.py`: with the 1st-draft solver, **d = 2.05 failed by up to an order of magnitude and d = 2.2 by 1.7e-4** (k* = 1e9). Cause: the thermal least-squares system was not equilibrated, so the flux rows (∝ k*) swamped the jump rows. | **major** | **Fixed** in `tp_pair.py` (row and column equilibration). Now agreement 1e-8–1e-9 at all points, d = 2.05–3. Impact on the paper: recomputed the most exposed cases (k* up to 1000, s up to 0.995, doublets) — identical to 6 digits, so no published number changes; the fix matters only for k* ≳ 1e5 and makes metals safe. |
| 1.2 | Lorentz reciprocity and positive dissipation of the slip resistance matrix. | `check4`: max\|R − Rᵀ\|/max\|R\| = 7e-16 – 7e-10; all eigenvalues negative. | — (passed) | Reported in Sec. 4 and the Conclusion. |
| 1.3 | Convergence rate with N; error budget. | `check4`: exponential, rates 0.46, 0.18, 0.086 per term at s = 0.9, 0.99, 0.999; with N = 40/80/120 used for s < 0.9 / < 0.98 / ≥ 0.98 the truncation error of plotted velocities is < 1e-7 (relative). | minor (no figure) | New Fig. convergence (log axes, U, Ω, S₁₁) in Sec. 4. |
| 1.4 | Isolated-sphere formula re-derived symbolically. | `check1_single_sphere.py`: difference 0. | — | — |
| 1.5 | Hessian transfer between frames (needed for the C_h term) vs direct chain rule. | `check2_hessian_transfer.py`: 7e-8. | — | — |
| 1.6 | Classical limits with numbers: isolated sphere (10 digits), Jeffrey & Onishi (4 digits to s = 0.999), far field (error ∝ d^-6), exact insulator result (1e-10). | Tables I–IV, Fig. farfield. | — | — |
| 1.7 | **The insulator non-interaction was numerical only**; the argument in the text was a sketch. | Sec. 5.1 (1st draft). | **major** | **Proved** in new Appendix E: potential flow ψ = −βΘ satisfies every condition; the result holds for any number/arrangement of spheres with common C_s, C_h, C_m* (any shapes when C_m = 0); the velocity (C_s + C_m*C_h)/(1 + 2C_m*) matches the computed 1.29375 exactly. |

## 2. Physical soundness of the findings
| Finding | Expected from physics | Verdict |
|---|---|---|
| Insulators do not interact | Morrison/Reed–Morrison analogue; now proved | sound |
| C_h near-field effect, gap-side slip redistribution | curvature responds to the neighbour's higher multipoles; vanishes in the far field by Eq. (34) | sound (mechanism stated, converged) |
| Opposite migration of dissimilar pairs; lowered threshold | follows from Eq. (U0N) sign change plus the neighbour's backflow −½U_j(a/d)³ | sound |
| Far-field law, O(d^-6) | single reflection; degree ≥ 2 slip exerts no force; Faxén correction zero for potential flow | sound (verified to 4 decades) |
| Rotation ∝ d^-7 | surface-gradient slips exert no torque; stresslet reflection | sound |
| Doublet slower than free pair | suppressed counter-rotation raises resistance | sound |
| Coefficient trends | 1 + 2C_m* factor; jump reduces effective conductivity; linear in C_h | sound (match closed forms) |

## 3. Realistic parameters
| Issue | Severity | Response |
|---|---|---|
| Dimensionless ranges not mapped to real aerosols; validity of Re, Pe, Epstein number not quantified. | **major** | New paragraph in Sec. 4: air at 300 K, Kn = 0.01–0.1 ↔ a = 0.7–7 µm; E∞ = 10³–10⁵ K/m; velocity scale 0.05–5 mm/s; Re, Pe, E∞a/T₀ < 1e-3; doublet rotation time 4–400 ms. k* ranges given; **a handbook citation for particle conductivities is left as a TODO for the authors.** |
| C_h = 3 unsupported. | **major** | Cited: C_h between 1 and 3 (Chang & Keh 2012, as summarized by Loesche & Husmann 2016, verified verbatim); C_h = 3 is the upper value, C_h/C_s = 1 the authors' own choice in Faltas et al. 2025, both shown. |
| Curves with ℓ/a₂ = 0.2 (λ = 0.25; doublet λ < 0.5). | minor | Already flagged in the text and shaded in the doublet figure. |
| Coefficient values attributed to Keh & Chen / Chang & Keh without verification. | minor | Re-attributed to Talbot et al. (1980) and Faltas et al. (2025). |

## 4. Scoop check (searches q22–q25, ≥ 2025, plus web search)
No two-sphere (or multiparticle exact) thermophoresis analysis with thermal-stress slip found since the novelty
report. New relevant work: Chen & Keh 2026 (cell model, already cited); Jansen et al. 2025 (transition-regime force
measurements, now cited as the boundary of the slip-flow model). **Novelty claim holds.**

## 5. Number consistency
`check5_numbers.py`: 16 headline numbers of the abstract/conclusion recomputed from the cached data and closed forms;
all agree. One rounding fixed: doublet translation ratio 2.68 was printed "about 2.6" → 2.7.

## 6. Reproducibility
All figures and tables regenerate from `figures/make_figures.py`, `figures/param_figures.py`,
`figures/review_figures.py`, `figures/table_conv2.py`, `figures/schematic.py` (data cached in `figures/data/`).

## 7. Verdict
- Before (1st draft): **major revision** (unequilibrated thermal solver for large k*; insulator result unproved; C_h
  and parameter ranges unsupported; no error-analysis figure).
- After the fixes and the re-run of items 1–6: **minor revision** — remaining items are a handbook citation for
  conductivities, the Introduction prose, and the two-column typesetting of Appendix B.
