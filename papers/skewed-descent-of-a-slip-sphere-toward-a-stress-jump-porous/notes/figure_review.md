# Figure review (standards §3)

Expectations are written from physics alone, BEFORE looking at each figure. Below each, what the figure shows,
the disagreements investigated, and the verdict.

## Expected behaviour (written 2026-12-07, before plotting)

General (all figures)
- Every f > 0 (positive dissipation for σ ≥ 0, Appendix B). As ε → ∞: f_n, f_t → f_∞ from above, with the
  first-reflection correction f ≈ f_∞ / (1 − c f_∞ /(1+ε)), c = 9/8 (normal) and 9/16 (tangential) for a rigid wall;
  the correction is smaller for a permeable bed. χ → 0 as ε → ∞ (it decays like ε⁻⁴ for a rigid wall).
- α → ∞: the rigid-wall values (Brenner for f_n; GCB for the tangential block). α → 0 with η = 1: no bed, f → f_∞
  at every ε and χ → 0.
- f_n is the most sensitive coefficient near contact (∝ 1/ε for a no-slip sphere at a rigid wall, weaker for slip,
  mobile interfaces or a permeable bed); f_t grows only logarithmically for a rigid sphere at a rigid wall.

Fig. 2 (validation): methods I and II on top of each other; Brenner and Faxén limits; corrected Faltas 2021 values
above the published ones, with the gap growing as δ → 1.
Fig. 3 (error): relative difference of the methods ≲ 1e-6 for ε ≳ 0.3, growing as ε → 0 but staying below 1e-4 at
ε = 0.03 (method II convergence); convergence with N monotone or oscillating with decaying amplitude.
Fig. 4 (α): f_n and f_t increase monotonically with α at fixed ε (a less permeable bed resists more); the α = ∞
curve bounds the others from above; the normal mode is affected more strongly than the tangential mode.
Fig. 5 (κ): resistance increases monotonically with κ, from the bubble (lowest) to the slip solid (highest); the
far-field ordering follows f_∞(κ).
Fig. 6 (σ, α = 3): larger σ makes the bed act more like a rigid wall on the tangential (shearing) flow, so f_t and
the magnitude of χ change with σ more than f_n does (σ enters only the tangential-stress condition).
Fig. 7 (β*, η): larger β* raises the resistance of the drop (β* → 0 decouples the interior: bubble-like); larger η
(less viscous pore liquid, μ̃ = μ/η²) lowers the resistance of the bed.
Fig. 8 (rolling): χ > 0 (rolling sense) for solids near a rigid wall (GCB). Its dependence on α need not be monotonic,
because χ = 0 at both α → 0 (no bed, η = 1) and α → ∞ is the rigid wall: a maximum at finite α is possible.
Bubble: the interior rotation is not constrained by a no-slip surface, and its sign is not fixed by a simple argument.
Fig. 9 (trajectories): near the bed f_n > f_t, so tan φ > tan θ and paths bend towards the bed-parallel direction
as ε falls; the more permeable the bed, the weaker the bending (f_n is reduced more than f_t).
Fig. 10 (contact time): T_c increases with α and with κ; lower bound (ε_0 − ε_c)/cos θ from f_n ≥ f_∞ is not exact
(f_n can fall below f_∞ only if the bed is less resistive than the liquid, η > 1).
Fig. 11 (final angle, friction): φ_0 > θ; tan φ_0 / tan θ = f_n/f_t at ε_c, larger for a rigid wall than for a
permeable bed.
Fig. 12 (map): T_c(κ, α)/T_c(reference) between 0 and 1, increasing towards large κ and α.

## Findings recorded during the computation (before plotting)
- Bubble (κ → 0) above the default bed: χ < 0 at ε = 0.36 (−0.00244), confirmed by method I (N = 28, 36) to 6 digits.
- Drop (κ = 1) at ε = 0.36: χ = 0.0160 for α = 1, 0.0085 for α = 10 and 0.0035 for a rigid wall, so the permeable
  bed with the stress jump makes the drop rotate faster than a rigid wall does. Confirmed by method I to 6 digits.
  Mechanism to be identified (candidate: the stress jump and the slip of the bed surface let the bed-side flow carry
  the drop surface round, while a rigid wall holds the bottom of the drop back); see the σ and α figures.

## Per-figure review (2026-12-07, after the full sweep)

Fig. 1 (schematic, option C panel (a)). Shows the drop of radius a and viscosity μ_i at height h above the
Brinkman bed (K, μ̄), the velocities U_x, U_z and the rotation Ω_y, with the axes at the interface. Every symbol
matches problem_formulation.tex; no data plotted. Verdict: valid.

