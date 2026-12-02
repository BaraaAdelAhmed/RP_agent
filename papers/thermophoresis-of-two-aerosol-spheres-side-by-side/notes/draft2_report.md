# Second draft — report (2026-12-02)

Snapshot before this pass: `versions/v1/`. Word diff: `notes/draft1_word_diff_v1.txt`. Referee report with the
response to every issue: `notes/referee_report.md`. Strongest points: `notes/strongest_points.md`. Figure plan:
`notes/figure_plan.md`.

## Author's requests
- Schematic width 0.7\linewidth — done.
- Sections numbered 1, 2, 3, … (subsections 2.1, …; appendix subsections B.1, …) — done in `main.tex`.
- All subsections of Section 4 combined — Section 4 is now one block (parameters, validation, convergence).

## Referee verdict
- Before: **major revision**. After fixes and re-checks: **minor revision** (remaining: handbook reference for particle
  conductivities, Introduction prose, two-column typesetting of Appendix B).

## Issues and responses (details in referee_report.md)
1. **Thermal solver not equilibrated for large k*** (found by the new exact bispherical check): fixed (row/column
   scaling in `figures/tp_pair.py`); bispherical solution now reproduced to 1e-8–1e-9; all published values
   unchanged to 6 digits (k* ≤ 1000).
2. **Insulator non-interaction only numerical** → proved in new **Appendix E** and generalized (any number and
   arrangement of spheres with common C_s, C_h, C_m*; any shapes when C_m = 0).
3. **C_h = 3 unsupported** → cited range C_h = 1–3 (Chang & Keh 2012, summarized by Loesche & Husmann 2016, verified
   verbatim).
4. **Realistic parameters** → new paragraph in Sec. 4 (air, Kn ↔ radius, E∞, velocity scale, Re, Pe, Epstein number,
   rotation time 4–400 ms); **TODO: handbook reference for particle conductivities**.
5. **Error analysis** → new Fig. convergence and the bispherical and reciprocity checks reported in Sec. 4.
6. Number consistency: 16 headline numbers recomputed (`notes/checks/check5_numbers.py`), all consistent; doublet
   ratio corrected from "about 2.6" to 2.7.
7. Scoop check: no competing work; Jansen et al. (2025) and Zheng (2002) added.

## The 5 strongest points and where they appear
| Point | Abstract | Body | Captions | Conclusion | Intro contributions |
|---|---|---|---|---|---|
| 1 Exact non-interaction of insulators | ✓ | Sec. 5.1 (`\finding`), App. E | Figs. cm, ch | ✓ (first bullet) | ✓ |
| 2 C_h in the near field and dissimilar pairs; neighbour-shifted threshold | ✓ | Secs. 5.1–5.2, 6.1 (regime map, `\finding`) | Figs. identical, contrast, map | ✓ | ✓ |
| 3 Far-field law O(d⁻⁶), Ω ∝ d⁻⁷ | ✓ | Sec. 3.2, 6.3, App. D | Fig. farfield | ✓ | ✓ |
| 4 Validated collocation method | ✓ | Sec. 4 | Fig. convergence, Tables II–IV | ✓ | ✓ |
| 5 Coefficient maps and the doublet | ✓ | Secs. 6.2–6.3 | Figs. cm, ct, ch, doublet | ✓ | ✓ |

## Title
- Old: "Thermophoresis of two dissimilar aerosol spheres side by side with thermal-stress slip".
- New: **"Thermophoresis of aerosol sphere pairs with thermal-stress slip: non-interacting insulators and
  counter-moving conductors"** (13 words). Reason: it names the system and the physics and states the two headline
  results (strongest points 1 and 2). The old title is kept in the comment block of `main.tex`.

## Figures
- Added: Fig. convergence (error analysis, log axes).
- Replaced: Fig. map panel (a) — the closed-form isolated-sphere ratio became the regime map of migration
  directions in the (k₁*, k₂*) plane, which revealed the neighbour-shifted reversal threshold (32 vs 54).
- Kept: all others (the coefficient figures were requested by the authors; the 4-panel temperature/streamline
  figure satisfies the field-visualization requirement; Fig. farfield is the asymptotic-vs-exact overlay; Table II is
  the comparison with published exact data).

## References
Added: Loesche & Husmann (2016) (C_h range), Zheng (2002) review, Jansen et al. (2025) measurements. Coefficient values
re-attributed to Talbot et al. (1980) and Faltas et al. (2025). All 28 entries are cited and have DOIs.

## Mathematics moved to appendices
Velocity components, pressure and tractions of the basis fields (Eqs. ur–Prp) → Appendix C; frame-transfer formulas
(Eqs. utransfer, Ptransfer1–2) → Appendix B.3 (numbered there); the body keeps the representation, the boundary
conditions and pointers. New Appendix E (proof). Each appendix opens by saying what it establishes.

## For the authors to check
1. Handbook reference for the particle conductivities (Sec. 4, the only `\TODO`).
2. Introduction prose from the guide points (contributions now list the five strongest points and state the overlap
   with Keh & Chen 1996 openly).
3. Appendix B long displays in a two-column format (fit the single-column PoF manuscript).
4. `\showfindingsfalse` before submission.
