# Key findings (1st draft)

Each finding: statement — evidence — artefact check — supporting reference.

1. **A dense matrix decouples soft particles but not solid ones.**
   - Statement: for solid spheres the interaction tends to the Darcy point-dipole value $W\to1-3U_r(b/h)^3$ as $\alpha_3\to\infty$;
     for soft particles whose shells are more permeable than the matrix ($\sqrt{\eta_k}\alpha_k\ll\alpha_3$) the far-field Darcy dipole
     vanishes and $W\to1$.
   - Evidence: Table `tab:darcy` (δ = 0.5: W = 0.9553 at α₃ = 100 vs W_D = 0.9531); dipole strength of the isolated soft particle
     (−4.74 b³U at α₃ = 1 → −0.0018 b³U at α₃ = 100); Fig. W vs α₃ (W → 1).
   - Check: converged in N (rel. change < 1e-9), residuals < 1e-8 on all surfaces, Method 1 = Method 2; point-dipole estimate
     derived analytically (Sec. 6.2).
   - Reference: Durlofsky and Brady (1987) — the far field of the Brinkman fundamental solution is a potential dipole decaying
     as r⁻³, so only the vortical part is screened.

2. **The stress-jump effect reverses sign with the permeability contrast and vanishes for matched media.**
   - Evidence: Eq. (2.20); W independent of ξ to round-off at α₁ = α₂ = α₃ = 5 (Fig. W vs ξ); crossing of ξ curves exactly at
     α₃ = 5 (Fig. W vs α₃).
   - Check: matched-media invariance is exact in the equations and holds numerically to 1e-12.
   - Reference: Ahmadi et al. (2017) — jump proportional to $K_k^{-1/2}-K_3^{-1/2}$.

3. **Core hydrophobicity is hidden by a dense shell.** Slip on the core changes W only when $\alpha_1(b_1-a_1)\lesssim1$.
   - Evidence: Fig. W vs δ (λ₁ curves merge for α₁ ≥ 5), Fig. W vs λ₁.
   - Reference: Brinkman (1949); Nield and Bejan (2017) — penetration depth $\alpha^{-1}$ of viscous stresses in a Brinkman medium.

4. **Brinkman drag theorem for a two-particle system** (Eq. drag_general): force = $2\pi\mu_3\alpha_3^2A_{k2}^{(3)}$ + Darcy resistance to
   the volume flux through the particle; analogue of the Stokeslet theorem.
   - Evidence: analytical; Method 1 = Method 2 to seven digits in all computations.
   - Reference: Payne and Pell (1960); El-Sapa et al. (2018) (solid-sphere special case).

5. **Shell pressure constants are required.** Without them the normal-stress condition is violated between collocation
   points and W near contact is in error by up to 2.4% (methodological finding, Sec. 3.3 and 5).