Fig. 2 (validation). Shows: methods I and II on top of each other (≤ 5e-6), the 2021 values below them, the
excess growing with δ to 6.4 % (least permeable beds, δ = 0.8–0.9). Matches the expectation. The rigid-wall row is
confirmed by the independent bipolar stream function (6.3919 at δ = 0.9). First draft of panel (b) plotted the
inverse ratio (5.9 %) while the text quoted 6.4 %: fixed so that panel and text use W/W_2021 − 1. Verdict: valid.

Fig. 3 (error). Shows: methods I–II ≤ 5e-7 for ε ≥ 0.1 and ≈ 1e-15 for ε ≥ 1 (expectation ✓). Convergence with N:
exponential for ε ≥ 0.1, but at ε = 0.03 the change with N stalls at ~1e-4 (both particles). Investigated: a finer
wavenumber quadrature (panel 0.25, 24 nodes) changes f_n by 3e-6, a larger collocation set (M = 3N instead of 2N)
by 1.4e-4, and the boundary residual stays ≈ 5e-3: the floor is set by the least-squares fit of the boundary
conditions (the focus-centred series converges slowly when the gap is this small), not by the quadrature.
Accuracy ~1e-4 at ε = 0.03 is stated in the paper. A first version used only N = 32, 40, 48 (too few to show a rate);
the ladder N = 16–56 was added to validation.py. Verdict: valid (with the floor disclosed).

Fig. 4 (α). Monotone in α at every ε, α = ∞ bounds from above, normal mode much more affected (f_n ratio wall/α=1 at
ε_c = 10.6, f_t ratio 1.64). f_n of a permeable bed saturates as ε → 0 (no lubrication singularity). All ✓. Log
tick labels made readable (plain numbers). Verdict: valid.

Fig. 5 (κ). Monotone in κ from bubble to slip solid, ordering as f_∞(κ) at large ε; κ = 10 close to κ = ∞. ✓.
Verdict: valid.

Fig. 6 (σ, α = 3). f_t and χ change much more than f_n (f_t +47 %, f_n +25 % from σ = −0.9 to 0.9 at ε_c) ✓. New:
at σ = −0.9, f_t is non-monotonic (maximum 0.884 at ε ≈ 0.8, then falls towards contact) and χ < 0. Investigated:
(i) convergence: panel 0.25 vs 2.0 at ε = 0.09 changes f_t by 3e-7, χ by 4e-6; (ii) mechanism: the toroidal
reflection factor t_C = (τ − η⁻²ξ − σα/η)/(τ + η⁻²ξ + σα/η) becomes positive for moderate τ when σ < 0 (the bed
surface reinforces the tangential flow instead of resisting it), and its denominator vanishes for some τ ≥ 0 exactly
when σ < −1/η, so the plane problem is well posed only for σ > −1/η; σ = −0.9 at η = 1 is close to this bound.
Persistent and with a mechanism. Verdict: valid (bound stated in the paper).

Fig. 7 (β*, η). β* monotone (more slip, less resistance) ✓; larger η lowers the resistance ✓ (f_n at ε_c from 8.25
at η = 0.25 to 1.35 at η = 4). Verdict: valid.

Fig. 8 (rolling, now with maps c–e). Slip solid: χ > 0, maximum at finite α (α = 10: 0.067 vs wall 0.028) ✓ (the
predicted interior maximum). Drop (κ = 1): χ reverses sign near a rigid wall (−0.028 at ε_c) and is slightly negative
at α = 30. Investigated: methods I (N = 36) and II (N = 40) at ε = 0.1 agree to 1e-5 (χ = −0.0066); the no-slip drop
(β* = ∞) is also negative (−0.0018), so the reversal belongs to the mobile interface near an arresting surface, and it
disappears for α ≤ 10, where the bed surface slips. Maps: χ changes sign with σ for all three particles (σ = −0.9
reverses even the slip solid at α ≤ 30), and the bubble anti-rolls everywhere for α ≥ 10. Verdict: valid.

Fig. 9 (trajectories). First version had a symlog axis and plotted the travel from the start, which hid the
difference near the bed (fixed: remaining lateral travel x_c − x on log axes). Paths become bed-parallel as ε falls,
more strongly at the wall (dotted) ✓; φ at ε_c for θ = 45°: 48° (α = 1), 67° (α = 10), 82° (wall) ✓. Total drift
differs by only 3.6 % between wall and default bed because most of it accumulates far from the bed. Verdict: valid.

Fig. 10 (contact time). Plotted as the delay ΔT = T_c cos θ − (ε_0 − ε_c) caused by the bed (T_c itself is dominated by
the free fall from ε_0 = 10). ΔT > 0 everywhere (f_n > f_∞, η = 1) ✓, increases with α and κ ✓. Saturation in κ above
κ ≈ 10 (the interior hardly moves). Verdict: valid.

