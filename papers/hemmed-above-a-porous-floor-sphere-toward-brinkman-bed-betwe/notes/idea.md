# Stage 1 — Idea (started 2026-12-09)

Source: Paper Pipeline app, idea card "Hemmed above a porous floor: creeping motion of a sphere toward a Brinkman bed
between rigid side walls" (target venue: Physics of Fluids; co-author on card: Baraa A. Ahmed), with the attached
research note `inputs/three_interfaces_proposal.pdf` (5 pages, 7 Dec 2026; text in `inputs/three_interfaces_proposal.txt`).

## What the card and the note propose
- One paper in three stages: (A) sphere moving normal to a stress-jump Brinkman floor (validation against the authors'
  2021 Eur. J. Mech. B/Fluids solution, doi:10.1016/j.euromechflu.2021.08.005); (B) one side wall + floor (L-shaped
  corner); (C) two side walls + floor (three interfaces).
- Method: 3D Lamb general solution about the sphere; exact Fourier-space images of every Lamb mode (n, m) across the
  Brinkman floor (Ochoa-Tapia–Whitaker stress jump); sheets of point forces behind the side walls, each carrying its own
  exact floor image (floor Green's function); least-squares collocation on the sphere and on finite wall patches.
- Outputs: normal drag; off-centre sideways force and torque; channel confinement; settling trajectories near the corner.
- Benchmarks: k → 0 (sphere in a rigid U-channel), k → ∞ (Ganatos–Pfeffer–Weinbaum 1980, two parallel walls),
  d1, d2 → ∞ (2021 single-interface solution), z0, d2 → ∞ (single wall, Goldman–Cox–Brenner / Faxén).

## First reading: points to settle
1. The note mixes two geometries: §2 is a two-wall rigid corner with the sphere moving PARALLEL to the floor; §3 and the
   card are the sphere moving NORMAL to the porous floor between two side walls. The paper should be §3 (the card).
2. Walls vs bed — this decides whether the floor treatment is "exact":
   - Walls continue into the bed (channel walls bounding both clear and porous regions): physical (packed-bed or
     hydrogel channel), but no-slip must also be imposed on the wall patches inside the porous region. With the
     floor Green's function the porous-side field is known in closed (Fourier) form, so this only adds collocation
     points on x = −d1, d2 for −z0 − several·√k < z < −z0; Brinkman screening keeps that patch short.
   - Walls end at the floor (thin fences on an unbounded bed): the floor Green's function is then exact everywhere,
     but the bed continues under fluid on both sides of each wall, so the "behind-the-wall" singularities would sit in
     physical fluid; the clean version of this is a sphere between two thin plates standing on a bed — less physical.
   - Recommendation: walls continue into the bed (option 1).
3. The (n, m) Brinkman-floor images for m = 0 (2021) and m = 1 (Hankel form, `papers/skewed-descent-of-a-slip-sphere-
   toward-a-stress-jump-porous/`) already exist in the authors' work. The new pieces are general m (needed once side
   walls break axisymmetry) and, above all, the confinement. The novelty must therefore be stated as the bounded
   geometry, and the text must avoid recycling the skewed-descent paper (self-overlap check in the 2nd draft).
4. Corner regularity: Moffatt (1964) covers two no-slip planes; the junction of a no-slip wall with a stress-jump
   Brinkman interface is not covered by it. A short local analysis (or a numerical check of convergence near the
   junction) is needed — possibly a small creative result in itself.
5. Scope: three stages in one paper is heavy for PoF. Proposal: (A) only as validation, (B) as the d2 → ∞ limit,
   main results for (C). Trajectories need more than the normal mode (lateral translation across the channel and
   rotation, because off-centre the modes couple) — decide whether to include them.
