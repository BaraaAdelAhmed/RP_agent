# Novelty report

Input: the co-author's finished manuscript (`inputs/coauthor_manuscript.pdf`, 30 pp., M. El Sayed) and the authors'
LaTeX structure (`inputs/structure_main.tex`, `inputs/structure_ref.bib`). Task: rebuild the manuscript's mathematics,
tables and figures inside the structure of `structure_main.tex`. Authors (as in the PDF): M. El Sayed, A. S. Aamer,
Baraa A. Ahmed, Samar A. Mahrous (corresponding).

## 1. The idea in one sentence
Axisymmetric Stokes flow of a chain of coaxial spheres with Navier slip translating along their line of centres
normal to a plane wall that also slips, solved by singular spherical solutions plus a Fourier–Bessel wall field
whose two spectral functions are obtained in closed form (the wall slip enters only through
σ(k) = 2β_w/(β_w + 2ηk)), with collocation on the particles, and checked against a point-force theory and a
slip-lubrication theory derived in the paper.

## 2. Search log (2026-12-03, quick scoop check only)
| # | Query | Source | Relevant hits |
|---|---|---|---|
| 1 | slip spheres translating normal to plane wall (from 2022) | OpenAlex/arXiv | Liao & Keh 2022 (rotation, one sphere); Tsai & Keh 2023 (rotation, chain, no wall) |
| 2 | two slip spheres moving perpendicular to a slip plane wall | OpenAlex/arXiv | Chen & Keh 2025 (one slip sphere, slip walls); slip spheres side by side 2015 (no wall) |
| 3 | multiple spheres approaching plane wall axisymmetric Stokes flow | OpenAlex/arXiv | Lai & Keh 2026 (chain of slip spheres, no wall); Chou & Keh 2024 |
| 4 | sphere approaching slip wall lubrication Navier slip drag logarithmic | OpenAlex/arXiv | reviews of slip only |
| 5 | coaxial spheres line of centers near plane wall collocation Hankel transform | OpenAlex/arXiv | none |
| 6 | hydrophobic particle pair sedimenting toward superhydrophobic surface | OpenAlex/arXiv | none |

Semantic Scholar was rate-limited. This is not the full stage-2 search (8+ queries plus WebSearch).

## 3. Closest prior work (from the manuscript's review, confirmed by the searches)
| Work | What it does | Difference |
|---|---|---|
| Elasmi, Berzig & Feuillebois 2003 | Several no-slip spheres normal to a no-slip wall, boundary integrals | No slip anywhere; Stokeslet-number dependent accuracy |
| Lai & Keh 2026 | Chain of slip spheres, collocation | Unbounded fluid, no wall |
| Chen & Keh 2025 | One slip sphere normal to one or two slip walls, Hankel + collocation | One sphere only |
| Hocking 1973 | Slip sphere close to a wall, two adjacent spheres, bispherical coordinates | Pair or wall, not both |
| Yao et al. 2019 | Two porous spheres on the axis of a cylinder | Porous, tube instead of slip plane |
| Cox & Brenner 1967 | Lubrication drag of a no-slip sphere near a no-slip wall | No slip, single sphere |

## 4. Verdict
Partially searched; no overlapping work found. Likely novel (moderate confidence): no paper found treats several
slip spheres near a slip wall, and the slip-lubrication result with extensional stresses (Eq. 20 of the PDF) was not
found either.

## 5. Strong point
The wall screens the pair interaction and near contact the resistance is set by which surfaces slip
(1/δ, 1/(4δ), or a logarithm with an extensional-stress term that the Reynolds equation with slip misses by up to a
factor of 3).
- Closed-form wall spectral functions with the wall slip entering only through σ(k).
- Validation against Brenner, Cox–Brenner, Lai–Keh, Elasmi et al., and new point-force and slip-lubrication limits.
- Wall screening of the coupling: −H12 reduced by 23% (identical) and 35% (a2/a1 = 2) at a1/z0 = 0.9.
- Three near-contact regimes and the extensional logarithm (1/3) ln(a/δ).

## 6. Reviewer risks
- Perfectly slipping pair near contact (2a/d12 = 0.999) did not converge: stated as a limitation.
- Disagreement with Elasmi et al.'s maximum in the drag at δ = 0.01a1: explained by their Stokeslet-number sensitivity.