Fig. 11 (final angle). φ_0 > θ ✓; tan φ_0 / tan θ = f_n/f_t at ε_c grows with α ✓ (1.12 at α = 1, 7.2 at the wall);
nearly independent of κ (the ratio is set by the bed). Verdict: valid.

Fig. 12 (map). ΔT/ΔT_wall between 0.15 (bubble, α = 0.3) and 0.97 ✓, increasing in κ and α ✓. Verdict: valid.

Fig. 13 (effective gap, creative). Expected (written before plotting, from the saturation of f_n): a permeable bed
behaves near contact like an impermeable wall displaced by a depth of order the screening length 1/α, so
ε_eff − ε ∝ 1/α, and the tangential shift should follow the shear slip length η²/(α(1 + ση)). Shows: c_n = 1.71
collapses f_n of drops and solids for α = 1–30 within 6.4 % (ε ≤ 1); c_t/(αℓ_s) between 1.1 and 1.6 over the σ and η
families except σ = −0.9 (near the well-posedness bound). Verdict: valid.

Fig. 14 (dissipation budget, creative). Expected: every term positive; D_bed → 0 far from the bed and for the wall;
the bed share larger for the normal than for the tangential mode and larger for smaller α at a given ε; the
first-order slip estimate error O(1/β*²) ~ 1 % at β* = 10. Shows: all positive; bed share at ε_c 37 % (normal) and 9 %
(tangential) for α = 10, 38 % and 18 % for α = 1, zero at the wall; outer-liquid share 44 % at ε_c vs 81 % at the wall;
the budget's own f matches the sweep to 1e-6; slip estimate within 0.4–1.4 %, no breakdown at contact (my earlier
expectation of a breakdown near contact was not borne out; the error grows smoothly). Verdict: valid.

Remaining `rp.py curves` visibility warnings (accepted, 2026-12-07): Fig. 3 and Fig. 8(c–e) are discrete data (truncation
ladders, heat-map rows), plotted with markers; overlaps of κ = 10 with κ = ∞ (Fig. 5), σ = 0.5 with σ = 0.9 (Figs. 6,
8) and α = 30 with α = ∞ in f_t (Fig. 4b) are the physical saturations discussed in the text; in Fig. 9(a) wall
paths at one angle cross bed paths at the next angle (different families on purpose).

## 1st draft (2026-12-08)
No figure was regenerated (author's instruction: no re-runs). Verdicts above stand. Restructuring renumbered the
floats automatically: old Figs. 13–14 (effective depth, dissipation) now follow Fig. 7 as Figs. 8–9, and the descent
figures are Figs. 10–14. Only caption text changed: Fig. 1 (θ removed; it is not drawn) and the dissipation caption
(I → I_s).

## 2nd draft — new and changed figures

**Fig. 2 (validation), redrawn.** The lines now come from 33 method-II solves per bed (δ = 0.1–0.9). They pass through the method-I markers. The excess over the 2021 values grows smoothly with δ. W_t → 1 as δ → 0 (physics: the far field recovers the unbounded drag). The rigid-wall and α = 100 curves coincide, which is expected since the screening length a/α = 0.01 is far below the gap. Pass.

**Fig. 3(c), new.** |f⁽¹⁾/f − 1| against h/a on log axes. All six curves approach slope −3 (the first neglected reflection is O(h⁻³) relative). The f_t curve for α = 10 has a dip near h ≈ 1.6, where the estimate crosses the exact value (a sign change of the difference, not an artefact). The ordering is physical: the wall is furthest from its first reflection near contact. Pass.

**Fig. 10 (streamlines, fig15_streamlines.pdf), new.**
- (a) The wall: zero velocity on the wall (below 2e-11), and a recirculating pair beside the drop, which is the classical pattern for a sphere approaching a wall.
- (b) α = 1: streamlines cross the bed surface, with inflow up to 0.91U and surface slip up to 0.23U. There are no gap eddies. This is consistent with the bed share of the dissipation (Fig. 14).
- (c, d) Drop frame: Hill-vortex-like interior cells, and the outer flow going around the drop. The wall and the bed look alike, consistent with the weak dependence of f_t on α.
- The colour scale is shared and logarithmic, and the aspect ratio is equal. Pass.

**rp.py curves after the 2nd draft:** the remaining VISIBILITY notes are accepted. 'Only N points' refers to discrete computed solves (Fig. 2 has 33 per bed, Fig. 13(b) 5 parameter values, Fig. 15 CSVs 80 grid rows). The overlaps in Figs. 2 and 11(b) are the claims (agreement; coincidence over κ).