6. Unknown counts: wall patches of size ~8–12 max(d1, d2) with clustered nodes, two walls, symmetry about y = 0 (and
   x = 0 when d1 = d2). Expect a few thousand unknowns; feasible in Python with least squares, but the floor Green's
   function is a 2D Fourier integral per singularity–field pair, so fast evaluation (Hankel form + rotation, or
   tabulation in (ρ, z, z')) is the main computational risk.

## Dimensionless groups (draft)
h = z0/a (gap to floor), d1/a, d2/a (wall distances), α = a/√k, γ = μe/μ, β (stress jump).

## Decisions from the author (2026-12-09)
- Side walls STOP at the floor (author's choice over the recommendation). Consequence: the bed is continuous under the
  walls. Physically consistent reading = two thin rigid plates (fences/fins) standing on the bed with fluid on both
  sides; then the wall singularities must lie ON the wall planes (single-layer force densities built from the floor
  Green's function), not behind them, because the region behind a thin wall is real fluid. To confirm with the author.
- Motion: translation normal to the porous floor (i.e. parallel to the walls) with the sphere off-centre, d1 ≠ d2.
  Outputs: drag Fz, induced lateral force Fx and torque Ty (the centred case d1 = d2 as a special case).
- Particle: rigid no-slip sphere.
- Scope: configuration C (two walls + floor) is the main problem; A (floor only, 2021 EJMB/F) and B (one wall + floor,
  d2 → ∞) appear as validation limits.

- Research guide doc read (condensed in `inputs/research_guide_summary.md`): single author; stress jump written with the
  porosity factor μe/ε; validation table and convergence checklist adopted. The guide's optional L-corner settling
  trajectories are out of scope per the author's motion choice (kept as a possible remark/future work).

## Idea in one sentence (draft)
We give the first finite-size solution for a rigid sphere translating normal to a stress-jump Brinkman bed while
confined off-centre between two rigid side walls standing on the bed, and quantify how the walls and the bed
permeability together set the drag, the wall-induced lateral force and the torque, from the open-floor limit to the
corner limit.

## Can configuration C be solved analytically? (author's question, 2026-12-09)
- Exact closed form: no. Even a sphere between two parallel walls without a floor (Ganatos–Pfeffer–Weinbaum 1980) has no
  closed form; with a floor the domain is not separable (Stokes no-slip on two parallel walls does not separate in x
  together with a horizontal interface, and walls that END at the floor create edges where wall meets bed: a mixed,
  Wiener–Hopf-type problem). A semi-analytical solution (exact images + collocation) is the best "exact" route.
- Analytical asymptotic theories that are feasible and would strengthen the paper:
  1. Far field (a ≪ d1, d2, z0), method of reflections: Fz/(6πμaU) = 1 + a[c_f(α, β, γ, ε)/z0 + c_w/d1 + c_w/d2] + O(a²),
     with c_w = 9/16-type single-wall parallel coefficients (Faxén), the two-wall sum from parallel-plate images, and
     c_f from the point-force image of the stress-jump Brinkman interface (closed form in the k → 0 and k → ∞ limits,
     a one-dimensional Fourier/Hankel integral in general). Leading coupling (Fx, Ty) for d1 ≠ d2 from the first
     wall–floor cross reflection: scaling and coefficient obtainable analytically.
  2. Near contact with the floor (δ → 0): lubrication theory for a sphere approaching a Brinkman stress-jump bed; walls
     enter only at higher order. Gives the leading singular (or saturating) drag analytically.
  3. Caveat: with walls that end at the floor (author's option), the wall is a half-plane, so the single-wall image
     (Blake) is exact only when the sphere is far from the wall's bottom edge; the edge correction is higher order in
     the far field but must be stated.
- Proposed role: these asymptotics bracket the collocation results (asymptotic-vs-exact overlays) and give closed-form
  design formulas; the full-range answer stays semi-analytical.

## Update 2026-12-09 (author): "no external forces", only F_z, d1 ≠ d2, semi-analytical, Keh-type thermophoresis
- New input: `inputs/Baraa_2-2025.pdf` (Ahmed, Zaky, Abbas, Mahrous, Chin. J. Phys. 94 (2025) 690–704,
  doi:10.1016/j.cjph.2025.02.003): sphere oscillating NORMAL to two parallel rigid plates in a Brinkman medium;
  axisymmetric; ψ = sphere part (Gegenbauer/Bessel) + Hankel-integral wall part; both plates satisfied exactly by
  Hankel transforms; collocation ONLY on the sphere; F from A_2. This is the author's "semi-analytical" style.
- "No external forces" read as force-free (phoretic) motion: thermophoresis of an aerosol sphere (slip-flow regime:
  temperature jump, thermal creep, frictional slip, possibly thermal-stress slip), velocity U from F_z = 0.
- Keh references found: Keh & Chen, AIChE J. 49 (2003) doi:10.1002/aic.690490906 (sphere at arbitrary position
  between two parallel walls, gradient PARALLEL to the walls); Keh & Chang, AIChE J. (2006) doi:10.1002/aic.10788
  (sphere PERPENDICULAR to two plane walls); Chen, Aerosol Sci. Technol. (1999) doi:10.1080/027868299304561 (normal to
  one plane). Close prior work in the authors' group: Faltas, Sherief, Allam, Nashwan, El-Sayed, Phys. Rev. Fluids 8
  (2023) 054102 doi:10.1103/physrevfluids.8.054102 (thermophoresis of a sphere in a microchannel with permeable walls
  bounding a porous medium, semi-analytical + collocation) — main novelty risk, to check in Stage 2.
- Consequence for the geometry: the side-wall + floor geometry (three planes) cannot be done in the author's style
  (exact planes + collocation only on the sphere): there is no common transform. The axisymmetric reconfiguration
  can: sphere between a Brinkman stress-jump floor (distance d1) and a rigid parallel ceiling (distance d2 ≠ d1),
  temperature gradient normal to both, force-free thermophoresis toward the floor; both planes exact by Hankel
  transforms (thermal and flow problems), collocation on the sphere only; F_x ≡ 0 by axisymmetry.
  Application: thermophoretic precipitator / sampler with a porous (filter, fibrous mat, membrane) collection plate.

## M. El-Sayed paper read (author upload, 2026-12-09): `inputs/ElSayed2023_PRFluids.pdf`
Faltas, Sherief, Allam, Nashwan, El-Sayed, Phys. Rev. Fluids 8 (2023) 054102. Thermophoresis of an aerosol sphere at an
arbitrary position (z1 ≠ z2) between two plane walls, gradient perpendicular to the walls, axisymmetric. Walls:
"naturally permeable" = Beavers–Joseph–Saffman slip u_ρ = (√K/β) ∂u_ρ/∂n with NO penetration (u_z = 0), Darcy outside,
valid for small K, same slip parameter λ on both walls. Thermal: walls held at the far-field linear temperature
(Dirichlet, T = T∞ on both walls); temperature jump C_t, conductivity ratio k*. Particle slip: frictional C_m, thermal
creep C_s, thermal-stress slip C_h. Method: Ganatos et al. Fourier–Bessel ψ_w + Gegenbauer ψ_s, collocation on the
sphere only (temperature series follows Keh & Chang 2006).

## What the reconfigured problem adds beyond El-Sayed 2023 (to test in Stage 2)
1. A real Brinkman bed (any permeability, high-porosity filters/fibrous mats) with Ochoa-Tapia–Whitaker stress jump:
   gas PENETRATES the bed (normal velocity continuous, transmitted Brinkman flow) — El-Sayed has u_z = 0 and small K.
2. Heat conducts into the bed: temperature and flux continuous at the floor with bed conductivity k_b (new parameter
   k_b/k) instead of a wall held at T∞ — the bed reshapes the local gradient that drives the particle.
3. Asymmetric channel: porous floor + rigid (impermeable, conducting) ceiling, z1 ≠ z2.
4. Isothermal limit links to the authors' 2021 EJMB/F stress-jump paper; k → 0 recovers Keh & Chang (2006) for one
   rigid + one rigid wall only if the floor becomes impermeable and isothermal → validation ladder:
   Keh & Chang 2006 (two rigid walls), Chen 1999 (one wall), El-Sayed 2023 (BJS walls, small K, as a comparison),
   Faltas et al. 2021 (isothermal drag), unbounded (Brock / Keh).
Honest preliminary verdict: partially novel (incremental relative to the group's own 2021 and 2023 papers); the
strong point must be the penetrable, heat-conducting bed and its effect on deposition.

## Final Stage-1 decisions (author, 2026-12-09)
- Geometry: guide configuration C. Walls RESTING on the bed (model W-a): solid wall blocks x < −h1, x > h2 above the
  floor, bed continues beneath and is sealed under them (v = 0 on wall faces and on the floor strips under the walls).
- Driving: THERMOPHORESIS (force-free): uniform far-field temperature gradient normal to the floor (parallel to the
  walls); aerosol sphere in the slip-flow regime. Velocity U from F_z = 0 (thermal force + hydrodynamic drag).
- Output: F_z only (sphere's thermophoretic velocity normal to the floor); off-centre d1 ≠ d2.
- Thermal problem needs the same machinery: Laplace in the gas, in the particle and in the bed (bed conductivity k_b),
  continuity of T and flux at the floor, walls and sealed strips at prescribed (far-field) temperature or insulated
  (to choose in Stage 3).

## Idea in one sentence (for novelty search)
The thermophoretic velocity of an aerosol sphere moving normal to a permeable, heat-conducting Brinkman bed
(stress-jump interface) while confined off-centre between two rigid side walls resting on the bed — a fully
three-dimensional, three-boundary problem solved semi-analytically with exact Fourier images of the floor and
collocation on the sphere and walls.

## Author question (2026-12-09): replace the Brinkman bed by a flat interface between two immiscible fluids?
Assessment (flat, non-deformable, clean interface; viscosity ratio λ = μ2/μ1; side walls through both fluids):
- λ → 0 (free surface): the interface is a mirror-symmetry plane (u_z odd, u_t even). Reflecting the domain gives the
  sphere plus its mirror sphere between two infinite parallel walls. The walls are exact by the Ganatos / Keh–Chen
  double Fourier transform and the mirror sphere is exact by reflecting the Lamb coefficients, so collocation is
  needed on the sphere only. Fully semi-analytical.
- General λ: in free space the interface Green function is the weighted mix (free surface + λ·rigid wall)/(1 + λ)
  (Lee, Chadwick & Leal 1979), but the rigid-wall part is not a reflection symmetry, so with side walls the
  three-plane obstruction returns. Options: alternate the exact channel operator with the exact interface operator
  until converged (collocation still only on the sphere; exact in one step at λ = 0, slower as λ grows; convergence
  unproven), or collocate on the interface.
- Thermophoresis caveats: aerosol over a liquid has λ ≈ 50 (water/air), so the interface is almost a rigid wall.
  A colloid in a liquid under a free surface has an almost insulating interface, so a temperature gradient normal to
  it cannot be imposed, and Marangoni stresses appear if the interface temperature varies. Force-free motion normal to
  a free surface fits a self-propelled particle (squirmer) better than thermophoresis.
