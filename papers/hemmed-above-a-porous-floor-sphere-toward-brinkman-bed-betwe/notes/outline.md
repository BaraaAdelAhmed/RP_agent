# Outline (Stage 3, 2026-12-09)

Target: Physics of Fluids. Single author: Baraa A. Ahmed (from the research guide).

## Physical model agreed in Stages 1–2
- Aerosol sphere (radius a, conductivity k_p) in a gas (μ, k), slip-flow regime (Kn < 0.1). Low Re and Pe.
- Brinkman bed z < −z0: effective viscosity μ_e, permeability K, porosity ε, effective conductivity k_b.
- Clear gas above the bed between two rigid side walls x = −d1, x = d2 (d1 ≠ d2). The walls rest on the bed, and the
  bed continues beneath them, sealed there (W-a).
- Far-field temperature gradient −E e_z normal to the bed (hot above, cold collector bed below). In the bed it is
  −(k/k_b)E e_z, from flux continuity.
- Particle surface: temperature jump C_t, thermal creep C_s, frictional slip C_m. Thermal-stress slip C_h is left out
  (decision 2 below).
- Bed surface: Ochoa-Tapia–Whitaker stress jump (β) plus thermal creep along the solid fibres, coefficient C_s^b,
  driven by the tangential temperature gradient. Temperature and heat flux are continuous.
- Wall faces and sealed strips: no penetration, tangential velocity equal to the thermal creep (C_s^w) driven by the
  wall temperature. Walls held at the far-field linear temperature (conducting walls, as in Keh & Chen 2003).
- Consequence: uniform creep along the walls drives a background thermo-osmotic flow in the channel, independent of
  the particle (an upward wall-slip and downward core counterflow cell that turns near the bed). The particle
  velocity is its thermophoretic velocity plus the effect of this background flow. They are computed separately and
  superposed linearly (as Keh & Li 2017 did for a cavity). Closure far above the bed: zero net volume flux
  (decision 3).
- Output: the particle velocity U normal to the bed (F_z = 0); the sphere is held on its vertical path (lateral force
  not reported).
- Dimensionless groups: δ = z0/a − 1, h1 = d1/a, h2 = d2/a, α = a/√K, γ = μ_e/μ, ε, β, k* = k_p/k, k_b* = k_b/k,
  C_t Kn, C_m Kn, C_s, C_s^b, C_s^w. Reference velocity U0 = the unbounded thermophoretic velocity (Brock/Keh form);
  report U* = U/U0.

## Title
See title_options.md (recommended: option 5).

## Abstract (guide bullets only)
Context (thermophoretic collection on porous media in narrow channels); gap (no confined, permeable, conducting
collector); approach (exact 3D Brinkman-interface images plus collocation); 2–3 quantitative findings; implication
for precipitator and sampler design.

## 1. Introduction (guide points only, written by the author)
1.1 Thermophoretic deposition on porous collectors in confined channels: precipitators, samplers, filters,
    microelectronics; why walls and a porous collector matter.
1.2 Related work and the gap: thermophoresis near planes (Chen 1999; Keh & Chen 2003; Keh & Chang 2006; Faltas et al.
    2023), particles near Brinkman interfaces (Faltas et al. 2021; Ragab et al. 2025), 3D confinement (Romanò et al.
    2020; Khabthani et al. 2012; Bhattacharya et al. 2005). Gap: no lateral confinement above a permeable,
    heat-conducting bed, and no 3D images at a stress-jump interface.
1.3 Contributions (the four bullets of the novelty report, plus the thermal creep finding) and the paper's
    organisation.

## 2. Thermophoresis of a Confined Aerosol Sphere above a Brinkman Bed: Problem Formulation
2.1 Geometry, assumptions and governing equations
    - Schematic (Fig. 1). Coordinates; continuum slip regime, Kn, Re and Pe estimates; justification of Brinkman and
      the stress jump for high-porosity fibrous collectors.
    - Laplace equations in the gas, particle and bed; Stokes in the gas; Brinkman in the bed. Notation table.
2.2 Thermal and hydrodynamic boundary conditions
    - Particle: temperature jump and flux continuity; tangential velocity with thermal creep and frictional slip.
    - Bed surface: T and flux continuity; continuity of velocity and normal stress; stress jump with the bed
      thermal-creep term (coefficient and Knudsen basis justified and cited).
    - Walls and sealed strips: prescribed temperature; no penetration plus wall thermal creep. Far-field and decay
      conditions.
