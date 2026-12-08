# Outline: Resistance and trajectories of the skewed descent of a slip droplet near a stress-jump porous layer

(Title chosen by the author on 2026-12-07; structure approved.)

Target: Physics of Fluids (default `article` class, 2 cm margins; switch to REVTeX/AIP when submitting).

## Notation (consistent with Faltas et al. 2021; to be checked against that paper in Stage 4)
- a: drop radius. h: distance from the drop centre to the plane interface. Clearance ε = h/a − 1 (all figures); the
  2021 paper's δ = a/h is used only when comparing with its tables.
- μ: viscosity of the surrounding fluid. μ_i: viscosity inside the drop, κ = μ_i/μ.
- K: permeability. μ̃: effective (Brinkman) viscosity. Viscosity ratio η and permeability parameter α = a(μ/(μ̃K))^{1/2}
  as defined in the 2021 paper.
- σ: stress-jump coefficient (−1 ≤ σ ≤ 1). β: interfacial slip coefficient, β* = aβ/μ (β* → ∞ means no slip between
  the drop and the outer fluid).
- U = (U_x, 0, U_z) and Ω = (0, Ω_y, 0): translation of the drop and the rigid-rotation part of its motion.
- Resistance coefficients: f_n (normal), f_tt, f_tr, g_rt, g_rr (tangential block). Torque-free combination
  f_t,eff = f_tt − f_tr g_rt / g_rr.

## Main output quantities and the parameters that drive them
Outputs: f_n(ε); f_t,eff(ε); the induced rotation ratio aΩ_y/U_x; the local approach angle φ(ε) and the final approach
angle φ_0 = φ(ε → ε_c); the trajectory ε(x/a); the contact time T_c (time to reach a cut-off clearance ε_c).
Key parameters: ε, α, κ, σ, β*, η, and the force angle θ.
Default values (one changed per figure): α = 10, κ = 1, σ = 0.3, β* = 10, η = 1, ε_c = 10⁻³. All defaults are to be
checked for visibility with `rp.py curves`.

---

## Abstract (guide bullets, plus a commented-out draft paragraph)
Context: particles and drops reaching porous beds. Gap: the parallel mode near a stress-jump interface, and droplets
near any porous interface. What we do: an exact solution by two methods. Key results. Implication.

## 1. Introduction (guide points only)
### 1.1 Drops, bubbles and particles approaching permeable boundaries
- Membrane filtration and oil–water separation, emulsions on filter cakes, deposition on biofilms, sediment and mucus;
  oblique settling under gravity on inclined beds and under cross-flow.
- Why oblique motion requires both the normal and the coupled parallel resistance.
### 1.2 Hydrodynamic resistance near rigid, fluid and porous boundaries
- Rigid walls: Goldman, Cox & Brenner 1967 (parallel); O'Neill-type exact solutions. Fluid interfaces: Lee & Leal 1980.
  Drops near walls: Shapira & Haber 1990.
- Porous boundaries: O'Neill & Bhatt 1991; Broday 2002; Damiano et al. 2004 (parallel, small permeability, no stress
  jump); Khabthani et al. 2012 (Darcy slab, Beavers–Joseph); Faltas et al. 2021, 2025, 2026 (axisymmetric, stress jump).
- Stress-jump condition: Ochoa-Tapia & Whitaker 1995; Valdés-Parada et al. 2009.
- Contact near permeable walls: Goren 1979; Nir 1981; Ramon et al. 2013; Rebouças & Loewenberg 2021 (normal approach
  only).
- Gap: no droplet near any porous interface; no parallel mode with a stress jump; no oblique trajectory onto a permeable
  bed.
### 1.3 Contributions and organisation
- The four contribution bullets from the novelty report; one sentence on the organisation of the paper.

## 2. Slip droplet near a stress-jump Brinkman half-space
### 2.1 Configuration, governing equations and dimensionless groups
- Geometry: a drop above the plane z = 0, fluid above, Brinkman medium below. Stokes equations outside and inside the
  drop; Brinkman equation in z < 0.
- Assumptions, each with its justification: small Reynolds number; small capillary number (spherical drop; a stated
  bound, Ca ≪ ε, near contact); continuum Brinkman description (clearance much larger than the pore scale, √K/a ≪ ε);
  rigid, homogeneous, isotropic porous matrix; no surfactant (the slip coefficient models interfacial slip).
