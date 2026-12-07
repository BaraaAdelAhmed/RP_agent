# Novelty report — Drift and dither (2026-12-07)

## 1. The idea in one sentence
An exact, mode-by-mode linear theory of a rigid Janus sphere whose cap is heated by a modulated flux
q̄(1 + cos ωt) in an unsteady Brinkman medium, which splits the motion into a steady drift (the only net speed, set by
Brinkman screening λ and conductivity ratio κ) and a zero-mean dither (amplitude, phase lag, oscillating stresslet),
and shows that modulation confines the heat without adding propulsion.

## 2. Search log (2026-12-07)
Database: `rp.py search` (OpenAlex + arXiv; Semantic Scholar rate-limited). Raw output in `notes/search/q*.txt`.

| # | Query | Notes |
|---|---|---|
| 0 | squirmer Brinkman medium swimming | Nganguia & Pak 2018 and follow-ups |
| 1 | self-thermophoresis Janus particle Brinkman porous medium | nothing direct |
| 2 | unsteady squirmer oscillating swimming speed | Magar & Pedley 2005 |
| 3 | laser modulated Janus particle self-thermophoresis | Truong et al. 2026 (experiment, steady) |
| 4 | time-periodic self-diffusiophoresis Janus particle unsteady | nothing direct |
| 5 | self-propelled phoretic particle porous medium Brinkman | Brinkman swimmer collectives |
| 6 | unsteady Brinkman equation oscillating sphere force | El-Sapa group (passive spheres) |
| 7 | thermophoresis sphere Brinkman medium | Faltas et al. 2023; Ayman et al. 2024 (external gradient) |
| 8 | pulsed laser heating Janus micromotor propulsion | Khoshzaban et al. 2025 (ns-pulse experiments) |
| 9 | hot Brownian swimmer modulated heating | nothing direct |
| 10 | unsteady self-phoretic swimmer inertia | Maity & Burada 2022 |
| 11 | squirmer unsteady Brinkman medium (≥2023) | nothing unsteady + Brinkman |
| 12 | self-thermophoresis Janus sphere oscillating heating (≥2023) | reviews only |
| 13 | Janus particle porous medium self-propulsion (≥2023) | nothing analytical |
| 14 | squirmer swimming speed permeability enhanced propulsion heterogeneous | Leshansky 2009; Guzmán-Lastra & Lushi 2025 |
| 15–18 | title look-ups (Wang & Ardekani; Leshansky; Faltas 2023; stick–slip Janus history force) | Redaelli et al. 2022/2023 |

WebSearch (extended/standard): Janus self-thermophoresis in Brinkman/porous media; time-periodic laser heating with
unsteady Stokes; El-Sapa–Faltas–Ragab 2026; unsteady squirmer in Brinkman; self-diffusiophoretic Janus in Brinkman
(found Zhang et al. 2025, Phys. Fluids 37, 122009); history force for phoretic swimmers; Janus self-thermophoresis in
hydrogels. Abstract pages fetched for Zhang et al. 2025, Redaelli et al. 2023, Wang & Ardekani 2012.

## 3. Closest prior work

