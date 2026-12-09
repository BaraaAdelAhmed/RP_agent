# Novelty report (Stage 2, 2026-12-09)

## 1. The idea in one sentence
We compute the thermophoretic velocity of an aerosol sphere moving normal to a permeable, heat-conducting Brinkman bed
(Ochoa-Tapia–Whitaker stress-jump interface) while it is confined off-centre (d1 ≠ d2) between two rigid side walls
resting on the bed. This is a fully three-dimensional problem with three boundaries, solved semi-analytically: exact
Fourier-space images of every Lamb mode and point force at the floor, with least-squares collocation on the sphere,
the wall faces and the sealed strips under the walls.

## 2. Search log (all on 2026-12-09)
Tool `rp.py search` (OpenAlex + arXiv; Semantic Scholar rate-limited), plus WebSearch.
| # | Query | Source | Relevant hits |
|---|---|---|---|
| 1 | thermophoresis aerosol sphere two plane walls Keh | OpenAlex, arXiv | Chen 1999; Keh & Li 2017 |
| 2 | thermophoresis of an aerosol sphere perpendicular to two plane walls | OpenAlex | Keh & Chang 2006 |
| 3 | thermophoresis aerosol sphere parallel to two plane walls | OpenAlex | Keh & Chen 2003 |
| 4 | thermophoresis spherical particle permeable microchannel thermal stress slip Faltas | OpenAlex | Faltas et al. 2023 (PRFluids) |
| 5 | thermophoresis sphere normal to porous plane Brinkman | OpenAlex | Aamer et al. 2025 (droplet in Brinkman); none at an interface |
| 6 | thermophoresis sphere normal to porous interface Brinkman stress jump | OpenAlex, arXiv | none |
| 7 | thermophoresis aerosol particle near permeable wall porous medium | OpenAlex, arXiv | only boundary-layer/nanofluid papers |
| 8 | thermophoresis spherical particle rectangular channel walls | OpenAlex, arXiv | none (nanofluid papers only) |
| 9 | sphere in a corner two perpendicular walls Stokes flow | OpenAlex, arXiv | Romanò et al. 2020; Dauparas & Lauga 2018; Chen & Keh 2025 |
| 10 | sphere near fluid porous interface three-dimensional creeping flow | OpenAlex, arXiv | none relevant |
| 11 | Stokeslet near Brinkman half-space Green function | OpenAlex, arXiv | Richardson & Power 1996; Daddi-Moussa-Ider & Vilfan 2025 |
| 12 | particle motion in rectangular microchannel porous bottom | OpenAlex, arXiv | none |
| 13 | thermophoretic deposition porous substrate particle (≥2023) | OpenAlex, arXiv | none |
| 14 | sphere translating normal to porous layer between walls (≥2023) | OpenAlex, arXiv | Keh group composite-sphere/wall papers (2023–2025) |
| 15 | Cartesian representation sphere parallel walls Bhattacharya Blawzdziewicz Wajnryb | OpenAlex, arXiv | Bhattacharya et al. 2005 |
| 16 | sphere moving in a rectangular duct creeping flow resistance | OpenAlex | none in creeping flow |
| 17 | thermophoresis aerosol sphere naturally permeable plane wall | OpenAlex | Said et al. 2024 (thermocapillary, permeable cavity) |
| 18 | axisymmetric motion slip sphere porous interface stress jump Faltas | OpenAlex | Keh group slip papers; El-Sapa 2026 |
| 19 | sphere approaching Brinkman porous medium interface lubrication | OpenAlex | Faltas et al. 2026 CJP (oscillating porous sphere near Brinkman half-space) |
| 20 | thermophoresis in corner or slit channel boundary effects (≥2022) | OpenAlex | none |
| 21 | particle deposition onto filter membrane microchannel side walls Stokes | OpenAlex | none in creeping flow |
| 22 | point force near interface clear fluid porous medium image system | OpenAlex | none |
| 23 | motion of a sphere parallel to porous wall Brinkman half space | OpenAlex | Khabthani et al. 2012; Richardson & Power 1996 |
| 24 | thermophoretic transport colloidal particle porous media planar wall | OpenAlex | Ragab, Faltas & Saad 2025 |
| W1 | thermophoresis aerosol sphere perpendicular to porous Brinkman interface stress jump semi-analytical | WebSearch | Faltas 2021; Saad & Faltas 2020 (straddling a micropolar interface); Faltas 2023 |
| W2 | sphere creeping motion rectangular channel porous bottom side walls collocation Green function 3D | WebSearch | Elasmi & Feuillebois porous-slab Green function; no 3-boundary match |
| W3 | Green tensor Stokes flow bounded by porous slab, Sellier, Feuillebois | WebSearch | Khabthani et al. 2012; Elasmi & Feuillebois 2003 |
| W4 | thermophoresis near Brinkman half-space/porous interface, Faltas, Sherief 2024–2026 | WebSearch | Ragab et al. 2025; Faltas et al. 2023 (PoF, Brinkman medium); no interface-normal case |