- Non-dimensionalisation and the groups ε, α, η, σ, κ, β*, θ, with their physical ranges.
- **Table 1, application range:** rows are oil droplets on oil–water separation membranes; emulsion drops on filter
  cakes; air bubbles on biofilms; drug-carrier droplets or liposomes near hydrogel or tissue (glycocalyx); silt or
  colloids settling on sediment beds. Columns give a, K (and √K), μ_i/μ (κ), the expected range of α, the gap at which
  the Brinkman continuum fails (ε_min ≈ √K/a), Ca, and the source of each value (references to be found with
  `rp.py search` and added with `addref`; `\TODO{}` wherever no reference is found). The table sets the parameter
  ranges used in Sec. 5 and shows which regime each application falls into.
### 2.2 Conditions on the drop surface and at the porous interface
- Drop surface: normal velocity equals the rigid-body normal velocity (no deformation, no penetration); continuity of
  tangential stress; Navier slip between the inner and outer tangential velocities, scaled by β; regularity inside.
- Plane z = 0: continuity of velocity and normal stress; Ochoa-Tapia–Whitaker jump in tangential stress (sign as in the
  2021 paper). Decay at infinity in both half-spaces.
- Limits: κ → ∞ gives the slip solid sphere; β* → ∞ gives the clean Hadamard–Rybczynski drop; κ → 0 gives a bubble.
### 2.3 Mode decomposition, resistance matrix and the oblique descent problem
- Linearity of every equation and condition, plus invariance of the geometry under rotation about the z axis, splits any
  motion into an axisymmetric (m = 0) normal mode and a non-axisymmetric (m = 1) tangential mode. Reflection in the
  plane y = 0 decouples the y components.
- Resistance relations: F_z = −6πμa f_n U_z; (F_x, T_y/a) through the 2 × 2 tangential block. For a drop, Ω is the
  rigid-rotation part of the internal motion, which an external torque on the drop could prescribe. Symmetry of the
  block follows from the Lorentz reciprocal theorem, extended to the two-fluid–Brinkman system with the stress jump
  (proof in the appendix).
- Torque-free descent under F = F(cos θ, 0, −sin θ): the trajectory equations, the approach angle tan φ = (f_n/f_t,eff)
  tan θ (to be confirmed by the derivation), and the contact time T_c = ∫ f_n dε up to the cut-off ε_c.
- Why the problem is hard: a non-axisymmetric three-region problem; coupled Hankel integrals; ill-conditioning and slow
  convergence as ε → 0; lubrication singularities that permeability and mobility weaken.

## 3. Solution by Lamb series, Hankel transforms and boundary collocation
### 3.1 Representation of the flow in the three regions
- Exterior: the Lamb general solution in spherical harmonics of order m = 0, 1 (decaying), plus a reflected field given
  by Hankel-transform integrals (kernels J_m, J_{m±1}) regular in z > 0.
- Interior: the Lamb solution with growing harmonics, regular at the drop centre.
- Brinkman region: Hankel integrals decaying as exp(√(τ² + α²) z) (modified-Helmholtz vorticity part plus harmonic
  pressure part).
- Completeness: Lamb's theorem for the spheres, and the Hankel representation for half-space solutions with decay.
### 3.2 Interface conditions in Hankel space and the collocation system
- The plane conditions are imposed analytically and give the reflected and Brinkman amplitudes as linear functionals of
  the exterior Lamb coefficients (closed-form 3 × 3 or 4 × 4 Hankel-space system, with the stress-jump term α σ η⁻¹).
- The drop-surface conditions (normal velocity, tangential-stress continuity, Navier slip) are imposed at N collocation
  points on a meridian, using the multipole collocation of Gluckman, Pfeffer & Weinbaum, as in the 2021 paper.
- Numerical evaluation of the oscillatory Hankel integrals: exponential decay e^{−τ(h−r cos θ)}, quadrature with tail
  control.
### 3.3 Force, torque and convergence
- Force and torque from the leading Lamb coefficients alone (Stokeslet and rotlet strengths), so no surface integral
  is needed.
- Convergence in N to four significant figures; an accuracy check through reciprocity (f_tr against g_rt).

## 4. Bipolar-coordinate solution and near-contact asymptotics
### 4.1 Bipolar series inside and outside the drop
- Tangential-sphere bipolar coordinates (ξ, η, φ): the drop surface is ξ = ξ₀ and the interface plane is ξ = 0.
  Stokes flow in the fluid gap 0 < ξ < ξ₀ and inside the drop ξ > ξ₀, using the m = 0 and m = 1 representations of
  Stimson–Jeffery/O'Neill and of Goldman, Cox & Brenner, extended to a drop as Lee & Leal (1980) did.