| Work | What it does | Difference from this idea |
|---|---|---|
| Zhang et al. 2025, Phys. Fluids 37, 122009 `zhang2025numerical` | Numerical, steady self-diffusiophoresis of a Janus sphere in a Brinkman medium; speed, dissipation, efficiency vs coverage and resistance | Steady, solute-driven, numerical. We: thermal driving, time-periodic, closed form, unsteady Brinkman inertia, phase lag, heat confinement |
| Leshansky 2009 `leshansky2009enhanced`; Nganguia & Pak 2018 `nganguia2018squirming` | Steady squirmer in a Brinkman medium; speed rises with resistance | Prescribed, steady squirming modes. We: modes set by a coupled thermal-wave problem, time-periodic, with particle inertia |
| Wang & Ardekani 2012 `wang2012unsteady`; Redaelli et al. 2023 `redaelli2023hydrodynamic`; Maity & Burada 2022 `maity2022unsteady`; Magar & Pedley 2005 `magar2005average` | Unsteady squirmers in a Newtonian fluid: history and added-mass forces | No porous medium, no phoretic coupling. These are our λ → 0 limit |
| Jiang et al. 2010 `jiang2010active`; Bickel et al. 2013 `bickel2013flow`; Avital & Miloh 2021 `avital2021self` | Steady self-thermophoresis of a laser-heated Janus sphere in a free fluid | Steady, Stokes flow. Our ω → 0, λ → 0 limit |
| Faltas et al. 2023 `faltas2023thermophoresis`; Ayman et al. 2024 `ayman2024influence` | Thermophoresis of a sphere in a Brinkman medium under an imposed gradient | Passive particle in an external gradient, steady. We: self-heated, time-periodic |
| El Sayed et al. 2026 `elsayed2026oscillatory` | Oscillatory thermocapillary migration of a porous particle (author's group) | Different driving (thermocapillary) and particle; shares the oscillatory-thermal-wave method |
| Truong et al. 2026 `truong2026light`; Khoshzaban et al. 2025 `khoshzaban2025dynamics` | Experiments: light-driven self-thermophoretic Janus nanoparticles; ns-pulsed lasers on Au-Janus particles | Experimental motivation for modulated/pulsed heating; no theory of the frequency response |
| Guzmán-Lastra & Lushi 2025 `guzmanlastra2025microswimmer`; Fouxon et al. 2022 `fouxon2022lamb` | Swimmers in Brinkman flows; general unsteady Stokes solution around a sphere | Methods / context |

## 4. Verdict
**Novel (as a combination), moderate-to-high confidence (~75%).** No paper found treats self-thermophoresis under
time-periodic heating, in either a viscous fluid or a Brinkman medium, nor any self-phoretic particle in an unsteady
Brinkman medium. The ingredients are all known separately, so the novelty lies in their coupling and in the
frequency-response results.

What overlaps:
- The steady drift in a Brinkman medium is close to Zhang et al. 2025 (diffusiophoretic, numerical) and to the
  Leshansky / Nganguia–Pak squirmer results once the slip modes are known. On its own it would be incremental; here
  it is the ω → 0 limit and a validation, given in closed form.
- The unsteady Brinkman drag on an oscillating sphere is classical (El-Sapa group and others); we reuse it.

Risk on confidence: a thesis or a regional journal on "oscillatory thermophoresis in porous media" may exist that the
databases do not index well. The author's own group (Faltas, El-Sapa, Saad) is the most likely source of overlap;
please confirm nothing in the group's pipeline does this.

## 5. The strong point
Modulated laser heating of a Janus particle in a gel-like (Brinkman) medium shakes the particle without speeding it
up: the net speed is fixed by the mean power, while the modulation frequency controls a phase-lagged dither and
confines the heated region to a thermal penetration depth — a closed-form result that tells experimentalists what a
pulsed laser can and cannot buy.

Contribution bullets:
1. An exact linear solution (Legendre modes; spherical Bessel–Hankel thermal waves; K_{n+1/2} unsteady-Brinkman flow
   modes) for a modulated-heating Janus sphere with particle inertia, with the hydrodynamic force derived from the
   traction.
2. A closed-form drift speed U_s(λ, κ) showing how Brinkman screening changes self-thermophoretic propulsion,
   recovering Bickel et al. (2013) and Leshansky (2009) in limits.
3. The frequency response of the dither: amplitude |U_ω|, phase lag φ and oscillating stresslet S(ω), controlled by
   the thermal Womersley number Ω_T, λ and κ.
4. A quantitative heat-confinement result (peak temperature rise at distance d vs ω) and a visibility criterion
   comparing |U_ω|/ω with the drift per cycle 2πU_s/ω, for a ≈ 0.5–2 μm gold-capped silica particles.

## 6. Reviewer risks and answers
| Objection | Answer in the paper |
|---|---|
| "Linear theory, so zero net dither is obvious" | Say so upfront; the contribution is the amplitude, phase lag, stresslet and heat confinement, and the negative result that modulation adds no propulsion |
| "The steady part is Zhang 2025 / Leshansky with a different driver" | Present it as the ω → 0 limit, in closed form, with the κ dependence that a thermal problem adds |
| "Unsteady terms are negligible for micron particles" | Give the window: Ω_T = O(1) at ω ≈ 10⁵–10⁶ rad/s for a ≈ 1 μm; M² = Pr Ω_T² so viscous unsteadiness is not negligible there |
| "Orientation and beam geometry" | State the fixed-orientation assumption with rotational-diffusion time vs laser period, and the collimated-beam caveat |
| "Brinkman applies to the solvent only, thermal properties of the matrix?" | Use effective medium conductivity/diffusivity, local thermal equilibrium; discuss in limitations |
| "Slip coefficient μ_T and its sign" | Take a liquid-phase model (Würger 2010); present results scaled by U_ref so the sign enters only as a direction |
| "Is the force correct with slip in Brinkman?" | Derive from the traction; check against classical oscillating-sphere drag and Leshansky steady speed |