## 3. Closest prior work
| Citation | What they do | Difference from this idea |
|---|---|---|
| Faltas, Sherief, Allam & Ahmed 2021 (EJMB/F) \cite{faltas2021axisymmetric} | Slip sphere translating normal to a Brinkman half-space with stress jump; Hankel transforms plus collocation; isothermal, no side walls | Isothermal and unbounded laterally; axisymmetric (m = 0 only). Here: thermophoresis, heat conduction into the bed, side walls, all (n, m) modes in 3D |
| Faltas, Sherief, Allam, Nashwan & El-Sayed 2023 (PRFluids) \cite{faltas2023thermophoresis} | Thermophoresis normal to two parallel Beavers–Joseph–Saffman walls (no penetration, small K, Darcy outside); walls at the far-field temperature; axisymmetric | Here: a penetrable Brinkman bed with stress jump and any permeability, heat conduction into the bed, and side walls perpendicular to the bed that break axisymmetry |
| Keh & Chang 2006 (AIChE J.) \cite{keh2006thermophoresis} | Thermophoresis normal to two rigid parallel walls; Hankel transforms plus collocation | Rigid walls, axisymmetric. Here the floor is porous and conducting, and the confinement is lateral |
| Keh & Chen 2003 (AIChE J.) \cite{keh2003thermophoresis} | Thermophoresis parallel to one or two rigid walls at any position (d1 ≠ d2); Ganatos-type Fourier transforms plus collocation | Closest geometry for the side walls, but there is no floor. Here a porous floor is added, normal to the motion, so the problem becomes three-boundary and 3D |
| Chen 1999 (Aerosol Sci. Technol.) \cite{chen1999thermophoretic} | Thermophoresis normal to one plane (wall or free surface) by reflections | Single plane, asymptotic. A limit of the present problem |
| Ragab, Faltas & Saad 2025 (PoF) \cite{ragab2025modeling} | Thermophoresis of a sphere INSIDE a Brinkman medium, normal to an impermeable wall | The particle is in the porous medium, and there is no clear-fluid/bed interface and no side walls |
| Romanò, des Boscs & Kuhlmann 2020 (EJMB/F) \cite{romano2020forces} | Forces and torques on a sphere near a rigid dihedral corner (numerical) | Rigid corner, isothermal. Benchmark for the wall–floor part in the rigid limit |
| Khabthani, Sellier, Elasmi & Feuillebois 2012 (JFM) \cite{khabthani2012motion} | 3D particle near a porous slab; Green function of the slab (Darcy plus BJ slip); boundary integrals | Gives a 3D porous-boundary Green function, but with a Darcy slab and BJ slip and no side walls or heat. Its warning that BJ slip breaks the classical boundary-integral method supports our representation (no integral over the interface) |
| Bhattacharya, Bławzdziewicz & Wajnryb 2005 (Physica A) \cite{bhattacharya2005many} | Lamb multipoles plus Fourier "Cartesian representation" for spheres between parallel walls | Method precedent for converting Lamb modes into Fourier/plane-wave form. Rigid parallel walls only |
| Ahmed, Zaky, Abbas & Mahrous 2025 (Chin. J. Phys.) \cite{ahmed2025dynamics} | Author's own: sphere oscillating normal to two rigid plates in a Brinkman medium; Hankel plus collocation | Method lineage (author's style); different physics and geometry |

