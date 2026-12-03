# Key findings (1st draft, Pass 4)

Main points of Sec. 6 "Results for two spheres", in the order the reader meets them:

1. Wall confinement (6.1): the no-slip wall confines the displaced fluid (ring vortex, Fig. 2a) and raises the drag on
   sphere 1 to 200.7 at a1/z0 = 0.995, against 52.8 for a free surface; wall slip removes most of this.
2. Near-contact regimes (6.2): 1/δ, 1/(4δ), ln(1/δ), with the extensional logarithm (Fig. 8, Table 8).
3. Pair interaction and wall screening (6.3): the wall raises the self-resistance and weakens the coupling; the outer
   sphere carries most of the sensitivity to spacing, size and wall slip.

## Findings in blue (\finding)

| # | Statement | Evidence | Not an artefact because | Support | Location |
|---|---|---|---|---|---|
| 1 | Wall slip acts when the slip length is of the order of the gap | Fig. 6 half-change at ℓ_w ≈ 0.22a1, 0.10a1 vs gaps 0.25a1, 0.11a1 | Converged (tolerance 2e-6), consistent with g(χ) of Eq. (26) | Vinogradova 1995 (Langmuir 11, 2213): film-drainage correction departs from no-slip when slip length ~ film thickness | results.tex, Sec. 6.1 |
| 2 | Extensional stresses add (1/3) ln(a1/δ), missed by the Reynolds equation with slip | Table 8 within 2 %; Lai & Keh bubble pair 0.494 vs 0.5 | Two independent data sets; single-sphere check 0.886 vs 0.889; sympy check of App. E algebra | Davis, Schonberg & Rallison 1989 (Phys. Fluids A 1, 77): lubrication force between drops with mobile interfaces, nearly uniform film flow | Sec. 6.2 |
| 3 | Three near-contact regimes set by which surfaces slip | Fig. 8, Table 8 | Converged to δ = 1e-3 a1; coefficients within 1.4 % of Eq. (27) | Vinogradova 1995 (factor 1/4 for one slipping surface); Hocking 1973 (J. Eng. Math. 7, 207): slip removes the 1/δ singularity | Sec. 6.2 |
| 4 | Maximum of the outer-sphere drag only if it is not the larger sphere (a1/z0 = 0.5) | Fig. 10(b) | Converged; hedged to the computed range | Elasmi et al. 2003 (maximum for identical spheres) | Sec. 6.3 |
| 5 | Wall screening of the pair coupling: −H12 down 23 % (identical), 35 % (a2/a1 = 2) at a1/z0 = 0.9 | Figs. 15, 16; Tables 9, 11 | Reciprocity to 5e-7; same trend in the far-field theory Eq. (25) | Blake 1971 (image system); Elasmi et al. 2003 (proposed the screening) | Sec. 6.3 |

All five references were confirmed in references.bib with DOIs (davis1989lubrication added in this pass with `rp.py addref`).
