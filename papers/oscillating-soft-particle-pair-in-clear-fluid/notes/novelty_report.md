# Novelty report — oscillating soft-particle pair in a clear fluid

Date of searches: 2026-12-01.

## 1. The idea in one sentence
An exact semi-analytical (two-frame boundary-collocation) solution for the small-amplitude rectilinear oscillations,
with arbitrary amplitude ratio and phase lag, of two coaxial soft particles — slip cores coated with unsteady-Brinkman
porous shells whose matrices oscillate with the cores — in an unbounded clear viscous fluid governed by the unsteady
Stokes equations, with the Ochoa-Tapia–Whitaker stress jump at each shell surface, giving the complex 2x2 hydrodynamic
impedance matrix of the pair, its split into interaction damping and interaction added mass, and the flow structure.

## 2. Search log
Tool: `scripts/rp.py search` (OpenAlex, arXiv, Semantic Scholar), outputs in `notes/search/q*.txt`; plus WebSearch.

| # | Query | Notes |
|---|---|---|
| q1 | two oscillating spheres unsteady Stokes flow hydrodynamic interaction | Albalawi 2023, Algatheem 2025 (Brinkman, rigid), Zhang 2023 (wall) |
| q2 | oscillating composite soft particles viscous fluid hydrodynamic interaction | nothing relevant |
| q3 | rectilinear oscillations of two porous spheres | Faltas et al. 2026 (single porous sphere near Brinkman half-space), El-Sapa & Algatheem 2025 |
| q4 | oscillatory flow two spherical particles along line of centers added mass Basset | van Overveld 2022 (numerical, finite Re) |
| q5 | oscillating porous sphere Brinkman stress jump unsteady Stokes | Sherwood 2020 (wall), Prakash 2021 |
| q6 | soft particle core shell oscillation viscous fluid drag | nothing relevant |
| q7 | two spheres oscillating Brinkman medium collocation | the El-Sapa/Faltas family of rigid / slip / micropolar / couple-stress pairs |
| q8 | time-periodic motion of two slip spheres viscous fluid | van Overveld 2022 |
| q9 | unsteady interaction of two permeable particles oscillatory Stokes | none on permeable pairs |
| q10 | hydrodynamic interaction of two spheres in oscillatory flow Womersley | finite-Re pairs (Kleischmann 2024) |
| q11 | oscillating spheres porous shell interaction (year >= 2023) | nothing relevant |
| q12 | oscillatory motion two composite spheres (year >= 2023) | nothing relevant |
| q13 | unsteady motion of two solid spheres in Stokes flow | Ardekani & Rangel 2006 |
| q14 | oscillating porous sphere viscous fluid unsteady Brinkman | Ollila et al. 2012 (single DBB sphere) |
| q15 | composite sphere porous layer oscillating unsteady Stokes flow | nothing on translation of a pair |
| q16 | oscillatory flow past a porous spherical shell | Prakash et al. (single) |
| q17 | two porous spheres unsteady Stokes interaction | none |
| q18 | soft particle oscillatory electrophoresis dynamic mobility hydrodynamic | electrokinetics only |
| q19 | oscillating sphere stress jump porous clear fluid interface | none on pairs |
| q20 | two spherical particles oscillating slip viscous fluid interaction | Faltas & El-Sapa 2019, El-Sapa & Alhejaili 2022, Faltas et al. 2024, Aamer et al. 2025 |
| q21–q28 | title look-ups (Prakash & Raja Sekhar; Miari & Ashmawy; El-Sapa & Alhejaili; Aamer et al.; OTW; Stimson–Jeffery; Gluckman) | DOIs for the .bib |
| Web 1 | oscillating two soft spherical particles porous layer viscous fluid interaction | no match; closest single-particle and rigid-pair works |
| Web 2 | rectilinear oscillations composite sphere porous shell unsteady Stokes Brinkman stress jump | rotary oscillation of composite spheres (Miari & Ashmawy 2018); single porous spheres |

## 3. Closest prior work

