# Novelty report — Thermophoresis of a spheroid embedded in a Brinkman medium

Date: 2026-12-07. Inputs: `inputs/pipeline_idea.md`, `inputs/research_guide.md`.

## 1. The idea in one sentence
We derive, to second order in the deformation ε and by boundary collocation for finite aspect ratios, the force-free
thermophoretic velocity of an axisymmetric (oblate or prolate) aerosol spheroid translating along its axis through a
Darcy–Brinkman porous medium under temperature-jump, thermal-creep, frictional-slip and thermal-stress-slip
conditions, and show that the Brinkman screening breaks the clear-gas shape invariance of thermophoresis, so that
eccentricity and permeability become coupled.

## 2. Search log (all 2026-12-07)
Tool `rp.py search` (OpenAlex, arXiv, Semantic Scholar unless stated), 8 results per query:

| # | Query | Notes |
|---|---|---|
| 1 | thermophoresis spheroid Brinkman medium | own group's droplet paper; nothing on spheroids |
| 2 | thermophoretic motion deformed sphere porous medium | nothing relevant |
| 3 | thermophoresis aerosol particle Brinkman porous medium | Faltas et al. sphere/cylinder/cavity/Pe/concentration |
| 4 | thermophoresis slightly deformed sphere slip | Senchenko & Keh (2007) — clear gas |
| 5 | thermophoresis non-spherical particle permeable medium Darcy | nothing relevant |
| 6 | spheroidal particle porous medium creeping flow Brinkman slip | Madasu & Sarkar (2023), rotation only |
| 7 | thermophoresis aerosol spheroid temperature jump thermal creep | thermal-stress-slip spheres; Aoki et al. (2014) kinetic |
| 8 | phoretic motion nonspherical particle hydrogel Brinkman | nothing relevant |
| 9 | thermophoresis Brinkman medium, `--year-from 2023` | Faltas et al. (2023, 2023, 2025), Ayman et al. (2024), Nishad & Madasu (2025 ×2) — all spheres/cylinders |
| 10 | deformed sphere Brinkman medium translation slip | two-sphere and micropolar Brinkman papers |
| 11 | slightly deformed sphere porous medium drag, `--year-from 2022` | MHD spheroid in porous medium (drag only) |
| 12 | thermophoresis aerosol spheroids exact solution | Senchenko & Keh (2007) |
| 13 | thermophoretic motion slightly deformed sphere Mohan Brenner | Nourhani & Lammert (deformed-sphere Stokes) |
| 14 | electrophoresis deformed sphere hydrogel Brinkman, `--year-from 2023` | Ohshima gel electrophoresis (spheres/drops) |
| 15 | non-spherical particle thermophoresis porous filter | nothing relevant |
| 16 | phoresis spheroid Brinkman medium, `--year-from 2022` | nothing relevant |
| 17 | thermophoresis aerosol spheroids Keh (OpenAlex) | Keh & Ou (2004) |

Web search (WebSearch / WebFetch):
- "slightly deformed sphere" Brinkman + Madasu/Faltas/El-Sapa → Madasu, Kaur & Bucha (2021), slip spheroid translating
  in Brinkman (hydrodynamics only); Madasu & Sarkar (2023) torque; Nishad & Madasu (2025) hydrogel sphere.
- "Motion of an approximate sphere in a Brinkman medium" → Palaniappan & Pak, APS DFD 2019 abstract (drag of a
  perturbed sphere to O(ε²) in Brinkman; no thermal problem; no journal version found).
- Kundu, Dey & Prakash (JFM 2026), electrophoresis of a deformed sphere in a gel (claimed in the guide) → NOT found.
  Closest: Ganguly & Gupta (arXiv 2604.11771, 2026), shape correction to electrophoretic mobility in clear fluid.
- thermophoresis prolate/oblate spheroid porous medium 2024–2026 → nothing combining all three.
- Two broader web queries failed with a tool error and could not be rerun in that form; covered by queries 9 and 16.

## 3. Closest prior work (all in references.bib)

| Citation | What it does | Difference from this idea |
|---|---|---|
| Faltas & Ragab (2019) `faltas2019thermophoretic` | Thermo-/photophoresis of a sphere in a Brinkman medium | Sphere only; our ε → 0 limit |
| Faltas & Ragab (2021) `faltas2021thermophoresis` | Cylinder in a Brinkman fluid | 2-D, circular |
| Faltas & Saad (2023) `faltas2023thermophoresis`; Faltas, Sherief & Ismail (2023) `faltas2023thermophoresisa`; Ayman et al. (2024) `ayman2024influence`; Faltas et al. (2025) `faltas2026thermophoresis`; Nishad & Madasu (2025) `nishad2025motion` | Sphere in a cavity / small Pe / concentration / straddling an interface / micropolar hydrogel | All spherical |
| Senchenko & Keh (2007) `senchenko2007thermophoresis` | Thermophoresis of a slightly deformed aerosol sphere, O(ε), clear gas | No porous medium; O(ε) only |
| Mohan & Brenner (2006) `mohan2006thermophoretic` | Thermophoresis of a slightly deformed sphere in a viscous fluid | Clear fluid; source of the shape-invariance result |
| Keh & Ou (2004) `keh2004thermophoresis`; Williams (1986) `williams1986thermophoretic` | Exact spheroidal-coordinate thermophoresis / thermophoretic force on a spheroid | Clear gas; spheroidal coordinates do not separate the Brinkman equation |
| Madasu, Kaur & Bucha (2021) `madasu2021slow` | Slip spheroid (slightly deformed sphere) translating in a Brinkman medium: drag | Hydrodynamics only, no thermal problem or phoretic slip; **method overlap** |
| Madasu & Sarkar (2023) `madasu2023torque` | Rotation of a slightly deformed slip sphere in Brinkman | Rotation, no thermophoresis |
| Ganguly & Gupta (2026) `ganguly2026shape` | Shape correction to electrophoretic mobility of a near-sphere | Electrophoresis, clear fluid: closest analogue of our hook (shape invariance in the thin-layer limit, broken by a finite screening length) |
| Brock (1962) `brock1962theory` | Classical slip-regime thermophoresis of a sphere | Validation limit |

