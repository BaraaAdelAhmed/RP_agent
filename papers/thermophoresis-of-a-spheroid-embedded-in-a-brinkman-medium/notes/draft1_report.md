# 1st-draft report

Results were NOT rerun (the author asked for this). The `numbers` staleness warning is a file-mtime artefact of the git rebase and a tick-only figure-script change.

## Changes by section
- Formulation: shorter sentences, four numbered assumptions, physical meaning of each slip term, frictional slip written with the rate of strain (Cm* = C_m ℓ/b exact), Darcy limit and screening length defined.
- Analysis: Δ_n solvability argument; App B construction moved into Sec 3.2; added-mass law eq:addedmass and Brinkman layer defined; Darcy exponent finding.
- Collocation: M → N_c; convergence number added.
- Results: benchmark table tab:coefficients moved into Sec 5.1; "<20%" claim softened; k*=10 example → carbonaceous particle; precipitator stated as expected consequence.
- Appendix: App B removed; force-formula proof tidied; drag finding with Neale et al.
- Abstract/Introduction/Conclusion: Darcy-exponent result added; Introduction kept as guide points.
- Bib: +Morrison 1970, Batchelor 2000, Neale 1973 (20 entries).

## Verification
Static compile clean (20 cites, 72 labels, 12 TODOs); sympy checks in notes/checks pass; lint mean sentence 32.2 words (was 36.0).

## Remaining TODOs
Thermal-stress slip C_h sign; Lamb citation; Mohan & Brenner comparison; reference for conducting-particle selectivity; which drag Faltas & Ragab used.

## Simulated referee comments
1. Verify the C_h sign against Sone's kinetic theory.
2. The collocation range (χ 0.6–1.6, α ≤ 30) should be justified by an error budget.
3. Give realistic α and k* for real filters (HEPA fibres, soot, salt).
4. Compare with published spheroid thermophoresis results (Keh & Ou) at α=0.
5. The drag-discrepancy claim against Faltas & Ragab needs direct checking.
6. Streamline figures would help show the Brinkman layer.
