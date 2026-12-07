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
| 3 | laser modulated Janus particle self-thermophoresis | **El Sayed, Aamer, Ahmed & Mahrous 2026, IJHFF 122, 110806** `elsayed2026oscillatory` (author's own paper; full text read 2026-12-07) | Oscillatory thermocapillary migration of a rigid porous sphere in a clear viscous fluid under an imposed oscillating gradient. Same method: thermal Womersley numbers, Bessel thermal waves, unsteady Stokes outside, unsteady Brinkman inside, force balance with particle inertia (ρ_pf U = 3A + U), phase lag, pulsed-NIR motivation, MHz window. States explicitly that a modulated source splits into a mean drift plus zero-mean harmonics and that δ_t confines the heating | Forcing is an EXTERNAL uniform gradient (mode n = 1 only); medium outside is a CLEAR fluid; Marangoni (interfacial tension) mechanism, porous particle. We: SELF-generated cap flux (all Legendre modes → oscillating stresslet and higher modes), thermophoretic slip on a rigid surface, Brinkman medium OUTSIDE |
| **El-Sapa, Faltas & Ragab 2026, Phys. Fluids 38, 093608** `elsapa2026time` (full text read 2026-12-07) | Start-up (Laplace + Stehfest) of a porous sphere in an unbounded Brinkman medium under a suddenly applied external force, with particle inertia; recovers Feng et al. (1998) rigid-sphere Brinkman drag. Future work names "thermal effects ... slip conditions" | Passive, externally forced, no thermal field, no slip. Its rigid limit (λ₁ → ∞) gives our unsteady Brinkman drag with inertia, i.e. our 'no slip, imposed motion' validation (Laplace σ ↔ −iω). Signals that this group may move to thermally driven problems next |
| Truong et al. 2026 (experiment, steady) |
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

Update 2026-12-07 (after the author supplied two papers): both read in full; see the two bold rows in section 3.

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

## 4. Verdict (revised 2026-12-07 after reading the two supplied papers)
**Partially novel, moderate confidence (~60%).** The configuration itself is still unpublished as far as the search
shows: no paper treats a self-heated (cap-flux) Janus particle under modulated heating, and no paper treats any
self-phoretic particle in an unsteady Brinkman medium. But two of the three original "main messages" are no longer new:

| Original message | Status after the two papers |
|---|---|
| 1. Modulation adds no net propulsion; the mean gives drift, the harmonics a zero-mean oscillation; frequency confines heat via δ_T | **Already stated** in El Sayed et al. 2026 (Introduction and Sec. 2.2, thermal skin effect in Sec. 6). Cannot be the headline; cite it and use it as the starting point |
| 2. In Brinkman, the speed depends on permeability (Leshansky-type) | Known for squirmers (Leshansky 2009; Nganguia & Pak 2018) and numerically for self-diffusiophoresis (Zhang et al. 2025). New only as a closed form for a thermally set slip with the κ dependence; incremental |
| 3. Phase lag and stresslet vs frequency, set by δ_T, viscous depth and Brinkman screening | Phase lag and an "ℓ_B ~ δ_t" resonance for the FORCE/VELOCITY are in El Sayed et al. 2026 (for a porous particle, clear fluid). The STRESSLET (mode 2), the higher modes and the screened far field are new, because they need a self-generated, multi-mode forcing |

Methodological overlap is high: thermal Womersley/Bessel waves and the inertial force balance (El Sayed et al.
2026), the unsteady Brinkman drag with particle inertia (El-Sapa et al. 2026). A referee who knows both will ask what
is new beyond "combine the two". The paper must answer that with physics the two do not have.

Scoop risk: El-Sapa et al. 2026 lists thermal effects and slip as their next step. A thermophoretic (externally
heated, passive) sphere in an unsteady Brinkman medium from that group is plausible within months; it would not be a
self-propelled Janus particle, but it would take the "unsteady Brinkman + thermal" novelty.

Self-overlap risk: same author team as El Sayed et al. 2026. The formulation text (Womersley numbers, Bessel
solutions, force balance) must be rewritten, not reused (check with the 2nd-draft self-overlap pass).

## 5. The strong point (revised)
A self-heated Janus particle is not a particle in an imposed gradient: its cap heating excites every Legendre mode at
once, so in an unsteady Brinkman medium the modulation drives not only a phase-lagged oscillation of the particle but
an oscillating force dipole (stresslet) whose sign, phase and screened reach are set by the competition between the
thermal penetration depth √(α/ω), the Brinkman length √K and the viscous depth — physics that an external gradient
(El Sayed et al. 2026) or an external force (El-Sapa et al. 2026) cannot produce.

Contribution bullets (revised):
1. Exact multi-mode solution for a cap-heated Janus sphere with modulated flux in an unsteady Brinkman medium
   (thermophoretic slip on a rigid surface, particle inertia, force from the traction) — the self-propelled
   counterpart of the externally driven problems of El Sayed et al. (2026) and El-Sapa et al. (2026).
2. Closed-form steady drift U_s(λ, κ) of a self-thermophoretic Janus particle in a Brinkman medium (the thermal,
   analytical counterpart of the numerical self-diffusiophoretic result of Zhang et al. 2025), recovering
   Bickel et al. (2013) and Leshansky (2009).
3. The oscillating stresslet S(ω) and the screened oscillating flow field: when the particle switches between
   pusher-like and puller-like stirring within a cycle, and how far the stirring reaches as √K, δ_T and the viscous
   depth compete. This is the result neither supplied paper can give (their forcing is a single n = 1 mode).
4. Experimental read-outs: drift-to-dither visibility ratio |U_ω|/(2πU_s) and peak medium heating at distance d vs
   ω for a ≈ 0.5–2 μm gold-capped silica particles in a hydrogel-like medium.

## 6. Reviewer risks and answers (revised)
| Objection | Answer in the paper |
|---|---|
| "Drift + zero-mean dither is already in El Sayed et al. 2026" | Cite it explicitly as the starting observation; claim only the multi-mode (stresslet, far-field) and Brinkman-medium results |
| "This is El Sayed 2026 + El-Sapa 2026 combined" | Show quantitatively what is new: the mode-2 stresslet, a sign switch of the stirring within the cycle (if the computation shows one), and a medium-heating map; show the n = 1 velocity is NOT the full story |
| "Linear theory, so zero net dither is obvious" | Say so upfront; the contribution is amplitude, phase, stresslet and heat confinement |
| "Steady part = Zhang 2025 / Leshansky with a different driver" | It is the ω → 0 limit and a validation, in closed form, with the κ dependence |
| "Unsteady terms negligible for micron particles" | Window: Ω_T = O(1) at ω ≈ 10⁵–10⁶ rad/s for a ≈ 1 μm; M² = Pr Ω_T² |
| "Orientation / beam geometry" | Fixed-orientation assumption with rotational diffusion time vs period; collimated-beam caveat |
| "Effective thermal properties of the matrix" | Local thermal equilibrium, effective conductivity/diffusivity |
| "Slip coefficient μ_T and its sign" | Scale by U_ref; sign sets direction only; Würger (2010) for estimates |
| "Is the force correct with slip in Brinkman?" | Derive from the traction; check against El-Sapa et al. 2026 (rigid limit, σ → −iω), Feng et al. 1998 and Leshansky 2009 |

## 7. Pivots to raise the novelty (for the author to choose)
- **P1 (recommended): same model, re-centred headline.** Lead with the oscillating stresslet and the screened stirring
  field (bullet 3) and the medium-heating map; demote drift/dither to the framework. Least work, clear separation
  from both papers.
- **P2: add a second, independent frequency effect — the thermophoretic slip mobility depends on frequency.** Not
  supported by a standard model; risky. Not recommended without a literature basis.
- **P3: Janus particle near a wall or interface in the Brinkman medium** (bispherical or reflection). Much stronger
  novelty, much more work; better as the group's next paper.

## Addendum (Stage 4, 2026-12-07): effect of the corrected fluid-inertia group

The fluid-inertia group was first taken as P = Pr/(εη) = 7; the correct value is 1/(Pr εη) ≈ 1/7. With it, the
oscillating stresslet of a silica particle is attenuated rather than amplified, so the strong point "the stress dipole
reverses during each cycle" holds only for conducting particles (κ ≳ 6 in a liquid, suppressed by Brinkman
screening). The novelty verdict is unchanged; the distinguishing results become: the stirring outlives the swimming
(the force-free stresslet mode is not filtered by particle inertia), the closed-form stresslet and its
high-frequency limit set by the effusivity ratio, and the puller–pusher alternation of conducting particles.