## 4. Verdict
**Novel (as a combination), moderate-to-high confidence (~75%).**
- No paper found treats thermophoresis of a non-spherical particle in a Brinkman (or any porous) medium.
- What overlaps: (i) the hydrodynamic perturbation machinery for a slightly deformed slip sphere in a Brinkman medium
  (Madasu et al. 2021; Palaniappan & Pak 2019); (ii) thermophoresis of a deformed sphere in a clear gas (Senchenko &
  Keh 2007; Mohan & Brenner 2006); (iii) every Brinkman thermophoresis paper of the Faltas group (spheres, cylinders).
  So "O(ε²) in Brinkman" alone is not new; the novelty is the thermal–phoretic coupling and what it reveals.
- Why not higher: the Egyptian/Indian groups publishing in this niche (Faltas, Saad, El-Sapa, Madasu, Ragab) often
  appear in journals with patchy indexing; a paper could exist in a regional journal we did not reach. Before
  submission, check Google Scholar for each of those authors' 2025–2026 lists.

Quick checks run during this stage (scratch scripts, to be redone in the project's test suite in Stage 4):
- The surface expansions of the guide (r₀, 1/r₀, n_r, n_θ) are correct to O(ε²) (numerical errors scale as ε³).
- The force formula F* = α²(U V_p* + 4π lim rψ/sin²θ) agrees exactly with direct stress integration for a sphere.
- Insulating sphere, pure thermal creep, Brinkman: U/U_gas = 9(1 + α)/(α² + 9α + 9). It tends to 1 as α → 0
  (the shape-invariant clear-gas value) and decays as 9/α as α → ∞. So the "finite Darcy-limit mobility" row of the
  guide's validation table is wrong for this model: the Darcy limit is U = O(α⁻¹).

## 5. Strong point
Permeability turns particle shape into a control parameter for thermophoresis. In a clear gas, an insulating
particle driven by thermal creep moves at a speed that does not depend on its shape. In a fibrous filter, the
Brinkman screening breaks this invariance, so oblate and prolate aerosols separate by eccentricity at a rate set by
the permeability. This matters for filter design and for sizing non-spherical particles thermophoretically.

Contribution bullets:
- The first solution for thermophoresis of a non-spherical particle in a Darcy–Brinkman medium: closed-form
  velocity to O(ε²), with temperature jump, thermal creep, frictional and thermal-stress slip, plus a boundary-
  collocation solution for arbitrary aspect ratio that validates the expansion and maps its range.
- Proof that Brinkman screening breaks the clear-gas shape invariance (Mohan & Brenner 2006), with an explicit
  shape–permeability coupling coefficient. The mechanism is that the Darcy force weighs the particle volume and the
  potential-dipole strength differently, and the two depend on ε differently.
- A second-order shape–permeability term that dominates when the Brinkman length is comparable to the particle size
  (α ≳ 1), beyond the O(ε) clear-gas theory of Senchenko & Keh (2007).
- Limits: the sphere in a Brinkman medium (Faltas & Ragab 2019), Brock (1962), the O(ε) clear-gas results, and the
  Darcy scaling U ~ α⁻¹. Plus regime maps of eccentricity effects for realistic fibrous-filter parameters.

## 6. Reviewer risks and answers
1. "Incremental: the Brinkman deformed-sphere method is known." → Lead with the shape-invariance breaking (a
   qualitative, not a parametric, result); give the coupling coefficient in closed form; cite Madasu et al. (2021)
   openly for the hydrodynamic method.
2. "Is a Brinkman model valid for aerosols in a fibrous filter?" → State the validity regime: high porosity, fibre
   spacing larger than the particle, Kn ≲ 0.1; cite filter-permeability data; discuss the ν (gas) velocity scale.
3. "Small-ε results are of limited use." → Boundary collocation for aspect ratios 0.5–2 shows where O(ε²) fails.
4. "Local thermal equilibrium between gas and fibres?" → Justify via the Biot number of the fibres; note the
   non-equilibrium extension (the related "thermally lagging matrix" idea) as future work.
5. "Darcy limit gives zero speed — physical?" → Explain: in the Darcy limit the pressure dipole carried by the slip
   flow can only be balanced by a vanishing translation; U ~ α⁻¹ is consistent with Faltas & Ragab (2019) (to verify
   against their published expression in Stage 4).
6. "The claimed Kundu et al. (JFM 2026) paper?" → Not found; do not cite it.
