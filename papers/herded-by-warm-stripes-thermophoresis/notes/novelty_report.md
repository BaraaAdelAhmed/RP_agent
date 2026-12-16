# Novelty report

Input: the author's research guide (`inputs/research_guide.md`), revised in Stage 1 with the author's decisions of 2026-12-16: thermal creep along the wall is included, micro-heater arrays are the application, thermal stress slip on the particle is included, and no journal is fixed (written to the standard of a top fluid-mechanics journal).

## 1. The idea in one sentence
A rigid aerosol sphere in the slip-flow regime above a micro-heater array, modelled as a wall at temperature T0 + A sin(kx), is driven by two creep flows of comparable strength: the thermal creep on its own surface (thermophoresis, with temperature jump, frictional slip and thermal stress slip) and the thermal creep along the wall, which sets up a steady Stokes cell in the gas. The paper computes its translation and rotation exactly for any size ka and height h/a, using multipole expansions with exact wall images, and from them the trajectories, trapping and deposition of particles over the array.

## 2. Search log
Databases searched with `rp.py search` (OpenAlex, arXiv, Semantic Scholar); raw results in `notes/search_raw/`.

| # | Date | Query | Source | Relevant hits |
|---|---|---|---|---|
| 1 | 2026-12-16 | thermophoresis sphere near plane wall periodically heated | databases | none |
| 2 | 2026-12-16 | thermophoretic deposition particles sinusoidal wall temperature | databases | nanofluid boundary-layer papers only; Strebel 2010 (wavy channels, CFD) |
| 3 | 2026-12-16 | aerosol particle motion over heater array patterned heating | databases | none |
| 4 | 2026-12-16 | thermophoresis nonuniform temperature gradient finite size particle | databases | Keh & Ou 2004 (spheroids, uniform gradient) |
| 5 | 2026-12-16 | thermophoresis aerosol sphere parallel to plane wall slip flow | databases | Keh & Chen 2003; Keh & Chang 2006; Li & Keh 2017 |
| 6 | 2026-12-16 | particle deposition wafer protection thermophoresis heated surface | databases | Stratmann et al. 1988 |
| 7 | 2026-12-16 | spatially periodic wall temperature Stokes flow particle migration | databases | none |
| 8 | 2026-12-16 | thermophoretic trapping sorting particles temperature pattern microchannel | databases | optical and plasmonic traps only (liquids) |
| 9 | 2026-12-16 | thermal creep flow rarefied gas wall periodic temperature distribution | databases | kinetic studies of the gas alone |
| 10 | 2026-12-16 | active particle guided chemically patterned surface wall | databases | Uspal et al. 2016, 2018, 2019 |
| 11 | 2026-12-16 | Faxen law thermophoresis particle nonuniform temperature field | databases | none |
| 12 | 2026-12-16 | thermophoresis aerosol particle near wall (from 2024) | databases | none at particle scale |
| 13 | 2026-12-16 | thermophoretic force particle near heated plate temperature gradient parallel to wall | databases | Stratmann 1988; Sasse et al. 1994 |
| 14 | 2026-12-16 | phoretic particle near wall with nonuniform surface activity or temperature stripes | databases | none |
| 15 | 2026-12-16 | diffusiophoresis particle near wall patterned concentration solute periodic (from 2023) | databases | Raynal et al. 2025 |
| 16 | 2026-12-16 | EUV lithography mask particle protection thermophoresis | databases | Klebanoff et al. 2015; Yook et al. 2007 |
| 17 | 2026-12-16 | thermophoretic precipitator nanoparticle sampling patterned deposition microheater | databases | Poenar 2019 (MEMS particle devices review) |
| 18 | 2026-12-16 | micro heater array aerosol nanoparticle patterned deposition thermophoresis | databases | none |
| 19 | 2026-12-16 | thermal stress slip gas flow near nonisothermal wall thermophoresis | databases | none specific |
| 20 | 2026-12-16 | thermal transpiration creep flow wall temperature gradient particle motion near wall | databases | Tsuji et al. 2025 (thermo-osmosis slip theory) |
| 21 | 2026-12-16 | thermophoresis sphere near wall method of reflections nonuniform temperature gradient (from 2022) | databases | none |
| 22 | 2026-12-16 | Brock thermophoretic velocity aerosol sphere slip flow conductivity ratio | databases | Chen 1999; Chen & Keh 2026 |
| 23 | 2026-12-16 | sphere near plane wall Stokes flow Faxen nonuniform background flow translation rotation | databases | none relevant |
| 24 | 2026-12-16 | particle trapping retention zones cellular flow settling Stommel | databases | Angilella 2007 |
| 25 | 2026-12-16 | diffusiophoresis cellular flow particle accumulation | databases | Ault & Shin 2024 review |
| 26 | 2026-12-16 | thermophoretic levitation trapping particles above heated surface | databases | Roy et al. 2022; Tsuji et al. 2023 |
| 27 | 2026-12-16 | finite size particle cellular flow wall Faxen correction trapping closed orbits | databases | none |
| W1 | 2026-12-16 | particle deposition periodically heated wall sinusoidal temperature thermophoresis Stokes sphere | WebSearch | CFD deposition studies only |
| W2 | 2026-12-16 | Sone thermal creep flow induced by periodic wall temperature rarefied gas half space | WebSearch | Taguchi & Tsuji 2020; Tsuji, Kattō & Kawano 2014 (DSMC: gas over a periodically heated wall flows from cold to hot) |
| W3 | 2026-12-16 | thermophoresis sphere plane wall thermal creep wall temperature gradient Keh Chen parallel | WebSearch | Keh group papers only |
| W4 | 2026-12-16 | arXiv 2025 2026 thermophoretic migration particle above wall with spatially varying temperature | WebSearch | Poddar et al. 2021; Helden et al. 2015 |
| W5 | 2026-12-16 | sphere slip flow plane wall wall thermal creep boundary condition Keh | WebSearch | none beyond the above |
| W6 | 2026-12-16 | EUV reticle carrier atmospheric pressure heated mask particle protection thermophoresis | WebSearch | Fissan et al. 2009 (SPIE); EUV LLC patents |
| (2 queries refused by the search tool and rephrased as W5 and W6) | | | | |

