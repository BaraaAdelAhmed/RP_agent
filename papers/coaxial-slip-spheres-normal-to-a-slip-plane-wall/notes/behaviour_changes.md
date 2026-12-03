# Changes of behaviour (2nd draft)

Located by root finding / bounded minimisation on the solver (`notes/checks/behaviour.py`, output
`notes/checks/behaviour.out`), each re-located at M + 20: every location and value agreed to at least 9 digits, so
none is a truncation artefact.

| Figure / curve | Kind | Exact location and dependence | Mechanism | Stated in |
|---|---|---|---|---|
| spacing_equal, F2 (identical spheres) | maximum | 1.0730 at (a1+a2)/d12 = 0.244 (a1/z0 = 0.5); 1.1047 at 0.346 (0.8); 1.1186 at 0.394 (0.95): moves to closer spacing as the wall is approached | rising wall correction of sphere 2 as it nears the wall vs. shielding by sphere 1, which wins when the spheres are close | results 6.2, Fig. spacing_equal; Elasmi et al. (2003) report it for no-slip spheres |
| spacing_equal, F1 | monotone (no maximum) | drops 34.5 % (unbounded), 3.7 % (0.9), 1.9 % (0.95) | the gap flow near the wall dominates; no blocking | results 6.2 (disagreement with Elasmi et al. discussed) |
| spacing_unequal, F2 | maximum disappears with size ratio | 1.0075 at 0.056 (a2/a1 = 0.25); 1.0225 at 0.104 (0.5); 1.0730 at 0.244 (1); 1.1143 at 0.391 (1.25); none for 1.5 (maximum at the end of the range, 0.99) — onset between 1.25 and 1.5 | a smaller sphere 1 cannot shield a much larger sphere 2 enough to offset its growing wall correction | results 6.2 (finding), abstract, conclusion, strongest point 5 |
| spacing_unequal, F1 (a2/a1 = 0.25) | minimum | 2.0539 at 0.608 | a small trailing sphere first shields, then near contact adds resistance to the gap flow | results 6.2 |
| wallslip_equal, F1 | transition (half-change) | βw a1/η = 1.77, 5.36, 10.7, 20.9 for a1/z0 = 0.5, 0.8, 0.9, 0.95; slip length = 0.75–0.90 × gap | wall slip enters through σ(k) = 2/(1 + 2ℓw k) and the gap selects k ~ 1/δ | results 6.1 (finding), regime map, conclusion, strongest point 5 |
| velratio, F2 | sign change | U2/U1 = −H21/H22 = 0.609 (unbounded), 0.510 (0.3), 0.473 (0.5), 0.448 (0.7), 0.438 (0.8), 0.429 (0.9) | wall screening of the push of sphere 1 on sphere 2 | results 6.2 ("0.61 → 0.43") |
| contact (a, b) | change of scaling | 1/δ (both no-slip), 1/(4δ) (one slips), ln(1/δ) (both slip); within 2 % of the asymptote at δ = 10⁻³a1 for ℓ ≥ a1, 8 % for ℓ = 0.1a1; log slopes within 1–5 % | which surfaces carry shear in the gap; extensional plug-flow term (1/3)ln | results 6.1, regime map Fig. contact(c), Table nearcontact, abstract, conclusion |
| contact (c) | regime boundaries | local exponent 0.5 at ℓ ≈ δ on each axis | lubrication theory | caption and results 6.1 |
| three-sphere chain | — | sphere 1 changes by `\valChainChange` % when a third sphere is added; middle sphere loses a third | the wall gap flow controls sphere 1 | results 6.2, conclusion |
