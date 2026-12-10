# Novelty report — sphere bisected by a permeable clear-fluid/porous interface

## 1. The idea in one sentence
We compute the full quasi-steady 6x6 hydrodynamic resistance and mobility matrix (five independent scalar
coefficients) of a slip-surface solid sphere bisected by the permeable planar interface between a clear viscous
fluid (Stokes equations) and a fluid-saturated porous medium (Brinkman equations with an effective viscosity
different from the fluid viscosity). Velocity and normal stress are continuous across the interface and the
tangential stress jumps (Ochoa-Tapia–Whitaker). The method is semi-analytical: exact separable series in each half
space, with the sphere and interface conditions imposed by collocation.

Model decisions (author, Stage 1): permeable interface; full resistance matrix (normal and parallel translation,
rotation about normal and in-plane axes); semi-analytical method; the same Basset slip coefficient on both halves of
the sphere; effective (Brinkman) viscosity mu_e different from the fluid viscosity mu; generic journal for now.

## 2. Search log (2026-12-10)
Tool `rp.py search` (OpenAlex + arXiv + Semantic Scholar; Semantic Scholar was intermittently rate-limited, HTTP 429):
1. "sphere straddling interface clear fluid porous medium Brinkman Stokes"
2. "particle at interface between fluid and porous medium resistance slip"
3. "sphere bisected by interface two immiscible fluids arbitrary viscosity ratio 90 degree contact angle"
4. "sphere straddling interface between clear fluid and porous medium"
5. "particle partially embedded in porous medium Stokes Brinkman coupled flow"
6. "sphere at fluid porous interface stress jump Ochoa-Tapia Whitaker drag"
7. "half-immersed sphere permeable interface hydrodynamic resistance"
8. "sphere moving near a porous half-space Brinkman interface drag torque"
9. "particle settling onto sediment bed interface Stokes Brinkman drag"
10. "resistance matrix sphere touching porous medium interface creeping flow"
11. "spherical particle penetrating porous layer Stokes flow collocation"
12. "Stokes Brinkman coupled problem sphere semi-infinite porous medium slip"
13. "sphere interface porous medium clear fluid Brinkman" with `--year-from 2023`
14. Title look-ups for the straddling-sphere literature (O'Neill et al.; Dörr et al.; Danov et al.; Pozrikidis;
    Saad & Faltas; Zhou et al.).

WebSearch:
- "sphere straddling interface between clear fluid and porous medium Brinkman Stokes resistance" (extended)
- "particle half-embedded in porous bed partially buried sphere Stokes flow drag permeable bed interface"
- "spherical particle partially immersed in Brinkman medium fluid-porous interface translation rotation 2024 2025"
- "particle straddling fluid-porous interface / clear fluid-porous sphere bisected Stokes-Brinkman semi-analytical"
  (extended)
- "sphere straddling interface two viscous fluids arbitrary viscosity ratio drag coefficient Danov Dörr Pozrikidis"

Raw outputs are in `notes/search_raw.txt` and `notes/search_raw_recent.txt`.

## 3. Closest prior work
| Work | What it does | Difference from this idea |
|---|---|---|
| O'Neill, Ranger & Brenner (1986) `oneill1986slip` | Slip sphere half-submerged at the free surface of a clear fluid; exact 5-coefficient resistance matrix | Free (stress-free, impermeable) surface; one fluid only; no porous medium |
| Faltas, Sherief, Allam & Ahmed (2021) `faltas2021mobilities` | Same, with a Brinkman medium below a free surface; exact series, resistances and mobilities | The other side is passive (gas); interface impermeable and shear-free; no clear-fluid flow, no coupling |
| Faltas et al. (2026) `faltas2026thermophoresis` | Thermophoresis of the same half-submerged sphere at a Brinkman free surface | Same free-surface geometry; phoretic, axisymmetric only |
| Saad & Faltas (2020) `saad2020thermophoresis` | Thermophoresis of a sphere straddling a micropolar free surface | Free surface, micropolar fluid, no porous medium |
| Faltas et al. (2021) `faltas2021axisymmetric` | Slip sphere moving normal to a Stokes–Brinkman interface with stress jump, collocation | Sphere wholly in the clear fluid, away from the interface; axisymmetric only |
| Damiano et al. (2004) `damiano2004motion` | Sphere translating and rotating parallel to a Brinkman half-space | Sphere wholly in the Stokes region; not bisected |
| Khabthani, Sellier & Feuillebois (2012) `khabthani2012motion` | Sphere in shear flow along a porous slab | Sphere above the slab, not penetrating it |
| Faltas et al. (2025) `faltas2025migration` | Porous sphere near a non-deformable fluid–fluid interface, collocation | Particle is porous and lies off the interface; interface fluid–fluid |
| Dörr, Hardt, Masoud & Stone (2016) `dorr2016drag` | Drag of a sphere at a fluid–fluid interface, small viscosity ratio, any contact angle | Two clear immiscible fluids, impermeable interface; no porous medium |
| Danov, Dimova & Pouligny (2000) `danov2000viscous` | Drag on a sphere straddling a flat or spherical interface | Clear fluids, impermeable interface |
| Pozrikidis (2007) `pozrikidis2007particle` | Boundary-integral study of a particle near and inside a fluid–fluid interface | Clear fluids, impermeable interface |
| Zhou, Vlahovska & Miksis (2022) `zhou2022drag` | Drag of particles trapped at a liquid interface; notes that uniform flow past a sphere is exact at the equator for any viscosity ratio | Clear fluids, impermeable interface; gives a useful exactness check |