2.3 Decomposition and the force-free condition
    - Total velocity = background thermo-osmotic flow + particle problem; linearity.
    - Particle problem = (thermal-slip problem with the sphere held fixed) + (translation problem); F_z = 0 gives U.
    - Nondimensional groups and the reference velocity U0. Why the problem is hard: 3D, three boundaries, two coupled
      fields, and no common transform.

## 3. Exact Brinkman-Interface Images and the Hybrid Image–Collocation Solution
3.1 Thermal images
    - Fourier transform in (x, y); reflection and transmission of every decaying solid harmonic at a conducting bed
      (closed form in k_b*). Wall-temperature sources. Collocation for the temperature (sphere, walls).
3.2 Hydrodynamic images for Lamb modes and point forces
    - Papkovich–Neuber (gas) and Darcy-pressure-plus-Brinkman (bed) Fourier fields; the 2×2 toroidal and 4×4 poloidal
      systems; forcing by bed thermal creep. Hobson's theorem for the Lamb modes; reduction to Hankel integrals; the
      point-force Green function of the bed. Check: m = 0 reproduces Faltas et al. 2021.
3.3 Hybrid collocation, background flow and asymptotics
    - Unknowns and symmetry (y = 0); collocation sets; least squares and SVD; force from the p_{−2} coefficient.
    - The background thermo-osmotic flow: the sphere-free problem, solved with the same wall forces in 2D (line
      forces), and its effect on the sphere (the generalised Faxén term computed from the collocated disturbance).
    - Reciprocal-theorem identity U = surface integral of the slip velocities weighted by the drag-problem traction
      (an independent check). Far-field reflections; near-contact lubrication on a creeping stress-jump bed.
    - Algorithm box (algorithm environment). Cost and convergence. Long derivations go to Appendices A–C.

## 4. Thermophoretic Velocity under Lateral Confinement: Results and Discussion
4.1 Parameters, validation and convergence
    - Parameter table (booktabs) with realistic values: a = 0.5–5 μm, air, fibrous filter ε = 0.9–0.97, fibre radius
      5–20 μm, K from Davies/Happel, k_b* from fibre/air conductivities, C_s = 1.17, C_m = 1.14, C_t = 2.18.
    - Validation table: unbounded U0 (Brock); rigid isothermal floor (Chen 1999 / Keh & Chang 2006 one-wall limit);
      isothermal drag on the stress-jump bed (Faltas et al. 2021); floor far away (side walls only, Keh & Chen 2003);
      rigid-corner drag (Romanò et al. 2020).
    - Convergence table in N and M; wall residuals; condition numbers.
4.2 Effects of the bed and the side walls on the thermophoretic velocity
    - The parametric figures P1–P6 (below), each followed by trend, cause (traced to the analysis) and implication.
4.3 Thermal creep, flow topology and deposition regimes
    - Creep figures P7–P8, streamlines, regime map, the asymptotic-versus-exact overlay; insights, limitations
      (Fz-only constraint, flat bed, semi-infinite bed, continuum bed creep) and sensitivity.

## 5. Conclusion (guide bullets)
Contributions; key numbers (to be filled with \val macros); limitations; future work (lateral drift of a free
particle, finite-thickness collector, non-spherical particles).

## Appendices
A. Fourier reflection and transmission coefficients (thermal, toroidal, poloidal), with every step.
B. Hobson representation of Lamb modes and reduction to Hankel integrals; point-force Green function of the bed.
C. Background thermo-osmotic flow in the channel above the bed.

## Figures and tables
Main quantity: U* = U/U0 (normalized thermophoretic velocity toward the bed). Default values unless varied: α = 10,
γ = 1, ε = 0.9, β = 0.5, k* = 10, k_b* = 2, C_t Kn = 0.1, C_m Kn = 0.05, C_s = 1.17, C_s^b = C_s^w = 1.17 (creep on).
Default geometry: h1 = h2 = 2 (centred) unless varied. Curve values below are provisional; they will be re-chosen if
`rp.py curves` flags overlapping curves.

- Fig. 1 Schematic (standards §5): cut-away of the channel above the fibrous bed with the walls resting on it, the
  sphere off-centre, the gradient arrow, the hot top / cold bed shading; no equations.