Abstracts were read for every hit marked relevant; the closest ones were read in full where available (OpenAlex abstracts).

## 3. Closest prior work

| Work | What it does | Difference from this idea |
|---|---|---|
| Keh & Chen 2003 (`keh2003thermophoresis`) | Sphere moving parallel to one or two walls in a uniform gradient; collocation and reflections | Uniform gradient (our ka -> 0 limit); no-slip walls with no wall creep |
| Keh & Chang 2006 (`keh2006thermophoresis`); Chen 1999 (`chen1999thermophoretic`) | Sphere moving normal to walls in a uniform gradient | Same: uniform gradient, normal motion only |
| Li & Keh 2017 (`li2017thermophoresis`) | Sphere at the centre of a spherical cavity, with thermal creep along the cavity wall and thermal stress slip | The closest physics: wall creep plus particle creep, superposed. But it is concentric (one dimension, no trajectories), with a uniform far gradient. No cellular flow, trapping or deposition |
| Faltas et al. 2026 (`faltas2026coupled`) | Sphere near a fluid interface; Marangoni flow along the interface competes with thermophoresis | Interface-driven flow versus thermophoresis, the same idea of competition, but a uniform gradient normal to the interface, a deformable fluid boundary and no lateral structure |
| Uspal et al. 2016 (`uspal2016guiding`) | Chemically patterned wall steers active Janus particles through chemi-osmotic wall slip | The same principle (a patterned wall drives a slip flow that guides particles), but in liquids, for self-propelled particles, with point-particle theory and a numerical check |
| Volk et al. 2022 (`volk2022phoresis`); Raynal et al. 2025 (`raynal2025experimental`) | Diffusiophoretic colloids in an imposed cellular flow: enhanced dispersion or blockage | Point particles, liquid, and a cell flow imposed independently of the phoretic field. Here the cell and the phoresis come from one temperature field, and the particle size and the wall are central |
| Maxey & Corrsin 1986 (`maxey1986gravitational`) | Settling aerosol particles in cellular flows; trapping and retention zones | Settling instead of phoresis; no wall |
| Stratmann et al. 1988 (`stratmann1988suppression`); Klebanoff et al. 2015 (`klebanoff2015protection`); Yook et al. 2007 (`yook2007experimental`) | Thermophoretic protection of wafers and EUV masks by uniform heating | Uniform heating; continuum or point-particle models. A patterned heater has not been analysed |
| Poddar et al. 2021 (`poddar2021steering`) | Self-thermophoretic micromotor near an isothermal wall, reciprocal theorem | Liquid, self-heated particle, uniform wall |
| Taguchi & Tsuji 2020 (`taguchi2020motion`) | Slip-flow theory for gas over a wall with nonuniform temperature | The gas alone, without particles; used here to justify the wall creep condition |

