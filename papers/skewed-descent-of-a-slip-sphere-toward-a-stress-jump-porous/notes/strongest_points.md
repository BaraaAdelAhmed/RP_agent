# The 5 strongest points (2nd draft, 2026-12-08), ranked

All survive the referee review in `notes/referee_report.md`. Numbers are recorded macros.

1. **A stress-jump Brinkman bed acts on a nearby drop as a displaced impermeable wall.** For the normal motion the
   equivalent wall lies c_n/α below the surface with the single value c_n = `\valCNormal` (collapse of drops and slip
   solids over α = 1–30 to within `\valCollapseErr` %); for the tangential motion it lies about one shear slip length
   ℓ_s = η²/[α(1+ση)] below it (c_t/(αℓ_s) = `\valCtRatioMin`–`\valCtRatioMax`).
   Evidence: Fig. effective_gap, Eq. slip_length, dissipation budget (Fig. dissipation: the bed absorbs
   `\valBedShareN` % of the normal power at ε_c but `\valBedShareT` % of the tangential).
   New: Goren (1979), Ramon et al. (2013) and Rebouças & Loewenberg (2021) give finite contact forces for normal
   approach to permeable walls but no equivalent-wall rule; Beavers & Joseph (1967) give a slip length for shear over a
   bed, never tested against a particle resistance. Why it matters: turns the classical wall results
   (Brenner, Cox & Brenner, Goldman et al.) into bed results.
2. **The landing angle is a property of the bed, and the delay before contact separates into a drop factor and a bed
   factor.** At θ = 45°, φ_0 = `\valPhiCAlphaOne`° over α = 1 against `\valPhiCWall`° at a wall, nearly independent of κ;
   ΔT ≈ ΔT_wall Λ_d(κ) Λ_b(α) within `\valSepErr` % and linear in κ/(1+κ) within `\valLinErr` %. Robust to the cut-off
   on permeable beds (ε_c = 0.1: `\valPhiCTenthAlphaOne`°, separability `\valSepErrTenth` %).
   Evidence: Figs. trajectories, final_angle, contact_time, map; Table sensitivity. New: no oblique trajectory or
   contact time on a permeable bed exists (novelty report). Matters for deposition on membranes and filter beds.
3. **The Ochoa-Tapia–Whitaker stress jump is admissible near a moving particle only for σ > −1/η.** The plane
   response (toroidal and poloidal) has a pole below the bound; the slip length is positive exactly above it; near it
   the bed drives the gap flow, f_t becomes non-monotonic and the rotation reverses.
   Evidence: Eq. toroidal, Eq. slip_length, Fig. stressjump, notes/checks/check_wellposed.out. New: Ochoa-Tapia &
   Whitaker (1995) and Valdés-Parada et al. (2009) report σ of either sign without this constraint.
4. **Induced rotation: a moderately permeable bed makes a slip particle roll faster than a wall, and a drop's
   rotation reverses near an impermeable wall.** χ = `\valChiSolidTen` (α = 10) vs `\valChiSolidWall` (wall); drop
   χ = `\valChiDropWall` at the wall. Evidence: Fig. rolling; two solutions agree to `\valChiDropWallAgree`.
   New relative to Goldman et al. (1967) (rigid sphere, wall) and Lee & Leal (1980) (fluid–fluid interface).
5. **Exact, independently verified resistance of a slip drop near a stress-jump Brinkman bed in both modes, with
   corrected benchmarks.** Two solutions agree to `\valMethodAgreeMax` for ε ≥ 0.1; an independent first-reflection
   derivation recovers the full solution to `\valFirstReflTen` at ε = 10 with the expected h⁻³ decay; the earlier
   normal-mode values of Faltas et al. (2021) are low by up to `\valFaltasMaxDev` %, confirmed by a stream-function
   solution. Evidence: Tables rigid, faltas, drops, agreement; Figs. validation, convergence. New: the m = 1 problem
   with a stress-jump Brinkman bed and any drop near any fluid–porous interface had no solution (Damiano et al. 2004:
   no stress jump, small permeability, rigid sphere).

## Placement
| Point | Abstract | Keywords | Body (where established) | Captions | Conclusion | Title |
|---|---|---|---|---|---|---|
| 1 | Key results bullet | porous media; Brinkman equation | Sec. 5.1 (announced), 5.3 (established), flow fields in 5.3 | Figs. effective_gap, dissipation, streamlines | Effective-depth bullet | "effective wall depth" |
| 2 | Key results + implication (robust at ε_c = 0.1) | particle deposition | Sec. 6.2, 6.3 (robustness paragraph) | Figs. final_angle, map | Descent bullet | "landing" |
| 3 | Key results | stress-jump condition | Sec. 5.2 | Fig. stressjump | Stress-jump bullet | "stress-jump" |
| 4 | Key results (onset ε = 0.17) | — | Sec. 6.1 (onset located) | Fig. rolling | Rotation bullet (onset) | "rolling" |
| 5 | What we do + validation (independent first reflection) | — | Sec. 4.2, 4.3 | Figs. validation (dense δ), convergence (c) | Validation bullet | — |
