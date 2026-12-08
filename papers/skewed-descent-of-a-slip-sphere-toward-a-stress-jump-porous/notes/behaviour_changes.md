# Changes of behaviour (2nd draft, Stage 4b)

## How the changes were found and located

- **Finding them:** `rp.py curves` on `figure_src/data/` (full list in the session log). I added the changes it
  cannot see from the sweep sets in `code/sweep.py`: the sign of χ for every parameter family and the extrema of f_t.
- **Locating them:** root finding (brentq) on the cubic splines in ln ε of the computed coefficients
  (`derived.Curves`), done in `code/record_results.py: behaviour()`. Extrema were located by bounded maximisation of
  the same splines.
- **Verifying them:** direct method-II solves on both sides of the root at N = 32 and N = 40
  (`notes/checks/check_behaviour.py`, `.out`). The bracket holds and does not move with N.

| Figure / curve | Kind | Exact location and dependence | Verified | Mechanism | Stated in |
|---|---|---|---|---|---|
| Fig. 8(a), χ of the drop (κ = 1, β* = 10) at the impermeable wall | sign change: rolling → reversed | ε = 0.17 (`\valChiZeroDropWall`). Direct solves: χ = −2.6e-4 at ε = 0.165 and +2.9e-4 at 0.175, identical at N = 32 and 40 | yes, direct solves at two N | The gap shear rolls the drop, but the mobile interface transmits it weakly. The arresting wall drives an interior circulation whose surface traction gives the opposite mean rotation, and this wins once the gap closes. | §6.1 (new sentence), abstract, conclusion |
| χ of the drop over the reference bed (α = 10) | sign change moves with interface mobility | ε = 0.43 for κ = 0.1, 1.17 for the bubble, 0.81 for β* = 0.1 (all over α = 10); 0.13 for κ = 1 with η = 0.25 (ℓ_s about 13 times smaller). No sign change for κ ≥ 1 with η ≥ 0.5, for α ≤ 10, or for the solid. | bubble: direct solves at ε = 1.15/1.19 bracket the root at N = 32, 40. Others: spline only (22 computed clearances, leave-one-out error < 1 %) | A more mobile interface, or a bed surface that slips less, moves the reversal outward. A slipping bed surface relieves the gap shear and removes the reversal. | §6.1 (new sentence) |
| Fig. 8(c–e), χ maps at ε = 0.05 | sign of χ on the (α, σ) plane (regime map) | bubble: χ < 0 for every σ at α ≥ 10. Solid: χ < 0 only at σ = −0.9 with α ≤ 30, and at σ = −0.5 with α = 1. | map values are direct solves | A negative σ makes the bed surface reinforce the gap flow. | §6.1, conclusion |
| Fig. 6(a), f_t at α = 3, σ = −0.9 | interior maximum | ε = 0.76 (`\valSigNegFtMaxEps`, spline). Direct solves at 0.70, 0.76 and 0.82 in check_behaviour.out | yes | Near the bound σ = −1/η the bed surface is carried along with the drop, so the gap shear, and with it f_t, drops at small gaps. | §5.2, conclusion |
| Fig. 8(b), χ of the slip solid against α | interior maximum in α | largest at α = 10 among {1, 3, 10, 30, ∞} at ε_c (`\valChiSolidTen`) | direct sweep values | g_rr rises monotonically with α, while the coupling g_rt peaks at moderate α. | §6.1, abstract, conclusion |
| Fig. 4, f_n over permeable beds | saturation (plateau) as ε → 0 | f_n levels off below ε ~ ℓ-scale; equivalent depth c_n = 1.71/α (`\valCNormal`) | collapse within `\valCollapseErr`% | Permeation relieves the lubrication pressure (Goren 1979). | §5.1, §5.3, abstract, conclusion |
| Fig. 14(a), interior share of the normal power | interior maximum | about 15 % at ε ≈ 0.17 (`\valIntShareMax`, `\valIntShareMaxEps`, spline over the budget clearances) | budget solves agree with the sweep to `\valBudgetConsistency` | First the squeeze shears the interface; nearer contact the bed takes over the power. | §5.3 (new sentence) |
| Fig. 14(a), interfacial-slip share | interior maximum | about 5 % near ε ≈ 0.1 | from the budget data | as above | covered by "never more than `\valSlipShareMax`%" |
| Fig. 11(b), f_n/f_t at ε_c against α for κ = 0, 1, ∞ | near-coincidence; the curves cross near α ≈ 0.47 | spread below 3 % of the axis range | n/a | Interface mobility lowers f_n and f_t in nearly the same proportion. | §6.2 ("landing angle is a property of the bed alone"). The VISIBILITY warning is accepted, because the near-coincidence is the claim. |
| Fig. 10, inflections | spline curvature | not physical (interpolation between computed α) | — | — | not stated (correctly) |

## Consistency of the manuscript

- The location of the reversal (0.17) now appears identically in the abstract, §6.1 and the conclusion, all through the
  same macro.
- The wording "reverses near an impermeable wall" in the Introduction contributions is consistent with these locations.
- The bound σ > −1/η is the same everywhere, and §5.2 now states that the poloidal check gives no further restriction.
