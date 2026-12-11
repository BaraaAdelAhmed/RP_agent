# Changes of behaviour (2nd draft, Stage 4b)

Found with `rp.py curves` on the saved figure data, plus changes it cannot see (scaling changes, regime limits).
Positions come from root finding or dense evaluation of the solution (`code/derived.py`, `code/regime.py`,
`code/asymptotics.py`), not from reading the plots. "Verified" says how we checked the change is not an artefact.

| # | Figure / curve | Kind | Exact location and dependence | Verified | Mechanism | Stated in |
|---|---|---|---|---|---|---|
| 1 | fig:halfsum, parallel translation K_p^t / half-sum | maximum, then sign change of the deviation | max +6.2 % at α ≈ 1.1; crosses zero at α = 3.42 (λ = 1, no slip) | convergence study of §4 (case B); Darcy limit (0.546 of half-sum) confirms the large-α side | below: Brinkman layers of the two halves interact and add friction; above: the clear liquid relieves the Darcy pressure on the interface (pressure release), which reduces the drag to 0.546 of the half-sum as α → ∞ | results §5.3 (finding), abstract, conclusion |
| 2 | fig:halfsum, normal translation | maximum of the excess, moving with λ | 22.6 % at α = 3.7 (λ = 0.5); 14.9 % at 2.9 (λ = 1); 8.7 % at 2.6 (λ = 2); 3.2 % at 3.1 (λ = 5) | dense α grid in derived.py; extrapolation in 1/α gives c1 ≈ 0.50, half the full-sphere Brinkman-layer term | O(1/α) Brinkman-layer excess, which vanishes as α → ∞ because f_n → λα²/18 equals the half-sum | results §5.3 |
| 3 | fig:asymptotics | change of scaling, O(α) → O(α²) | Darcy limits f_n → λα²/18, f_p/(λα²) → 0.0304; solver extrapolation 0.0554–0.0556 and 0.0298–0.0300 | independent check notes/checks/check_darcy_limit.py (L = 120 gives 0.572204 vs Richardson 0.572272) | Darcy regime: pressure vanishes on the interface at leading order; odd reflection | accuracy §4, results §5.1, abstract, conclusion |
| 4 | fig:p6(a), λ = 0.5 coupling | sign change | α = 3.30 (no slip), 1.10 (β = 1) | brentq on the solution; same root from regime.py | viscosity contrast (clear liquid more resistive) balanced by Darcy friction of the Brinkman layer | flow §6.1, regime map, conclusion |
| 5 | fig:regime, α_c(λ) | crossover boundary, monotone in λ | 9.41 (λ = 0.3), 3.30 (0.5), 0.44 (0.9); beyond 10 for λ = 0.2; α_c ≈ 4.3(1 − λ) near λ = 1; none for λ ≥ 1 | brentq on cached solver runs; ratio α_c/(1−λ) is 4.6, 4.2, 4.4 for λ = 0.7, 0.8, 0.9 | both contributions to the resistance contrast are linear at small α (1 − λ and α) | flow §6.1 (fig:regime), conclusion, abstract (λ = 0.5 value) |
| 6 | fig:regime, α_d(λ) | onset of Darcy-dominated loading (porous share 0.9) | 7.2 (λ = 2), 2.6 (λ = 5); not reached for λ ≤ 1 within α ≤ 10 | brentq | Darcy friction overtakes viscous resistance of the clear half | flow §6.1 |
| 7 | fig:p7(a), β_s = 1 anisotropy | maximum above 1 (reversal of anisotropy) | D_n/D_p = 1.110 at α = 0.51 | dense α grid | stress jump adds friction to parallel motion only | flow §6.1, abstract, conclusion |
| 8 | fig:p7(a), β_s = −1 | minimum | 0.56 at α ≈ 6.6 | dense α grid | negative stress jump lubricates parallel motion | flow §6.1 (value at α = 10 quoted) |
| 9 | fig:p3 stress jump, parallel translation | extrema | α ≈ 1.5 (β_s = −1) and 1.06 (β_s = 1) | dense α grid | stress jump acts through the Brinkman-layer shear, largest when the layer is comparable with the radius | results §5.2 (caption uses \valJumpPtAlpha) |
| 10 | fig:creative(a) dissipation | crossover Darcy vs viscous | α = 4.5 (normal translation) | dissipation identity closes to < 1 % | transition to the Darcy regime | flow §6.2 |
| 11 | fig:creative(c) collar reversal radius | onset | ρ_* inside r < 8 for α ≥ 0.56 | integration radius check | exchange flow closes into an eddy | flow §6.2 |
| 12 | fig:p2 slip curves | inflections | β ≈ 2.5–7.9 | dense β grid | slip effect switches off when slip length ≪ radius (β large) | results §5.1 (qualitative) |
| 13 | λ = 5 curves at α ≈ 3 | ripple | at the N_r switch | coincides with the change of N_r between α grids: discretisation artefact, within the error budget of §4 | not physical | results §5.3 note |

All values are taken from `results/numbers.json` and appear in the text through `\val...` macros, so they are
identical wherever they are stated.
