# Novelty report

Input: co-author manuscript `inputs/coauthor_manuscript.pdf` (30 pp., complete paper). Task: rebuild it as a LaTeX
project without changing content, except where it is wrong or mistakenly formed. Authors: M. El Sayed,
Samar A. Mahrous, Baraa A. Ahmed (AAST). The name on the PDF is not an author.

## 1. The idea in one sentence
Quasisteady slip-flow thermophoresis of an aerosol sphere normal to a plane wall covered by a coating of finite
thickness and conductivity on an isothermal substrate, with temperature jump, frictional slip and thermal creep at the
coating surface, solved by Hankel transforms plus boundary collocation.

## 2. Search log (2026-12-03)
| # | Query | Source | Relevant hits |
|---|---|---|---|
| 1 | thermophoresis sphere coated wall finite thickness conductivity | OpenAlex/arXiv | none |
| 2 | thermophoresis aerosol particle near plane wall slip flow regime | OpenAlex/arXiv | Li & Keh microtube 2017 (ref 35) |
| 3 | thermophoretic motion sphere normal plane wall temperature jump thermal creep | OpenAlex/arXiv | S. H. Chen 1999 AST (NOT cited in manuscript) |
| 4 | thermophoretic deposition low conductivity deposit layer particle wall interaction | OpenAlex/arXiv | Chen 1999; deposition CFD papers (continuum scale) |
| 5 | phoretic motion particle near wall with coating layer conduction substrate | OpenAlex/arXiv | none (active-particle papers) |
| 6 | thermophoresis particle near porous or fouled surface boundary effect | OpenAlex/arXiv | EGR fouling CFD (no particle-scale model) |
| 7 | EGR cooler fouling thermophoresis deposit thermal conductivity self-limiting | OpenAlex/arXiv | none |
| 8 | Thermophoretic Deposition of a Sphere Normal to a Plane Surface | OpenAlex | Chen 1999; Batchelor & Shen 1985 |
| 9 | thermophoresis aerosol sphere plane wall boundary collocation (from 2023) | OpenAlex/arXiv | none on coated walls |
| 10 | thermophoresis particle wall finite thermal conductivity wall (from 2023) | OpenAlex/arXiv | none |
| 11 | thermophoresis sphere near wall with finite thickness coating layer | WebSearch | Chen & Keh, Keh & Hsu; a self-thermophoretic swimmer near an isothermal wall (arXiv 2011.11407) |

## 3. Closest prior work
| Work | What it does | Difference |
|---|---|---|
| Chen & Keh 1995 (ref 4) | Sphere normal to a plane wall, bipolar coordinates, wall slip/jump/creep | Bare wall, isothermal substrate surface |
| S. H. Chen 1999 AST (`chen1999thermophoretic`) | Method of reflections, sphere normal to a wall or free surface | Asymptotic, bare wall; **missing from the manuscript, should be cited** |
| Keh & Hsu 2005 (ref 5) | Photophoresis normal to isothermal wall, Hankel + collocation | Same method; bare isothermal wall |
| Keh & Chang 2006 (ref 8) | Thermophoresis perpendicular to two walls | Isothermal no-slip walls |
| Keh & Chen 2003 (ref 33) | Parallel to one or two walls | Bare walls, parallel motion |
| Park et al. 2018; Hoard et al. 2008 (refs 11, 12) | EGR cooler fouling experiments | Motivation only, no particle-scale theory |

## 4. Verdict
**Novel** (confidence: high for thermophoresis; medium-high for "any phoretic motion"). No analysis of thermophoresis,
or of other phoretic motion of a particle, near a wall covered by a conducting layer of finite thickness was found.

## 5. Strong point
A low-conductivity coating turns the wall's thermal condition from a fixed boundary value into a field the particle
disturbs, so thermal creep along the coating dominates: it slows and can arrest conducting particles while
accelerating poorly conducting ones.
- Closed-form thermal reflection factor Phi(tau) containing isothermal/insulated limits and the thin-coating
  series-resistance law (added jump d*/k_c*).
- Separation of the coating's thermal effect from creep along it (creep ~60% of the reduction for k*=10).
- Full parametric map up to a/b = 0.99, validated against 134 published values.
- Stable arrest of deposition at a finite gap (0.04a to 1.06a).

## 6. Reviewer risks
- Continuum validity for a/b > 0.9 (addressed in Sec. 4.7 of the manuscript).
- Smooth, homogeneous coating vs. porous real deposits (stated as a limitation).
- The code is not public; validation tables and the Mathematica cross-check answer this.
- Missing citation of S. H. Chen 1999 (add).