- The drop-surface conditions give three-term recurrence relations in n.
### 4.2 Coupling the bipolar series to the Brinkman half-space
- The Brinkman equation is not separable in bipolar coordinates, so the porous side cannot be written as a bipolar
  series. It is written as Hankel integrals (as in Sec. 3). The traces on ξ = 0 are matched using the classical
  Hankel-transform representation of bispherical harmonics on the plane ((cosh ξ − cos η)^{1/2} P_n^m(cos η) at ξ = 0
  as Laplace–Hankel integrals). This gives an infinite linear system for the bipolar coefficients, coupled through
  closed-form kernels, valid for **all** κ, β*, α, η and σ.
- Truncation and convergence. Pure-bipolar special cases used as exact checks: α → ∞ (impermeable wall: GCB 1967
  and O'Neill 1964 for a solid; Lee & Leal-type results for a drop near a wall) and α → 0, η = 1 (an unbounded
  drop).
- Agreement with Sec. 3 to four significant figures across the whole parameter range; bipolar is the reference at
  small ε and collocation at large ε.
### 4.3 Near-contact asymptotics
- Matched inner (gap) and outer regions, with the Brinkman layer entering through an effective slip and permeation
  condition at the plane. Leading-order forms of f_n and f_t,eff as ε → 0 in each regime (rigid, mobile drop,
  permeable wall), and the crossover clearances ε* (permeability) and ε** (drop mobility).
- Consequences: whether T_c is finite, the final approach angle and the limiting sliding friction.

## 5. Results and discussion
### 5.1 Validation and agreement of the two methods
Tables in Sec. 5.1 (all numbers produced by the pipeline, written as `\val…` macros):
- **Table 2, validation I (rigid, impermeable limit):** f_tt, f_tr, g_rt, g_rr from both methods for κ → ∞, β* → ∞,
  α → ∞, against Goldman, Cox & Brenner (1967) at h/a = 1.0453, 1.1276, 1.5431, 2.3524, 3.7622 (their tabulated
  separations), with the relative error of each method.
- **Table 3, validation II (normal mode, Brinkman with stress jump):** f_n for the slip solid (κ → ∞) from both
  methods against Faltas et al. (2021, Table 2) at their (δ, α, σ, η, β*) values.
- **Table 4, validation III (drops and bubbles):** f_n and f_tt far from the plane against Hadamard–Rybczynski with
  slip (unbounded drop), and near an impermeable wall against Shapira & Haber (1990) for κ = 0, 1, 10, at
  h/a = 1.5, 2, 3, 5.
- **Table 5, method agreement and convergence:** f_n, f_t,eff and aΩ_y/U_x from methods I and II at ε = 10⁻³, 10⁻²,
  10⁻¹, 1, 3 for the bubble, the drop (κ = 1) and the slip solid, with the truncation used (N, number of bipolar terms)
  and the relative difference. Also the reciprocity residual |f_tr − (4/3)g_rt|/|f_tr|.
- **Fig. 2 (validation):** f_tt, f_tr, g_rr against ε (log x) for α → ∞, κ → ∞, β* → ∞, with GCB 1967 markers; f_n
  for κ → ∞ against the 2021 tables (markers); Hadamard–Rybczynski asymptote at large ε. Claim: both methods reproduce
  every classical limit.
- **Fig. 3 (error analysis):** (a) relative difference between the two methods against ε, for the three particle
  types; (b) convergence of f_t,eff with truncation N (collocation) and the number of bipolar terms. Claim: four
  significant figures everywhere; the region where each method is preferred.
### 5.2 Resistance of drops, bubbles and particles near a stress-jump bed (parametric figures P1–P4)
- **P1, Fig. 4: permeability.** (a) f_n and (b) f_t,eff against ε (log–log, ε from 10⁻³ to 10), curves α = 1, 3, 10,
  30, ∞ (κ = 1, σ = 0.3, β* = 10, η = 1). Claim: permeability weakens the normal singularity strongly and the
  tangential one weakly; the crossover ε*(α).
- **P2, Fig. 5: drop viscosity.** (a) f_n and (b) f_t,eff against ε, curves κ = 0 (bubble), 0.1, 1, 10, ∞ (slip solid);
  α = 10. Claim: interface mobility and wall permeability compete; which one dominates in which range of ε.
- **P3, Fig. 6: stress jump.** (a) f_t,eff and (b) aΩ_y/U_x against ε, curves σ = −0.9, −0.5, 0, 0.5, 0.9 (α = 3, so that σ
  matters, since its effect enters as α σ η⁻¹). Claim: the stress jump acts mainly on the tangential mode and on the
  rotation.
