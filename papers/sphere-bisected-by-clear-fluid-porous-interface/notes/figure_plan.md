# Figure plan (draft 2)

## Inventory (draft 1)

| Fig. | Varies | Fixed | Plots | Supports | Weakness |
|---|---|---|---|---|---|
| schematic | — | — | geometry | setup | none (checked in draft 1: no BC/equation elements) |
| p1 | α, λ (a) and β = 1 (b) | βs = 0 | f_n | two-liquid plateau, Darcy growth | stopped at α = 10 with no large-α reference → **fixed by fig_asymptotics** |
| p2 | β, α | λ = 1 | f_n, f_p | slip most effective at α ≈ 3 | only 4 α values (stated) |
| p3 | α, βs | λ = 1, β = ∞ / 1 | f_p / f_p(βs = 0) | stress jump on parallel drag | — |
| p4 | α, λ | β = ∞ / 1 | g_p | rotation limited by slip | — |
| p5 | β, α | λ = 1 | g_n, g_p | β/3 limit | curves for α ≤ 3 nearly coincide (this is the physics; accepted) |
| halfsum | α, λ | β = ∞ | K/K_half | interaction across the interface | sign change of the K_p^t curve was not discussed → **now discussed** (§5.3) |
| p6 | α, λ, βs | no slip | Ω_y/U_x | rolling | crossover only for λ = 0.5 → **regime map added** |
| p7 | α, βs, λ | no slip | D_n/D_p | anisotropy | — |
| p8 | α, λ | no slip | porous share | load sharing | — |
| streamlines | α (4 panels) | λ = 1, β = 10, normal | flow | exchange eddy | normal translation only → **parallel-translation streamlines added** |
| creative | α, β | λ = 1 | dissipation shares, collar flux, ρ_* | budget, exchange | 9 points in α (each point is a full field integration; accepted, markers shown) |

**Parametric figures** showing how the main outputs (the resistance coefficients) respond to α, λ, β and βs: p1, p2, p3, p4, p5, halfsum, p6, p7 and p8. That is 9, which meets the target of at least 6.

## Gaps and additions

1. **fig_asymptotics** (new; asymptotic vs exact overlay). Porous-hemisphere f/(λα²) against 1/α, with the analytic Darcy limits (eq:darcy_limits). It validates the method at large α and supports strongest point 1.
2. **fig_convergence** (new; error analysis). Max relative change against N_r on log axes, with the N_r^−3 slope. It addresses referee item 1.3.
3. **fig_regime** (new; regime map). The (λ, α) plane divided by the coupling sign change α_c(λ), plus the line where the porous share reaches 0.9. Both are found by root finding on the full solution (code/regime.py). It supports strongest point 3.
4. **fig_streamlines_par** (new; 4 panels). Parallel translation in the symmetry plane y = 0, for the same α as the normal-translation streamlines. It shows the flow behind the pressure relief and the entrainment of the clear liquid along the interface (strongest point 1).
5. **Comparison with published data.** No experimental or numerical data exist for this geometry. The closest checks are the exact limits in tab:limits and the independent half-space solver. Stated in the referee report.
6. **Schematic.** Kept. It was redrawn in draft 1 to the §5 rules; no change is needed.

## Budget

- No figure is removed. Each existing figure carries a distinct claim.
- The 4 new figures address referee issues and strongest points.
- That gives 16 figures in total, which is acceptable for a full-length JFM-style paper.
- The streamline sets were kept as two separate figures so that each keeps 4 panels at a readable size.

## Further candidate figures (suggested to the author after draft 2; not yet made)
1. Pressure field for parallel translation (contours, 4 panels in alpha) - shows p ~ 0 on the interface directly.
2. Normal velocity across the interface u_z(rho) for several alpha - quantifies the exchange flow and rho_*.
3. Surface traction near the contact circle on log axes, slope nu - 1 - numerical check of the corner analysis.
4. Corner exponent nu(lambda), no slip (results/corner.json) - supports strongest point 5.
5. Contour maps of the drag over (alpha, beta) or (alpha, lambda) - whole parameter space in one panel.
6. Comparison with published fluid-fluid interface results at alpha -> 0 (sphere straddling a flat liquid-liquid
   interface, 90 deg contact angle) - needs tabulated values from the papers.
7. Diffusivities in physical units for real systems (agarose, fibre network, sand bed) - application figure.
8. D_n/D_p against beta_s at fixed alpha - the stress-jump measurement route.
9. Streamlines around a freely rolling (torque-free) sphere - shows the rolling of strongest point 3.
