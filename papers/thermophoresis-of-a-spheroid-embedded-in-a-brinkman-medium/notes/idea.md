# Stage 1: idea (working notes, 2026-12-07)

Sources: inputs/pipeline_idea.md, inputs/research_guide.md (Paper Pipeline idea, co-author A. S. Aamer).

## Draft one-sentence idea
We derive, to second order in the deformation ε, the force-free thermophoretic velocity of a slightly deformed
(oblate or prolate) spheroidal aerosol particle translating along its symmetry axis through a Darcy–Brinkman porous
medium, with temperature-jump, thermal-creep and frictional-slip conditions, and show that the Brinkman screening
length breaks the clear-gas shape invariance of thermophoresis, coupling eccentricity to permeability.

## Contribution type
Theoretical / semi-analytical (regular perturbation in ε, closed forms per order; numerical evaluation in Python).

## Geometry check (done 2026-12-07)
Checked numerically against the exact spheroid x²/a² + z²/b² = 1, a = b(1+ε), at θ = 0.7 and ε = 0.01, 0.02.
All errors scale as ε³, so every expansion in the guide is correct to O(ε²):
- r₀ = 1 + 2εG₂ − (3/5)ε²(G₂ + 4G₄)
- 1/r₀ = 1 − 2εG₂ + ε²(3G₂ − 2G₂²)
- n_r = 1 − 2ε² sin²θ cos²θ
- n_θ = −cosθ sinθ [2ε + ε²(8G₂ − 3)]
The n·∇T operator's bracket (4G₂ − 3) is NOT inconsistent with n_θ's (8G₂ − 3): it is n_θ / r₀ (the 1/r of the
θ-derivative evaluated on r = r₀), since (8G₂ − 3) − 4G₂ = 4G₂ − 3. Say this explicitly in the paper.

## Open decisions for the author
See chat questions (C_h, velocity scale, fibre-phase/thermal model, contribution scope).
