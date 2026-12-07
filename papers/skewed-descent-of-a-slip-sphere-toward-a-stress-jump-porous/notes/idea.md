# Stage 1 — Idea (agreed 2026-12-07)

**One sentence.** We give the first solution for the coupled translation–rotation (m = 1, parallel) resistance of a
Navier-slip sphere near a semi-infinite Brinkman porous half-space bounded by an Ochoa-Tapia–Whitaker stress-jump
interface, and combine it with the known normal-mode (m = 0) resistance to predict the oblique, torque-free descent of a
force-driven sphere: its trajectory, induced rolling, approach angle and contact time.

## Decisions from the author
- Normal mode: the author's 2021 Eur. J. Mech. B/Fluids paper already includes slip → reuse f_n, cite it (find DOI in Stage 2).
- Porous layer: semi-infinite only; finite thickness H is future work.
- Method for the m = 1 mode: BOTH methods fully — (i) Lamb solution + Hankel-transform reflected/Brinkman fields with
  boundary collocation on the sphere, and (ii) tangential bipolar coordinates (Goldman–Cox–Brenner / O'Neill type) with the
  stress-jump condition. Agreement between them is a central validation.
- Numerics: Claude writes and runs the Python solver in Stage 4 (tests for every classical limit first).
- Contribution type: theoretical/semi-analytical + numerical. Venue: Physics of Fluids (JFM / PR Fluids if contact-time
  transition or rolling reversal turns out clean).

Groups: δ = h/a − 1, α = a/√k, γ = μ_e/μ, β (stress jump), λ = ℓ/a.

## Update 2026-12-07 (after novelty search)
- Particle → **slip droplet** (viscosity ratio κ = μ_i/μ, interfacial slip β*); slip solid sphere is the κ → ∞ limit.
  Both modes (normal and parallel) are now computed; the 2021 paper is a validation limit, not a reused input.
- The on-hold oscillatory soft-particle project is NOT cited or used in this paper.
- Bipolar method: wanted over the whole parameter range, not only the solid limit (see the method note in the outline).