- **P4, Fig. 7: interfacial slip and viscosity ratio.** (a) f_t,eff against ε, curves β* = 0.1, 1, 10, ∞ (κ = 1);
  (b) f_n against ε, curves η = 0.25, 0.5, 1, 2, 4. Claim: slip moves a drop toward bubble behaviour; η shifts the
  effective permeability.
### 5.3 Oblique descent: rolling, trajectories, approach angle and contact time (P5–P8 plus maps)
- **P5, Fig. 8: rolling.** (a) aΩ_y/U_x against ε, curves α = 1, 3, 10, 30, ∞ (κ → ∞ and κ = 1); (b) regime map of the
  rolling direction near contact on the (α, σ) plane (contour of the sign change), for the slip solid and the drop.
  Claim: whether and where rolling reverses on a porous bed.
- **Fig. 9: trajectories.** (a) ε against x/a for θ = 15°, 30°, 45°, 60°, 75° (default parameters), with the
  impermeable-wall paths dashed; (b) local approach angle φ against ε, curves α = 1, 3, 10, 30, ∞ (θ = 45°).
- **P6, Fig. 10: contact time.** T_c (normalised by the Stokes settling time a/U_0) against α (log x, 0.3 to 100),
  curves κ = 0, 0.1, 1, 10, ∞; (b) T_c against κ, curves α = 1, 3, 10, 30. Claim: finite contact time and its scaling;
  the bed is slower to reach than a free drop needs, but faster than a rigid wall allows.
- **P7, Fig. 11: final approach angle and sliding friction.** (a) φ_0 against θ, curves α = 1, 3, 10, ∞; (b) effective
  sliding friction tan θ_c = U_x/|U_z| at ε_c against α, curves κ = 0, 1, ∞. Claim: permeable beds make particles land
  more steeply and slide less.
- **P8, Fig. 12: regime map (mobility versus permeability).** Contour of T_c(κ, α)/T_c(κ → ∞, α → ∞) on the (κ, α)
  plane, with the lines ε*(α) = ε**(κ) marking which mechanism controls the final approach. Claim: one map that
  classifies drops, bubbles and particles on porous beds.
- **Table 6, most influential parameters (sensitivity):** for each output (f_n and f_t,eff at ε = 0.01 and 1,
  aΩ_y/U_x near contact, φ_0, T_c), the normalised logarithmic sensitivity S_p = ∂ ln Q / ∂ ln p (finite differences
  about the defaults) for p = α, κ, β*, η, and the absolute sensitivity ∂Q/∂σ (σ can be zero or negative). Parameters are
  ranked per output and the dominant one is marked. One summary row per regime: near contact (ε = 10⁻²) and moderate
  gap (ε = 1).
- 5.3 ends with insights, limitations (spherical shape, continuum Brinkman, sensitivity to ε_c, semi-infinite layer)
  and sensitivity to the uncertain σ and η.

Figure count: schematic (Fig. 1), validation (Fig. 2), error analysis (Fig. 3), parametric P1–P8 (Figs. 4–8, 10–12,
eight figures, at least six required), trajectories (Fig. 9). Every result figure is produced by scripts in
`figure_src/`, with data saved and `rp.py curves` run.

## Creative angles (standards §5b) — approved by the author (2026-12-07)
1. **Exact reciprocal identity for slip.** Lorentz reciprocity gives the first-order slip correction from the
   no-slip solution alone: d f/d(1/β*) at β*→∞ equals −∫|t_t|² dS/(6π). Report it as a closed-form estimate,
   check it against the full solution (already verified to 0.1% at h/a = 5), and show where it fails as the gap closes.
2. **Dissipation budget.** The drag power 6π f U² splits into exterior viscous dissipation, interior (drop)
   dissipation, interfacial slip work β|u_s|², Darcy dissipation in the bed and stress-jump work at the
   interface. Plotting the shares against δ shows where the resistance comes from (gap squeeze, bed penetration
   or slip), and why a slip droplet near a permeable bed loses its lubrication singularity.
3. **Effective-gap master curve.** Near contact, collapse f_n (and f_tt) for all (β*, κ, α, σ) onto the rigid-wall
   lubrication curve by using an effective gap ε_eff = ε + c₁ℓ_slip + c₂/α, with c₁ and c₂ fitted and then
   explained. A design reading follows: which combination keeps the contact time finite.

## 6. Conclusion (guide bullets)
- Summary of the method and its validation; the key quantitative takeaways (crossover clearances, contact-time scaling,
  approach angles, rolling map); limitations; future work (finite layer thickness H, deformable drops, soft/core–shell
  particles, Brownian motion).

