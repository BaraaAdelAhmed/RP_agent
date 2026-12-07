# Changes of behaviour (2nd draft)

Source: `rp.py curves` on figures/data, plus the closed forms. Nothing was rerun; the locations come from saved data or exact roots.

| Figure / curve | Kind | Exact location and dependence | Verified | Mechanism | Stated in |
|---|---|---|---|---|---|
| fig10a, creep only, U1 | minimum | α = 9.239, the root of α³−6α²−27α−27; U1 = −0.4189 | sympy (draft2_checks.py); collocation grid gives 9.31 (grid spacing) | crossover from the α² screening of the added-mass dipole to the Darcy decay ~9/α | results (fig10 discussion), abstract, conclusion, strongest_points |
| fig10a, k* = 0.1, 1, 10, 100 | minimum | α ≈ 6.5, 4.8, 3.3, 3.5 (from saved curves) | read from data; plausible, not proven | Darcy regime earlier when conduction short-circuits the driving (stated as suggestion) | results |
| fig10a, creep only | asymptote | −4α²/15 for α→0, −72/(5α) for α→∞ | closed form; dotted overlay in fig10a | added-mass Darcy force; Darcy decay | analysis eq:U1hook, results, fig10 caption |
| fig10b, creep only, U2 | sign change | α = 2.19 (U2 < 0 below) | saved curve | — (second-order geometry of the added mass); not explained further | results |
| fig10b, k* = 0.1, U2 | sign change ×2 | α = 0.36 and 1.24 | saved curve | as above | results |
| fig02b, prolate err2 | sign change of the error (dip) | \|ε\| ≈ 0.069 | two-term fit: c3 = 1.635e-3 on both branches, c4 = ±0.02 | c3\|ε\|³ − c4ε⁴ vanishes at \|ε\| = c3/\|c4\| ≈ 0.069 | results (validation) |
| fig04, all χ | separation onset | curves separate for α ≳ 0.3; 3.6 % / 6.9 % at α = 1 | saved data | screening length comparable with the particle | results |
| fig06 | plateaus in k* | k* → 0 and k* → ∞, transition at k* ~ 1 | figure review | short-circuit of the tangential gradient; temperature jump sets the plateau | results |
| fig09 | linear in C_h* | exact (ChNonlin 3e-16) | numbers.json | linearity of the problem | results |
| fig09b (new sign), k* = 10 | sign change of U* | Ch* = 0.236 (α = 0) to 0.238 (α = 30); sphere exactly (1+k*Ct*)/(k*−1−k*Ct*) = 0.25 | saved data (exact linear transform) + sympy | thermal stress slip opposes creep when the gas-side normal gradient changes sign (k* > 1) | results (Ch paragraph), abstract KR4, conclusion |