- Table: validation against the limits listed in 4.1. Table: convergence in N and M.
- P1: U* vs δ ∈ [0.05, 10] (log x), curves α = 1, 3, 10, 30, ∞ (impermeable). Claim: permeability shifts the near-bed
  slowdown.
- P2: U* vs δ, curves k_b* = 0.1, 0.5, 1, 2, 10. Claim: a conducting bed reshapes the local gradient: a poorly
  conducting bed speeds up deposition, a highly conducting one slows it.
- P3: U* vs δ, curves channel half-width h1 = h2 = 1.5, 2, 3, 5, ∞. Claim: lateral confinement versus bed
  proximity; which one dominates.
- P4: U* vs off-centre position of the sphere axis, swept until the smallest sphere–wall gap is 0.2a
  (|x_c| ≤ W/2 − 1.2 about the channel centre), for W = h1 + h2 = 4 and 6, curves δ = 0.2, 0.5, 1, 3
  (author's decision, 2026-12-10, replacing the original x_c range, which would have put the sphere into a wall). Claim: asymmetry effect, symmetric about the centre only when the creep cell is symmetric.
- P5: U* vs δ, curves β = −1, 0, 0.5, 1. Claim: the stress-jump coefficient's effect is limited to small gaps.
- P6: U* vs k* (k_p/k from 0.1 to 100, log), curves δ = 0.2, 1, 5 plus unbounded. Claim: the particle conductivity
  dependence is inherited from Brock's factor, modified by confinement.
- P7: U* vs δ, curves bed creep C_s^b = 0, 0.5, 1.17, 2 (wall creep off). Claim: bed creep competes with
  thermophoresis near the bed; possible arrest.
- P8: U_total* (including the background flow) vs x_c across the channel, curves C_s^w = 0, 0.5, 1.17 at δ = 1 and 3.
  Claim: wall creep makes deposition faster in the core and slower near the walls, or the reverse.
- Streamlines (4+ panels): background creep cell; disturbance flow at δ = 0.3 with creep off and on, centred and
  off-centre.
- Regime map: sign of U* in the (α, C_s^b) or (δ, C_s^b) plane: deposition versus arrest (creative angle 1).
- Asymptotic-versus-exact overlay: far-field formula and near-contact lubrication with the collocation result.

At least 6 parametric figures (P1–P8 = 8) cover α, k_b*, h1 = h2, asymmetry, β, k*, C_s^b, C_s^w.

## Creative angles (author approves with the structure)
1. Arrested deposition: an inverse question. For which (δ, α, C_s^b, k_b*) does U* vanish? A zero-velocity curve and a
   regime map, with the mechanism traced through the reciprocal-theorem decomposition into thermal-slip and bed-creep
   contributions.
2. Reciprocal-theorem identity: U as a weighted surface integral of the slip velocities with weights from the
   isothermal drag problem. It gives an independent check of the force-free collocation, and it splits U into
   additive contributions from the particle's own creep, the bed creep and the wall creep (a budget explaining where
   the motion comes from).
3. Additive-confinement collapse: in the far field, U* − 1 ≈ (floor term) + (wall terms). Plot the full results
   against the sum of the single-boundary corrections to see where the walls and the bed stop acting independently
   (the interaction term), as a master curve.

## Algorithm (Analysis section)
Input parameters → thermal images → thermal collocation (sphere, walls) → slip velocities → flow collocation for the
fixed-sphere slip problem and the translation problem (same matrix, two right-hand sides) → U from F_z = 0 →
background-flow contribution → U_total.

## Decisions for the author (Stage 3 gate)
1. Title (title_options.md).
2. Thermal-stress slip C_h on the particle (as in Faltas et al. 2023): left out by default to keep the parameter count
   down; include it?
3. Closure of the background creep flow far above the bed: zero net volume flux (closed or long channel; recommended)
   or zero pressure gradient (channel open to a reservoir).
4. Structure, figure plan and the three creative angles.

## Author decisions at the Stage 3 gate (2026-12-09)
1. Title 5: "Hemmed above a porous floor: thermophoresis of an aerosol sphere toward a Brinkman bed between rigid side
   walls".
2. No thermal-stress slip (C_h = 0).
3. Background creep flow closed by zero net volume flux far above the bed.
4. Structure, figure plan and creative angles approved.