## 4. Verdict
Novel, with moderate-to-high confidence (about 75 %).

What overlaps: each ingredient exists on its own.
- Thermophoresis next to planes: Keh 2003 and 2006, Chen 1999, Faltas 2023.
- Sphere normal to a stress-jump Brinkman bed: Faltas 2021 (isothermal).
- Sphere near a rigid corner: Romanò 2020; 3D porous-slab Green functions: Khabthani 2012.
- Lamb-to-Fourier conversion: Bhattacharya 2005.

What we did not find:
- Any thermophoresis (or other phoretic) problem with a clear-fluid/Brinkman interface where the particle is outside
  the bed.
- Any creeping-flow particle problem with lateral side walls above a porous bed, isothermal or thermal.
- Any exact 3D (all m) image system for Lamb modes at a stress-jump Brinkman interface.

Reasons for less than full confidence:
- The Faltas–Sherief–Keh groups publish fast. A single-interface thermophoresis paper (sphere normal to a Brinkman
  stress-jump bed, no walls) could appear or exist outside the indexed sources. That would remove one sub-novelty but
  not the confined 3D problem.
- Recent Keh-group papers on spheres near walls (2023–2025) are listed but were not all read in full.

## 5. The strong point
The first solution for a phoretic particle confined laterally above a permeable, heat-conducting bed. It shows how the
side walls and the bed together set the deposition speed, and it introduces exact 3D image fields at a stress-jump
Brinkman interface that make the floor exact for every Lamb mode.

Contribution bullets (end of the Introduction):
- An exact image system, in Fourier space, for every Lamb mode (n, m) and for a point force at a planar clear-fluid/
  Brinkman interface with the Ochoa-Tapia–Whitaker stress jump. It is reduced to one-dimensional Hankel integrals and
  generalizes the axisymmetric (m = 0) solution of Faltas et al. (2021) to three dimensions.
- The analogous exact thermal images for a heat-conducting bed. With them we solve thermophoresis of an aerosol sphere
  normal to a porous bed between two side walls resting on it, with the sphere off-centre (d1 ≠ d2), by a hybrid
  image-plus-collocation method.
- Quantification of how lateral confinement and bed permeability, bed conductivity and the stress-jump coefficient
  combine in the thermophoretic deposition velocity, with validated limits: Keh & Chang 2006 and Chen 1999 (rigid
  floor), Faltas 2021 (isothermal drag), Keh & Chen 2003 type side-wall effects (floor far away), and the unbounded
  value.
- Closed-form far-field and near-contact asymptotics that bracket the numerical results and serve as design formulas
  for thermophoretic precipitators and samplers with porous collectors in confined channels.

## 6. Reviewer risks and answers
1. "The sphere off-centre would also drift sideways; reporting F_z only is incomplete." Answer: state that the sphere
   is held on its vertical path (or that its lateral velocity is not computed). Better: compute the lateral force
   anyway at no extra cost and show it is small, or keep it as a remark. The author prefers F_z only; we will justify
   it explicitly.
2. "Walls resting on a semi-infinite bed: is the sealed strip realistic? Is the junction regular?" Answer: microchannel
   bonded on a porous substrate; local corner analysis plus numerical convergence near the junction.
3. "Validity of continuum Brinkman with stress jump at aerosol (gas) scales." Answer: high-porosity fibrous filters
   with pore size much larger than the mean free path; give a parameter table with Kn based on pore size.
4. "Convergence and accuracy of a 3D collocation with thousands of unknowns." Answer: convergence tables in N and M,
   wall residuals, condition numbers, and reproduction of the 2021 and Keh benchmarks to 4–5 figures.
5. "Incremental relative to the group's 2021 and 2023 papers." Answer: lead with the 3D exact images and the lateral
   confinement; those papers are axisymmetric single-geometry studies.
6. "Thermal boundary conditions on the walls." Answer: walls carry the far-field linear temperature (conducting) as in
   Keh & Chen 2003; the insulated case is an option for a sensitivity remark.
