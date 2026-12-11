# Second draft: report

Open this first, then `main.pdf` (29 pages, compiled here with TeX Live: no LaTeX errors, no undefined
references, no overfull boxes after splitting two appendix equations, eq:app_state and eq:app_corner_if, onto two
lines; a duplicate keywords line left over in `main.tex` was removed).

Snapshot of the state before draft 2: `versions/v3/`. Word diff against it: `notes/draft2_word_diff_v3.txt`
(for a highlighted PDF: `latexdiff --flatten versions/v3/main.tex main.tex > diff.tex`).

## 1. Referee verdict

- **Before: major revision.** No independent check at large α while real media have α ≫ 10; no convergence rate;
  no realistic-parameter mapping; one causal claim too strong. Full report: `notes/referee_report.md`.
- **After, with items 1–6 re-run: minor revision.** Remaining minor points (stated in the paper as limitations):
  β_s < 0 admissible on numerical evidence only; location of the slip maximum approximate (4 α values); no
  experimental comparison exists for this geometry.

## 2. Issues and responses

| Issue | Severity | Response |
|---|---|---|
| No independent check at large α; results stop at α = 10 with the drag still rising | major | New leading-order Darcy analysis (`code/asymptotics.py`; cross-check `notes/checks/check_darcy_limit.py`): f_n/(λα²) → 1/18, f_p/(λα²) → 0.0304. The solver extrapolates to these within 1.9 %. New §4 paragraph, eq:darcy_parallel, eq:darcy_limits, fig_asymptotics. |
| Wrong claim: "the interface becomes a nearly impermeable plane" at large α | major (error) | Removed. Darcy flow crosses the interface at O(U); the pressure, not the velocity, is fixed there. Rewritten in §4 and §5.1. |
| Half-sum finding ("partially resisting wall") mis-explained | major | Rewritten with two origins: normal-translation excess is an O(1/α) Brinkman-layer effect (half-sum exact at leading order); the parallel deficit is pressure relief, starting at α = 3.42 and reaching 45 % as α → ∞. |
| No convergence rate / error budget | major | fig_convergence (log axes, 6 cases, N_r^−3 reference); rates stated in §4; production error ≤ 0.23 %. |
| No realistic parameters | major | §6.3 paragraph: agarose gels (Johnson & Deen), fibre networks (Jackson & James), sand beds (Nield & Bejan), effective viscosity (Martys et al.), slip lengths (Lauga et al.). |
| Exchange-eddy claim too strong (finding 5) | minor | Weakened to "suggests … contributes". |
| Rolling crossover only at one λ | minor | Regime map over 11 values of λ (fig_regime). |
| Typed number "1.5" in a caption | minor | Replaced by `\valJumpPtAlpha`. |
| Scoop check | — | No bisected permeable-interface study since 2025; Faltas et al. 2026 (Chin. J. Phys.) added as recent related work. Novelty claim holds. |
| Number consistency | — | Every quoted number is a `\val` macro from `results/numbers.json`; three stale NaN records from a first regime run were removed. |

## 3. The 5 strongest points and where they appear

(Details: `notes/strongest_points.md`.)

1. **Interaction across the interface is leading order** (up to 32.3 % at α = 10; 45 % parallel deficit as α → ∞,
   by pressure relief). Abstract, keywords, Introduction, §5.3 (finding), §4 Darcy paragraph, fig_halfsum,
   fig_asymptotics, fig_streamlines_par, Conclusion, title ("pressure relief").
2. **Full resistance matrix by an exact two-medium Green's function, independently checked at large α.** Abstract,
   Introduction, §3–§4, tab:limits, fig_convergence, fig_asymptotics, Conclusion.
3. **Rolling along the more resistive medium, with a mapped crossover** α_c = 9.41, 3.30, 0.44 for λ = 0.3, 0.5,
   0.9, α_c ≈ 4.3(1 − λ). Abstract, §6.1, fig_p6, fig_regime, Conclusion, title ("rolling").
4. **Anisotropic diffusion, reversed by β_s = 1** (D_n/D_p from 0.647 to 1.110). Abstract, §6.1, fig_p7,
   Conclusion, title ("anisotropic mobility").
5. **Integrable corner singularity** (ν < 1, finite force without slip; sets the N_r^−3 rate). Abstract, §2,
   Appendix B, fig_convergence, Conclusion.

## 4. Title and keywords

- **Old:** "Mobilities of a slip sphere bisected by a permeable fluid--porous interface".
- **New:** "A slip sphere bisected by a fluid--porous interface: pressure relief, rolling and anisotropic mobility".
  It keeps the system and names the three physical effects of points 1, 3 and 4. Other candidates are in
  `notes/title_options.md` (`rp.py tidy` removes comment blocks from `main.tex`, so they are kept there).
- **Keywords** (after the abstract, general to specific): Stokes flow; Brinkman equation; fluid--porous interface;
  particle at an interface; slip boundary condition; stress-jump condition; method of fundamental solutions.

## 5. Changes of behaviour

Full table with verification and every place stated: `notes/behaviour_changes.md`. Main ones:
- Parallel half-sum ratio: maximum +6.2 % at α ≈ 1.1, crosses 1 at α = 3.42, tends to 0.546 (pressure relief).
- Normal half-sum excess: peaks 22.6 / 14.9 / 8.7 / 3.2 % at α = 3.7 / 2.9 / 2.6 / 3.1 for λ = 0.5 / 1 / 2 / 5;
  vanishes as α → ∞.