Supporting: Ochoa-Tapia & Whitaker (1995) `ochoatapia1995momentum` (stress-jump condition), Brinkman (1949)
`brinkman1949calculation`.

## 4. Verdict
**Novel**, with medium–high confidence (about 80%).

None of the 14 database queries or 5 web searches found any study of a particle bisected by a permeable
clear-fluid/porous interface, under any model (Stokes–Darcy or Stokes–Brinkman, with or without a stress jump),
analytical or numerical. There are two neighbouring families:
(i) straddling particles at an impermeable free surface or fluid–fluid interface, which include the author's own
2021 and 2026 papers;
(ii) particles near, but not penetrating, a porous half-space or slab.
This idea sits exactly between the two.

The residual risk is a thesis, or a conference or regional-journal paper, that the databases do not index. The
nearest are the Faltas-group papers, which we know. A second residual risk is numerical work on spheres partly
buried in sediment beds within the geophysics or bed-load literature. Those works use resolved-pore or DEM models,
not Brinkman continuum resistance matrices, so they would not overlap in method or result.

## 5. The strong point
This is the first resistance and mobility theory for a particle that sits across a permeable fluid–porous
boundary, where both halves are loaded and the two flows are coupled through the interface. It shows how
permeability, the effective-to-fluid viscosity ratio and the interfacial stress jump control the particle's
translation, rotation and translation–rotation coupling as it crosses into a porous medium, and it contains the
author's earlier free-surface results and the unbounded Stokes sphere as exact limits.

Contribution bullets:
- A Stokes–Brinkman formulation for a slip sphere bisected by a permeable interface, with continuity of velocity
  and normal stress and the Ochoa-Tapia–Whitaker tangential stress jump. Because no fluid–fluid contact line exists,
  the no-slip limit beta -> infinity is expected to stay finite (to be confirmed by a local corner analysis and
  numerically). This is in contrast to O'Neill et al. (1986), where the resistance diverges logarithmically.
- A semi-analytical solution for all five independent resistance coefficients (k_par^t, k_perp^t, k_par^r,
  k_perp^r, k^c). It combines exact separable series in each half space (Legendre/Gegenbauer series with r^n in the
  clear fluid, modified spherical Bessel functions in the porous medium) with collocation on the sphere and the
  interface, and its convergence is demonstrated.
- Exact benchmarks: the unbounded slip sphere (Basset), reached as alpha -> 0 with mu_e = mu and no stress jump;
  the unbounded Brinkman sphere, reached when both sides carry the same medium; and the Darcy limit
  alpha -> infinity. The free-surface results of O'Neill et al. (1986) and Faltas et al. (2021) are not limits of
  the permeable model; they serve as comparisons that show what interface permeability changes.
- The translation–rotation coupling created by the interface's asymmetry (absent in an unbounded fluid). Its sign
  and size are mapped against permeability, viscosity ratio and stress jump, with the mobilities and diffusivities
  relevant to the transport of colloids, drug carriers and microorganisms into gels, biofilms, tissue and sediment
  beds.

## 6. Reviewer risks and answers
1. "A flat interface through the sphere's equator is artificial." The interface is a modelling surface, not a
   capillary one. A rigid porous matrix does not deform, and the 90-degree, half-immersed configuration is the
   natural canonical case (as in all the straddling-sphere literature). Other immersion depths are future work.
2. "The Brinkman model and the stress jump are uncertain near a particle of pore-scale size." State the
   scale-separation assumption (sqrt(K) much less than a), and report the sensitivity to beta_s across the range
   reported by Ochoa-Tapia & Whitaker, including beta_s = 0 (continuity).
3. "Collocation accuracy at the interface–sphere corner." Show convergence tables in the number of terms and
   collocation points, check by an independent least-squares variant, verify the exact limits to 4–6 digits, and
   check the symmetry and positive definiteness of the resistance matrix.
4. "Incremental over Faltas et al. (2021)." The present problem is a genuinely coupled two-domain problem that the
   separable method cannot solve. The new physics is the permeable crossing and the interfacial stress jump, which
   change the coupling coefficient and the mobilities qualitatively.
5. "Effective viscosity choice." mu_e/mu is kept as a free parameter, with its physical range set from Breugem
   (2007) and Ochoa-Tapia & Whitaker.
