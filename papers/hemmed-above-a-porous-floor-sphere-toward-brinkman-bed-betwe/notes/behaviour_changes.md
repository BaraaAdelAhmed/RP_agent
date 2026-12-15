# Behaviour changes in the curves (Stage 4b)

Every extremum, sign change and crossing in the plotted curves is located below. The checks were made on the production data (`figure_src/data/*.csv`). The working estimate of numerical error is **about 10⁻³** in U*; features smaller than that are not interpreted.

| Curve | Feature | Where | Explanation | In the paper |
|---|---|---|---|---|
| P1(b), α = 1, bed alone | minimum, then a rise toward contact | U* = `\valPoneBedOneMin` at δ ≈ `\valPoneBedOneMinDelta` | Weak drag from the nearly transparent bed, against the growing thermal image (k_b* = 2 > 1 speeds the particle). U_a* reaches `\valPoneBedOneUa` at δ = 0.05, above 1. | Yes (Sec. 4.2, new sentence) |
| P1(a), α = 1, channel | shallow minimum (depth 1.6 × 10⁻³) | δ ≈ 1.5 | At the accuracy level. | Not interpreted |
| P1, P2 | crossings of curves | δ ≳ 1.5, differences < 10⁻³ | Below the error budget. | Not interpreted |
| P2 asymptote | relative error of 𝒜R/(4h³) | slope −3.0 | Second reflection, not a quadrupole (the first draft was wrong). | Yes, fig:asymptote |
| P3 | narrow channel crosses the no-wall curve | δ ≈ 0.40 (h = 1.5), 0.68 (h = 2) | Isothermal walls cut the bed-surface gradient, and so the creep, near the bed; far from it, wall drag dominates. | Yes (`\valPthreeCross`, P3 finding) |
| P5, β = −0.5 | nearly flat; maximum 0.992 at δ ≈ 0.1, minimum 0.957 at δ ≈ 1.5 | — | Interface friction nearly cancels; the competing wall drag and creep give a weak minimum. Difference 0.035, above accuracy, but small. | Mentioned with P5 (curve near-flat) |
| P6, δ = 0.2 | broad maximum of U*(k*) | k* ≈ 2.3 (parabola fit on the refined P6F sweep), U* = 0.767; within 10⁻³ of it for k* ≈ 1.8 to 3 | The creep-free part rises with k*, but the opposing bed creep (sign change at k* ≈ 1.1) grows faster beyond the maximum. | Yes ("broad maximum") |
| P6, δ = 1 | maximum | k* ≈ 9.9, U* = 0.920 | Same competition with weaker creep, so the maximum moves to larger k*. | Not separately interpreted |
| Arrest map | sign changes of U* across the channel (W = 6) | x_c/(W/2) = ±0.5565 (δ = 1), ±0.5176 (δ = 3) | Zero of the wall-creep background profile, displaced by sphere averaging. | Yes (Sec. 5.3) |
| Background flow | sign changes of u_z | fully developed: x = ±1.155; at z = 0.1: ±1.625 | The return flow of the closed creep circulation. | Yes (background-flow paragraph) |
| P4, W = 4 | shallow off-axis minimum | x_c/(W/2) ≈ ±0.3; depth 2 × 10⁻³ (δ = 0.2), 6 × 10⁻³ (δ = 0.5), 10⁻³ (δ = 1) | Drag of the nearer wall outweighs its thermal enhancement until the latter wins close to the wall. | Yes ("shallow decrease of less than one per cent") |
| P4, W = 6 | local extrema ~10⁻³ near x_c/(W/2) ≈ ±0.5 | — | At the accuracy level. | Not interpreted |
| P8 | monotone | — | — | — |
| P7 | affine in C_s^b, no extrema | — | Exact affinity. | Yes (arrest value) |

Interpreted features exceed the error budget (about 10⁻³). The smallest is the shallow P4 minimum, at 2–6 × 10⁻³, which is described only qualitatively. Features at or below the budget are not interpreted (Sec. 4.1, error budget).
