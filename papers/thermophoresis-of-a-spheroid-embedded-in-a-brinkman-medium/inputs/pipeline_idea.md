# Idea record from the Paper Pipeline app (copied 2026-12-07)

- Title: Thermophoresis of a spheroid embedded in a Brinkman medium
- Co-author: A. S. Aamer
- Target venue: Physics of Fluids
- Promise: Worth exploring
- Linked guide: https://claude.ai/artifact/7mXVcTJREAf2hwJSgrWEft (copied to inputs/research_guide.md)

## Summary
Axisymmetric thermophoretic migration of a slightly deformed spheroid (to O(ε²)) in a Darcy–Brinkman medium under a
uniform far-field temperature gradient, with temperature jump, thermal creep and frictional slip (thermal stress slip
optional). Gap: Brinkman thermophoresis exists only for spheres and cylinders (Faltas & Ragab), and spheroid
thermophoresis only in clear gas (Keh, Mohan & Brenner). Main hook: in a clear gas, thermophoresis of an insulating
particle with pure thermal creep does not depend on its shape. The Brinkman length √K breaks that, coupling
eccentricity to permeability.

## Open questions / before solving
- Fix 1/r at O(ε²): 1 − 2εG₂ + ε²(3G₂ − 2G₂²) (sign error in the notes).
- Temperature jump: T_m − T_p = C̃_t n·∇T_m (no k); flux continuity with k_A and k_p; add far-field, origin and
  Taylor-transfer conditions.
- Velocity scale: gas ν versus effective density ρ_A. Check Faltas & Ragab (2019).
- Confirm the force-free formula F* = α²(U*V_p* + 4π lim rψ*/sin²θ) and its signs.
- Novelty search: Faltas, Ragab, El-Sapa, Saad, Madasu.
- Validation: sphere in a Brinkman medium (Faltas & Ragab 2019), Brock/Epstein, Mohan & Brenner (2006) and
  Senchenko & Keh (2007) at O(ε), Darcy limit, shape invariance at α = 0.

## References listed
- Faltas & Ragab (2019) Thermophoretic and photophoretic velocities and forces of a spherical particle embedded in Brinkman medium
- Keh & Ou (2004) Thermophoresis of aerosol spheroids, Aerosol Sci. Technol.
- Mohan & Brenner (2006) Thermophoretic motion of a slightly deformed sphere, SIAM, https://doi.org/10.1137/050632075
- Senchenko & Keh (2007) Phys. Fluids 19, 033102, https://doi.org/10.1063/1.2712902
- Brock (1962) On the theory of thermal forces acting on aerosol particles, J. Colloid Sci.