All of these are in `references.bib` (via `addref`), with the classical hydrodynamic and thermophoretic references: Brock 1962, Brenner 1961, Goldman, Cox & Brenner 1967, Gallis et al. 2002, Helden et al. 2015, Roy et al. 2022, Tsuji et al. 2023 and Poenar 2019.

## 4. Verdict
**Novel** (confidence: high for aerosol thermophoresis; medium-high for phoresis in general).

No study treats a finite particle near a wall whose temperature varies periodically, with or without wall creep. The two ingredients exist separately. Wall-creep-plus-particle-creep superposition was done for a concentric cavity (Li & Keh 2017). Trapping of phoretic or settling point particles in cellular flows was done in liquids and the atmosphere (Volk et al. 2022; Maxey & Corrsin 1986). Their combination, in which the wall pattern itself makes both the cell and the phoretic drift, has not been found. Neither has the finite-size wall theory that decides what happens to trapped particles. The overlap with Li & Keh (2017) and Faltas et al. (2026) is in the boundary conditions only, and the paper must cite both.

What lowers the confidence: work in Japanese-language proceedings on rarefied gas over patterned walls (the Sone and Aoki school), which our databases index poorly, and heater-array patents. The point-particle trap derived below is simple enough that someone may have noticed it in passing.

## 5. The strong point
**A micro-heater array levitates aerosol particles.** Thermal creep along the patterned wall makes a gas cell that pushes particles toward the hot stripes near the wall. Thermophoresis pushes them back toward the cold side, and the competition traps them in closed orbits at a height set by the particle's Brock factor F. The exact finite-size theory decides whether these orbits collapse onto a levitated point or spiral out to deposition.

The trap follows from a short calculation that the paper will present first. At the point-particle level the drift is

    V = U_ref exp(-kz) [ cos(kx) (beta (1 - kz) - F),  sin(kx) (beta kz + F) - G exp(kz) ],

with beta = C_s,w/C_s and G the settling ratio. Both the creep cell and the thermophoretic drift (the gradient of a harmonic field) are divergence-free, so V has the stream function U_ref exp(-kz) cos(kx) (beta z + F/k) + U_ref G x. For F < beta, which holds for every real particle (Table 1 in `notes/realistic_range_tables.md`), V has a centre at kx = 0, kz = 1 - F/beta. It is surrounded by closed orbits that never reach the wall, and the trapped region survives up to G_c = e^{F-1}, which is about 0.4 to 0.5. This was checked by trajectory integration.

At the point-particle level the dynamics conserves area, so the orbits are neutral. The particle's finite size breaks this. The divergence of the true velocity field comes only from the particle-wall interactions (thermal reflections and hydrodynamic hindrance), because the Faxén correction of an isolated sphere in a Stokes flow is itself divergence-free. In the trap, H = h/a is between 2 and 25 and ka between 0.03 and 0.6 for heater periods of 50 to 200 um, so the wall interactions are of order one exactly there. The exact theory therefore decides the fate of the trapped particles. That is the paper's central result, and it makes the finite-size machinery essential rather than a correction.

