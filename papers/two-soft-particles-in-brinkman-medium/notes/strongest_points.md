# The 5 strongest points (ranked)

1. **Permeable shells switch off the long-range hydrodynamic coupling of particles in a porous matrix.**
   Solid particles in a dense Brinkman medium stay coupled through a Darcy dipole, $W\to1-3U_r(b/h)^3$ (0.955 at δ=0.5,
   α₃=100), whereas soft particles whose shells are more permeable than the matrix decouple completely ($W\to1$; dipole
   strength 4.7 → 0.002 $b^3U$ as α₃: 1 → 100).
   - Evidence: Fig. regime map, Fig. Darcy asymptote, Fig. streamlines (b) vs (d), Fig. W vs α₃, Eq. drag_general.
   - New because: El-Sapa et al. (2018) treated only solid spheres, Aamer et al. (2025) only a clear fluid; Durlofsky &
     Brady (1987) give the r⁻³ far field of a point force, not its suppression by a permeable body.
   - Matters: transport of coated colloids, microgels and cells in gels and tissue; whether particles in a gel
     interact at all depends on the coating, not only on gel density.

2. **The Brinkman–Brinkman stress jump acts with the sign of the permeability contrast and drops out for matched media.**
   - Evidence: Eq. xistar; Figs. W vs ξ, α₃, η₁ (curves meet exactly at matched media, e.g. W = 0.8700 at α₃=5; 0.8034 at η₁=6.25);
     the jump changes W by up to 27%.
   - New because: first use of the Ahmadi et al. (2017) interface law on spherical particles; earlier porous-porous
     sphere studies (Grosan et al.; Deo & Gupta) assumed continuous stress.
   - Matters: tells experimentalists in which configurations the poorly known coefficient ξ matters at all.

3. **An exact Brinkman drag theorem for each particle of a pair**: $F_{z,k}=\mu_3\alpha_3^2[2\pi A_{k2}^{(3)}+\oint_{S_k}z\,u_{3r}\,dS]$, a
   closed form free of cross-term series, plus an independent formula from the shell coefficients.
   - Evidence: Eqs. drag_general, drag_method2, drag_method1; agreement to ≥7 digits.
   - New because: the Stokeslet theorem (Payne & Pell) fails in a Brinkman medium; El-Sapa et al.'s formula covers only solid spheres.

4. **A complete, validated solution with the translating shell matrix and shell pressure constants**: overdetermined
   collocation with residuals below 10⁻⁸ on whole surfaces, six-digit convergence up to δ=0.999; reproduces
   Stimson–Jeffery, El-Sapa et al. and Neale et al.
   - New because: omitting the matrix velocity or the pressure constants gives errors of orders of magnitude (single
     sphere) or up to 2.4% (pair) — a methodological point relevant to all two-soft-particle computations.

5. **Core hydrophobicity is hidden by dense shells**: slip on the core changes W only when $\alpha_1(b_1-a_1)\lesssim1$ (up to
   14% in a clear fluid for $a_1/b_1=0.9$; <10⁻³ for α₁ ≥ 5).
   - Evidence: Figs. W vs δ, W vs λ₁.
   - New because: Aamer et al. (2025) reported slip as a secondary modulator in a clear fluid without the penetration criterion.
