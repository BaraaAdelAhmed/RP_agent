# Key findings (\finding blocks, blue in the draft)

| # | Statement | Evidence | Artefact check | Support |
|---|---|---|---|---|
| 1 | Reciprocity selects the Galilean-invariant stress jump (relative velocity); the absolute form leaves a non-vanishing residue | Sec. 4.2, App. B proof; Table 4 (1e-8 vs 1-6 %) | exact proof; numerics at N=32 converged | Lorentz reciprocal theorem (Happel & Brenner); Ochoa-Tapia & Whitaker (jump from excess drag) |
| 2 | Far-field dipole law Z12 = 2 pi i omega rho D1 D2 / d^3; reduces to the point-dipole mutual added mass -2 pi rho R1^3 R2^3/d^3 | Eq. (4.10); full solution agrees to 1e-5 for d >> delta_v | sympy check of rigid D and ambient force (notes/checks/check1) | Batchelor (potential flow, added mass) |
| 3 | Mutual added mass of distant rigid spheres changes sign at Wo_c = sqrt(3) exactly; soft: 1.81 (chi=30), 2.18 (chi=10) | Eq. (4.11); Fig. 5(c) | sympy (exact zero); bisection on full solution, 5 digits | Zhang et al. 2023 (analogous wall crossover); Stokes force (Happel & Brenner) |
| 4 | Crossover has near-contact and far-field plateaus, transition at gap ~ R where delta_v(Wo_c) ~ gap | Fig. 5(c) | rigid points converged for g >= 0.03 R (N=64 check) | as 3 |
| 5 | Permeable shells weaken the high-frequency added-mass coupling ninefold near contact; absent for chi < 6.5 within the model | Figs. 4(b), 7, 8 | Gamma < 1 region only; converged | Batchelor (inviscid coupling of rigid spheres) |
| 6 | Optimal phase lag 0 -> pi/2; energy exchange through Im Z12 | Fig. 6, Eqs. (4.7)-(4.9) | algebraic consequence of symmetric Z | TODO: reference on reactive energy transfer between coupled oscillators |
| 7 | Slip affects the mutual coupling twice as much as the self drag, increasingly with Wo | Fig. 9(a) | converged; Gamma < 1 | Aamer et al. 2025 (steady), El-Sapa & Alhejaili 2022 (slip pair) |