Contribution bullets for the end of the Introduction:
- The first analysis of a particle above a wall with periodic temperature in the slip-flow regime that includes the thermal creep of the gas along the wall. Neglecting that creep, as in earlier wall studies, would misplace the particle's lateral motion near the wall, because the creep exceeds the thermophoretic velocity by a factor 1/F of 3 to 18 for real particles.
- An exact solution for any ka and h/a. The temperature uses multipoles with exact image re-expansion, mode by mode in m. The flow uses Lamb's solution with exact wall reflections, with temperature jump, frictional slip, thermal creep and thermal stress slip on the particle. The mobility functions f_x, f_z and f_Omega of (H, ka, kappa, Kn) recover the uniform-gradient wall results of Keh & Chen (2003) and Chen (1999) as ka -> 0.
- The discovery of thermal-creep traps: closed orbits that levitate particles at kz = 1 - F/beta. Closed forms give the trap height, the orbit period, and the largest settling ratio G_c = e^{F-1} that still traps. From these follows a design rule for the smallest heater amplitude that holds a particle of given size and material (0.01 to 2 K for 0.5 to 2.5 um particles over 50 to 200 um periods).
- The finite-size fate of trapped particles, through the divergence of the exact velocity field: accumulation at a levitated point or slow escape. Also deposition maps of the cold halves and sorting by size and conductivity through F(kappa, Kn) and G(a), for wafer and EUV-reticle protection, patterned deposition and MEMS particle sorters.

## 6. Reviewer risks and answers
1. **"Is the wall creep condition valid at the wall?"** The wall Knudsen number kl is 0.002 to 0.009 for periods of 50 to 200 um, well within slip-flow theory (Taguchi & Tsuji 2020). Thermal stress slip at the wall scales as kl times the creep and is neglected, with this stated. The ratio beta = C_s,w/C_s is kept as a parameter for different accommodation of the wall and particle surfaces.
2. **"Buoyancy-driven convection."** The Rayleigh number on the scale 1/k is below 3e-5 at A = 10 K for periods of 200 um or less. The buoyancy-driven velocity is about 0.1% of the creep or less (Table 2).
3. **"Brownian motion will empty the trap."** The Péclet number U_ref/(kD) is 2000 to 25000 for a = 0.5 to 5 um. Diffusion across the orbits is slow compared with the orbit period (13 to 250 ms). The paper estimates the leakage time from the finite-size spiral rate and from diffusion, and gives the smallest particle for which the trap holds.
4. **"Linearised temperature, Pe and Re."** A/T0 is below 0.03 for A up to 10 K. The thermal Péclet number U_ref/(k alpha) is 0.003 to 0.03 and Re_p is below 3e-3. These are stated with numbers in the formulation.
5. **"The point-particle trap is trivial."** The trap is the motivation, not the result. The paper's weight is on the exact finite-size dynamics that decide its stability. Every exact curve is compared with the point-particle and first-reflection approximations, to show where they fail.
6. **"Validation."** Tests cover the isolated sphere (Brock 1962, with thermal stress slip as in Li & Keh 2017), ka -> 0 (Keh & Chen 2003; Chen 1999), the pure hydrodynamic limits (Brenner 1961; Goldman, Cox & Brenner 1967), C_s = 0 with C_s,w nonzero (a sphere advected by the creep cell), and convergence in the truncation order N down to gaps of 0.1a.
7. **"Three-dimensional effects and finite arrays."** The analysis is two-dimensional, with x-periodic stripes of infinite length. The paper names finite-length stripes and two-dimensional heater lattices as extensions.

## Addendum (2026-12-16, Stage 3): refinement of the strong point
While planning the analysis, an exact result was found that sharpens Section 5. The exact velocities have the form U_x = U_ref f_x(H) cos(phi) and U_z = U_ref [f_z(H) sin(phi) - G m(H)]. This follows from linearity and the mirror symmetry of the heater about its hot and cold lines. Without gravity the trajectory equations are reversible under x -> -x, t -> -t and have the first integral cos(kx) exp(∫ k f_x/f_z dh). So the trapped orbits stay closed for any size and height: finite size moves and reshapes the trap but cannot empty it. With gravity the centre becomes a focus with trace G d/dh ln(f_z/m) at the centre. Particles accumulate at a levitated point when f_z/m decreases with height and escape when it increases. The fate of trapped particles is therefore decided by gravity acting together with the finite-size wall interactions, through a closed-form criterion. Both statements were checked by integrating trajectories with model mobility functions (`/tmp` scratch check; it is repeated with the exact mobilities in Stage 4).