| Work | What it does | Difference from this idea |
|---|---|---|
| Faltas & El-Sapa 2019 `\cite{faltas2018rectilinear}` | Rectilinear oscillations of two rigid spheres in an unbounded viscous fluid, collocation, in-phase / out-of-phase forces | Solid spheres only; no shells, no stress jump; real velocity ratio only |
| El-Sapa & Alhejaili 2022 `\cite{elsapa2022hydrodynamic}` | Two coaxial slip spheres oscillating in a viscous fluid | Slip solid spheres; no porous shell, no internal flow, no matrix inertia |
| Faltas et al. 2024 `\cite{faltas2024oscillations}` | Chain of hydrophobic spheres oscillating in a micropolar fluid | Solid particles, micropolar fluid |
| Albalawi et al. 2023; Algatheem et al. 2025 `\cite{albalawi2023effect,algatheem2025interaction}` | Two rigid (slip) spheres oscillating in a Brinkman medium | Exterior porous, particles solid — the converse configuration |
| El-Sapa & Algatheem 2025 `\cite{elsapa2025oscillatory}` | Two spheres oscillating in a couple-stress fluid | Solid spheres, non-Newtonian fluid |
| Aamer et al. 2025 `\cite{aamer2025hydrophobic}` | Two soft particles (slip core + Brinkman shell, OTW jump) in steady creeping flow | Steady only: the Wo -> 0 limit of this work |
| Prakash & Raja Sekhar 2011 `\cite{prakash2011arbitrary}` | Arbitrary oscillatory Stokes flow past a single porous sphere (Brinkman inside) | Single particle, no core, no pair |
| Ollila et al. 2012 `\cite{ollila2012hydrodynamic}` | Force on a single oscillating porous shell / sphere (DBB model) vs lattice Boltzmann | Single particle, no interaction |
| El Sayed et al. 2026 `\cite{elsayed2026oscillatory}` | Oscillatory thermocapillary migration of a porous particle (unsteady Brinkman + unsteady Stokes, OTW jump) | Single particle, Marangoni forcing |
| Faltas et al. 2026 `\cite{faltas2026rectilinear}` | Porous sphere oscillating near a Brinkman half-space with stress jumps | Single particle near a plane interface |
| Miari & Ashmawy 2018 `\cite{miari2018unsteady}` | Unsteady rotation of a composite sphere with stress jump | Single particle, rotation |
| Ardekani & Rangel 2006 `\cite{ardekani2006unsteady}` | Unsteady motion of two solid spheres (approximate reflections) | Solid, approximate |

Also in the .bib: Stimson & Jeffery 1926, Gluckman et al. 1971, Ochoa-Tapia & Whitaker 1995, Zhang et al. 2023
(oscillating sphere near a wall, added-mass sign change), Procopio et al. 2024 (high-frequency potential limit).

## 4. Verdict
**Novel**, moderate-to-high confidence. No work was found on the oscillation of two soft (core–shell) particles in a
clear fluid, with or without slip and stress jump, nor on an oscillating pair of any permeable particles. The
ingredients exist separately: oscillating rigid/slip pairs (El-Sapa, Faltas and co-workers), the steady soft pair
(Aamer et al. 2025), and single oscillating porous particles (Prakash, Ollila, El Sayed, Faltas 2026). The method is the
established one; the novelty lies in the configuration, the exact force theorem for the oscillating permeable pair,
the arbitrary phase lag through an impedance matrix, and the physics this exposes. Not excluded: conference papers or
theses in Arabic or Chinese not indexed by OpenAlex; a paper by the same research family in press.

## 5. Strong point
**Core contribution:** the first exact solution for two oscillating soft particles in a viscous fluid, cast as a
complex 2x2 hydrodynamic impedance matrix, so that every amplitude ratio and phase lag follows from four computed
coefficients, and showing how the three lengths of the problem — the viscous penetration depth sqrt(2 nu/omega), the
shell screening length 1/alpha_k and the gap — decide whether the pair interacts through viscous drag or through
added mass.

Contribution bullets (for the end of the Introduction):
- An exact force theorem for each particle of an oscillating permeable pair: the force equals the unsteady-Stokeslet
  strength plus -i omega rho times the volume flux carried through the particle's outer sphere — the oscillatory
  counterpart of the Brinkman drag theorem of the porous-medium paper — with an independent closed form from the
  shell coefficients, so the two evaluations check each other.
- The interaction impedance (self and mutual) split into interaction damping and interaction added mass, with the
  arbitrary phase lag handled exactly; the phase lag that minimises (or maximises) the time-averaged power dissipated
  by the pair, as a function of Wo and separation.
- Frequency maps of where the shell permeability, core slip and stress jump matter: hypotheses to verify — their
  effect is largest when the viscous penetration depth is comparable with the shell screening length, and the
  interaction added mass changes sign at a crossover Womersley number that depends on the gap and the shell.
- Validation against the steady soft pair (Wo -> 0, Aamer et al.), the oscillating rigid and slip pairs
  (Faltas & El-Sapa; El-Sapa & Alhejaili), the single oscillating porous sphere (Prakash & Raja Sekhar), and the
  potential-flow added mass of two spheres at large Wo.

## 6. Reviewer risks and answers
1. "Incremental: the same collocation code with alpha_3 made complex." — Answer: the physics is new (added mass and
   phase in a soft pair), the impedance-matrix formulation and phase-lag optimum are new, and the force theorem is
   proved for the oscillatory problem; validation in four limits.
2. "The Brinkman description of the shell fails at high frequency." — State and enforce Gamma = omega K/nu << 1 in
   the parameter ranges; mark the invalid region on every frequency figure; show that within it the shell inertia is
   a small correction and say so.
3. "Quasi-static geometry." — Small amplitude |U|/omega << gap; state it and the realistic ranges.
4. "Uniqueness with a stress jump of arbitrary sign." — Keep xi in the dissipative range; report residuals.
5. "Collocation accuracy near contact at high Wo (thin Stokes layers)." — Convergence tables at high Wo and small gap,
   residuals between collocation points, two-force agreement.
6. "Is the stress jump coefficient known?" — Treat xi as a parameter around zero, as Ochoa-Tapia & Whitaker and
   Ahmadi et al.