- Scaling change O(α) → O(α²) with the Darcy limits (fig_asymptotics).
- Rolling sign change α_c(λ) (fig_regime); Darcy-dominated loading (porous share 0.9) at α = 7.2 (λ = 2), 2.6 (λ = 5).
- Anisotropy reversal maximum 1.110 at α = 0.51 (β_s = 1); minimum 0.56 near α ≈ 6.6 (β_s = −1).
- Darcy friction overtakes viscous dissipation at α = 4.5 (normal translation).
- λ = 5 ripple near α = 3: a discretisation artefact at the change of N_r, inside the error budget (stated).

## 6. Figures

- **Added (4):**
  - fig_asymptotics (§4): solver vs Darcy limits, linear in 1/α.
  - fig_convergence (§4): error analysis on log axes.
  - fig_regime (§6.1): (λ, α) regime map, rolling crossover and Darcy-dominated loading.
  - fig_streamlines_par (§6.2): 4-panel streamlines of parallel translation, α = 0.1, 1, 3, 10; shows liquid
    leaving the matrix ahead of the sphere and re-entering behind it, the pressure-relief mechanism.
- **Merged or removed:** none; the parametric set (fig_p1–p8) already covers each coefficient against α, β, λ, β_s.
- Physics review of each new figure: `notes/figure_review.md`. Accepted visibility warnings are listed there.

## 7. References

Added through `rp.py addref` (all confirmed by DOI):
- johnson1996hydraulic (agarose permeability), jackson1986permeability (fibre networks), nield2017convection
  (permeability of granular beds), martys1994computer (effective viscosity), lauga2007microfluidics (slip lengths),
  faltas2026oscillations (recent related work, from the scoop check).
- Removed: none. Every entry is cited and has a DOI (`rp.py cites`). Citation wording follows the house style.

## 8. Mathematics moved to appendices

None. The new Darcy derivation is short (two displayed equations) and stays in §4. The two appendices are unchanged
(ring Green's function; local flow at the contact circle). `rp.py lint` suggests merging Appendix B (≈6 equation
rows) elsewhere; it is kept separate because it is one self-contained derivation on a different topic.

## 9. Self-overlap

`rp.py overlap` against the other projects in `papers/` and the three PDFs in `inputs/prior/` (O'Neill et al. 1986,
Faltas et al. 2021, Faltas et al. 2026): first run 7 runs of 12+ words (largest share 0.9 %, all in the problem
formulation and analysis); all rewritten. Final run: **CLEAN**, 0 runs. No figure or table is reused from an earlier
paper, so no permissions are needed.

## 10. Reproducibility

`rp.py build`: **REPRODUCED** — every script and figure regenerated from scratch, all recorded numbers consistent, LaTeX checks clean (`notes/build_report.md`). The 69 visibility warnings are the accepted ones listed in `notes/figure_review.md` (discrete solver points, and curves whose coincidence is the result).

## 11. For the author to check

- Whether presenting λ > 1 as typical of real media (Martys et al.) is acceptable to you; λ = 0.5 is kept as a
  theoretical bracket.
- The permeability ranges quoted from Nield & Bejan and Johnson & Deen (§6.3) against the editions you use.
- There is no experimental comparison: no measurements exist for a bisected particle at a permeable interface. A
  referee may ask; the rolling and anisotropy predictions are offered as experimental tests.
- The heuristic explanation of the linear law α_c ∝ 1 − λ (§6.1) is a scaling argument, not a derivation.
- The blue `\finding` highlighting is still on; switch it off with `\showfindingsfalse` in `main.tex` before submission.
- Compile and look at every page (float placement of the four new figures).


## 12. After the author's review of the PDF

- **Fig. 2 (Darcy-limit approach, now Fig. 3) redrawn.** The porous-hemisphere coefficient scaled by λα² depends on
  λ by less than 2.4 %, so its four curves coincided for any choice of λ. The figure now shows the whole-sphere
  coefficients, which separate clearly (the clear half adds a term decaying as 1/(λα²)) and converge to the Darcy
  limits, with the porous half for λ = 1 as one reference line. Caption and §4 sentence updated.
- **Three figures added (author's choice from the candidate list):**
  - fig_corner (§2): corner exponent ν(λ) over 10⁻³ ≤ λ ≤ 10³; ν → 0.405 as λ → 0, ∞, so the stress exponent never
    falls below −0.595: the force is finite for every viscosity ratio (supports strongest point 5).
  - fig_pressure_par (§6.2): pressure field of parallel translation for α = 0.1, 1, 3, 10 plus the interface pressure;
    the largest interface pressure falls to 0.39 of the sphere maximum at α = 10 (supports strongest point 1).
  - fig_stressjump_aniso (§6.1): D_n/D_p on a fine β_s grid for α = 0.3, 1, 3, 10; isotropy at β_s = 0.09 and 0.29 for
    α = 0.3 and 1; the stress jump changes K_p^t by tens of per cent and K_n^t by under 2 % (supports point 4).
- New scripts: code/corner_curve.py, code/pressure_par.py, code/sweep_stressjump_fine.py and their figure scripts,
  all in pipeline.txt. Physics review of each in notes/figure_review.md.