## Appendices (at most three, mathematics only)
- **Appendix A:** Lamb and Hankel representations, the Hankel-space interface solution, collocation matrix entries,
  and the force and torque formulas.
- **Appendix B:** the bipolar formulation inside and outside the drop, the plane-trace Hankel identities and the coupled
  infinite system, and the recurrence relations.
- **Appendix C:** the reciprocal theorem with a stress jump and drop interfacial slip, and the near-contact
  (lubrication) derivations.

## Code and reproducibility plan (Stage 4)
- `code/`: `collocation.py` (method I), `bipolar.py` (method II), `lubrication.py`, `trajectory.py`.
- `tests/`: Stokes and Hadamard–Rybczynski drag; the slip-sphere Basset drag (1 + 2λ)/(1 + 3λ) (as an analogue);
  GCB 1967 tangential coefficients; f_n against the Faltas et al. 2021 tables (κ → ∞); reciprocity; positive
  dissipation; agreement between the two methods.
- `pipeline.txt`: coefficient tables → figures; every quoted number through `record()` as a `\val…` macro.

## Changes made during Stage 4 (to report to the author at hand-over)
- Method II (Sec. 4) is the focus-centred representation: bipolar harmonics singular at the inner focus are finite
  combinations of focus multipoles (Laguerre–Hankel identity, Eq. (laguerre), proved for m = 0 and verified for
  m = 1), so the exterior series is placed at z_s = (h² − 1)^{1/2} with the exact Fourier-space reflection. No
  three-term recurrences are needed. A separate stream-function bipolar solution checks the normal mode at a rigid wall.
- The figures cover ε from 0.03 to 10 (not 10⁻³ to 10), and ε_c = 0.03 (not 10⁻³): the full solution is converged to
  four significant figures down to ε = 0.03, and the Brinkman continuum itself requires ε ≫ η/α (0.1 at α = 10).
  Sec. 4.3 (near-contact asymptotics) becomes the approved creative angles: the small-slip identity, the
  dissipation budget and an effective-gap reading of the near-contact data, within the computed range.
- θ is the angle between the driving force and the normal to the bed (θ = 0: normal approach); tan φ = (f_n/f_t) tan θ.
- Table 2 (rigid limit): methods I and II and Brenner; the GCB 1967 column needs the published table (author).
- Table 4 (drops near a wall): methods I and II with the first-reflection estimate; Shapira & Haber (1990) values
  were not available.
- Table 6 (sensitivity): elasticities over a decade from the computed parameter families (no extra solves).
- Fig. 12 (map): T_c on a 6 × 6 (κ, α) grid shown as an annotated heat map.
- Results (2026-12-07, after the full sweep):
  - Fig. 10 and Fig. 12 show the delay caused by the bed, ΔT = T_c cos θ − (ε_0 − ε_c), instead of T_c, which is
    dominated by the free fall from ε_0 = 10; Table 6 uses ΔT likewise. Fig. 10(b) uses κ/(1+κ) on the x axis.
  - Fig. 8 gained panels (c–e): χ at ε = 0.05 on the (α, σ) plane for the bubble, the drop and the slip solid
    (the planned regime map of the rolling direction).
  - Fig. 9(a) shows the remaining lateral travel x_c − x (log axes), so that the bending near the bed is visible.
  - New Sec. 5.4 with Fig. 13 (effective depth of the bed, creative angle 3) and Fig. 14 (dissipation budget and
    small-slip identity, creative angles 1–2); new Sec. 5.5 (range of validity).
  - New result not in the outline: the stress-jump problem is well posed only for σ > −1/η (pole of the toroidal
    reflection factor); near the bound f_t is non-monotonic and the rotation reverses.
  - The planned "permeability-controlled vs mobility-controlled" regimes of the map were not borne out; instead the
    delay separates into a drop factor and a bed factor (within 6 %) and is linear in κ/(1+κ) (within 2 %).

## 1st-draft structure (2026-12-08)
1 Introduction (guide points) · 2 Problem formulation · 3 Method of solution · 4 Validation and accuracy (4.1 exact
limits, 4.2 comparison with Faltas et al., 4.3 convergence) · 5 Resistance near the porous bed (5.1 permeability,
viscosity, slip; 5.2 stress jump and its bound; 5.3 effective depth and dissipation) · 6 Oblique descent (6.1 rotation,
6.2 paths and landing angle, 6.3 delay and separability + range of validity) · 7 Conclusion · App. A Fourier
reflection and bipolar harmonics · App. B Reciprocity, power balance, slip estimate.
