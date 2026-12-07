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

## Per-figure review
(to be completed as each figure is made)
