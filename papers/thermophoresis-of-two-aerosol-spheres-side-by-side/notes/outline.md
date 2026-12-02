# Outline — Physics of Fluids (REVTeX 4.2, aip, reprint/two-column)

## Approved 2026-12-02 (title 1) with the author's request to merge subsections. Final section plan:
- II. Problem formulation — A. Configuration, assumptions and governing equations (old II A–D);
  B. Closure conditions, symmetry and the isolated sphere (old II E–H).
- III. Analysis — A. Multipole representation and boundary collocation (old III A–B);
  B. Forces, particle velocities and the far-field interaction (old III C–F).
- IV. Results and discussion — A. Parameters, convergence and validation (old IV A–B);
  B. Freely suspended pairs (old IV C–D, H); C. Thermal-stress slip, far-field laws and the rigid doublet
  (old IV E–G, I).
- Appendices A (isolated sphere), B (basis fields, frame relations, collocation system), C (far-field derivation).
The detailed bullets below remain the content plan; only the subsection boundaries changed.

Working title (recommended): *Thermophoresis of two dissimilar aerosol spheres side by side with thermal-stress
slip* (alternatives in `title_options.md`).

Symbols follow the author's drafts: radii a_1, a_2; centre distance d along z; far field T_∞ = T_0 − E_∞ x; frames
(r_i, θ_i, φ); ζ_i = cos θ_i; τ = θ_2 − θ_1; velocity representation u = ∇×∇×[(cos φ/sin θ) Ψ e_r] +
∇×[(sin φ/sin θ) Φ e_r]; slip coefficients C_t (jump), C_m (frictional), C_s (thermal creep), C_h (thermal stress);
k, k_1, k_2 conductivities; ℓ mean free path; U_i, Ω_i particle velocities.

---

## Abstract (guide bullets + commented draft paragraph)
- Context: thermophoresis in the slip-flow regime; particle pairs in aerosols and agglomerates.
- Gap: two-particle analyses (Keh & Chen 1995, 1996) leave out the thermal-stress slip, which is known to change
  single-particle thermophoresis (Chang & Keh 2012).
- What we do: exact two-frame multipole collocation solution, two dissimilar spheres side by side, gradient normal to
  the line of centres; free pair and rigid doublet.
- Key results: interaction laws for U_i, Ω_i; where C_h amplifies or reverses the interaction; far-field closed form;
  doublet mobility. (Numbers filled in after the computations.)
- Implication: aggregation and deposition modelling of aerosol pairs and agglomerates.

## I. Introduction (guide points only — the author writes the prose)
- A. Thermophoresis in the slip-flow regime: Brock 1962, Talbot et al. 1980, Young 2011; the four surface effects;
  the thermal-stress slip of Sone 1972, and its single-particle effect (Li et al. 2010, Chang & Keh 2012, Li & Keh
  2017).
- B. Interactions between thermophoretic particles: Chen & Keh 1995 (exact, axisymmetric), Keh & Chen 1995
  (reflections), Chen & Keh 1996 (chains), Keh & Chen 1996 (N-sphere collocation), Chen 2002 (constant
  temperatures), Onishi 1984 (kinetic theory), Chen & Keh 2026 (cell model with C_h).
- C. Two-sphere slip hydrodynamics and collocation: Saad 2016 (side by side), Saad 2012 (axisymmetric), boundary
  collocation lineage (Gluckman et al.; Ganatos et al.) — \TODO add those references in stage 4 if wanted.
- D. Gap and contributions: the four bullets of the novelty report.
- E. Organisation (one sentence, author's choice).

## II. Problem Formulation: Two Aerosol Spheres in a Transverse Temperature Gradient
- A. Configuration and coordinate systems
  - Two spheres, radii a_1, a_2, centres O_1, O_2 on the z axis at distance d; Cartesian, cylindrical and the two
    spherical frames; the relations r_1² = r_2² + d² + 2 r_2 d cos θ_2, etc. (Fig. 1 schematic). Unit-vector
    rotation e_r2 = cos τ e_r1 + sin τ e_θ1, e_θ2 = −sin τ e_r1 + cos τ e_θ1.
  - Imposed gradient −E_∞ e_x ⟂ line of centres; x = r_i sin θ_i cos φ in both frames (the exactness of this is
    stated with its reason).
- B. Assumptions, each justified in prose: small Péclet and Reynolds numbers (quasi-steady Laplace/Stokes); small
  Knudsen number ℓ/a_i ≲ 0.1–0.3 (slip-flow continuum); constant gas properties at T_0 (|E_∞| a ≪ T_0); neutrally
  buoyant or gravity separated out by linearity; no radiation or heat generation; identical gas, possibly
  different particle materials (k_i, C_ti, C_mi, C_si, C_hi per particle).
- C. Thermal problem: ∇²T_i = 0, ∇²T = 0; temperature jump T_i − T = C_ti ℓ ∂T/∂r_i; flux continuity
  k_i ∂T_i/∂r_i = k ∂T/∂r_i; regularity; far field. Dimensionless k_i* = k_i/k, C_ti* = C_ti ℓ/a_i.
- D. Hydrodynamic problem: Stokes equations; slip-flow condition with thermal creep, frictional slip and
  thermal-stress slip (Sone 1972; Chang & Keh 2012 form); u → 0 at infinity.
- E. Closure: (i) freely suspended pair — F_i = 0, T_i = 0 for each sphere; (ii) rigid doublet — U_i = U_d +
  Ω_d e_y × (r_Oi − r_c), Ω_1 = Ω_2 = Ω_d, total force and total torque about r_c zero.
- F. Symmetry reduction (stated with the reflections x → −x and y → −y and the linearity of every equation and BC):
  only x-translation and y-rotation occur; cos φ / sin φ dependence of every field.
- G. Dimensionless groups and the single-sphere reference velocity U_0 (Chang & Keh 2012 closed form, re-derived in
  Appendix A as the first check). Parameter list: d/(a_1+a_2), λ = a_2/a_1, k_1*, k_2*, Kn = ℓ/a_1, C_t, C_m, C_s,
  C_h.
- H. Why the problem is hard: two non-concentric frames, no separable coordinate system for the
  non-axisymmetric pair, second derivatives of T in the C_h term coupling the thermal and flow problems at the surface,
  slow convergence near contact.

## III. Analysis: Two-Frame Multipole Collocation Solution
- A. Temperature field
  - Interior series T_i = T_0 + E_∞ Σ_{m≥1} R_im r_i^m P_m^1(ζ_i) cos φ; exterior
    T = T_0 + E_∞ {−x + Σ_{m≥1} [S_1m r_1^{−m−1} P_m^1(ζ_1) + S_2m r_2^{−m−1} P_m^1(ζ_2)]} cos φ (completeness:
    regular/decaying solid harmonics of azimuthal order one).
  - Eliminate R_im analytically using the flux condition, giving one equation per collocation point for S_im
    (corrects the m = 0 start in the draft).
  - Cross-frame derivatives ∂r_2/∂r_1, ∂θ_2/∂r_1, … (Appendix B) for ∂T/∂r_i, the tangential gradient and
    ∂_r(r^{−1}∂_θ T), ∂_r((r sin θ)^{−1}∂_φ T) needed by the slip condition.
- B. Flow field
  - ψ/χ (Ψ/Φ) representation (O'Neill et al. 1986; Saad 2016): Ψ = Σ_n (A_in r_i^{−n} + B_in r_i^{−n+2}) sin θ_i
    P_n^1(ζ_i), Φ = Σ_n C_in r_i^{−n} sin θ_i P_n^1(ζ_i); velocity, pressure and stress components (Appendix C).
  - Transfer of particle-2 velocities and stresses to frame 1 (and vice versa): the τ rotations, with the corrected
    φ-stress projection Π_r2φ cos τ − Π_θ2φ sin τ.
  - The six collocation conditions (No 1–6 of the drafts) in final form.
- C. Hydrodynamic force and torque from the leading coefficients (F_ix ∝ B_i1, T_iy ∝ C_i1 — derived in Appendix C,
  checked against Stokes' law and the slip-sphere drag of Basset).
- D. Linear decomposition and the solution procedure: by linearity, the solution is the sum of a thermophoretic
  problem with fixed particles and four rigid-motion problems; force/torque balance gives a 4×4 system for
  U_1, U_2, Ω_1, Ω_2 (free pair) or a 2×2 system for U_d, Ω_d (doublet). Algorithm (algorithmic environment):
  choose N_c points per sphere (avoid θ = 0, π singular points), build matrix, solve, increase N until converged.
- E. Far-field asymptotics: method of reflections to O(d^{−3}) and O(d^{−4}) for U_i and Ω_i including the C_h
  term (derivation in Appendix D); interpretation as the neighbour's temperature dipole and Stokeslet/source
  disturbance.
- F. Limits and checks: d → ∞ (single sphere, Chang & Keh 2012); C_h = 0 (Keh & Chen 1995 reflection results for the
  perpendicular case); no thermal driving (Saad 2016 resistance values); λ → 0; identical spheres (Ω_1 = −Ω_2 from
  reflection in z = d/2).

## IV. Results and Discussion
- A. Setup: parameter table (booktabs) — gas/particle properties and coefficient values (C_t = 2.18, C_m = 1.14,
  C_s = 1.17, C_h ≈ 3 for full accommodation, with the sources stated; ranges of k*, Kn, λ, d). The baselines are
  the single sphere, the C_h = 0 model (Keh & Chen) and the reflection asymptotics, and the reason each is a fair
  comparison.
- B. Convergence and validation
  - Table 1: convergence of U_i/U_0 and Ω_i a_i/U_0 with N for several gaps (down to gap/a ≈ 0.01).
  - Table 2: comparison with Keh & Chen 1995 (C_h = 0, perpendicular), Saad 2016 (pure hydro), single sphere.
- C. Identical spheres side by side
  - Fig. 2: U/U_0 vs separation parameter s = (a_1+a_2)/d ∈ (0,1) for k* = 0.1, 1, 10, 100; solid C_h ≠ 0, dashed
    C_h = 0. Claim: sign and size of the interaction and how C_h changes it.
  - Fig. 3: rotation Ω a/U_0 vs s, same curves (Ω_1 = −Ω_2).
- D. Dissimilar spheres
  - Fig. 4: U_1/U_0^{(1)} and U_2/U_0^{(2)} vs s for λ = 0.25, 0.5, 2, 4 (panel a, b).
  - Fig. 5: conductivity contrast k_1* ≠ k_2*: relative velocity (U_1 − U_2)/U_0 (rate at which the pair line
    rotates) vs s.
- E. Role of the thermal-stress slip
  - Fig. 6: regime map in (k*, Kn) of the C_h-induced change of the interaction (ΔU/U_0 at fixed s), with the
    contour where the interaction reverses sign.
  - Fig. 7: surface distributions of the slip contributions (creep vs stress slip) around sphere 1 at a close
    separation — the mechanism.
- F. Far-field laws vs exact: Fig. 8 log–log |U/U_0 − 1| and |Ω| vs d/a, collocation vs O(d^{−3}) asymptote.
- G. Rigid doublet: Fig. 9 U_d/U_0 and Ω_d a/U_0 vs λ and k_2*/k_1* (touching and near-touching); comparison of the
  free-pair mean velocity with the doublet velocity.
- H. Field visualisation: Fig. 10 isotherms and streamlines in the plane y = 0 for a close pair (2–4 panels:
  identical/dissimilar, C_h = 0/≠ 0).
- I. Insights, limitations and sensitivity: Kn validity of the O(Kn²) C_h term (Young 2011); accommodation
  coefficients; nonzero Pe; neglect of gravity; extension to arbitrary orientation via the axisymmetric problem.

## V. Conclusion (guide bullets)
- Summary of contributions; key quantitative takeaways (filled after the results); limitations; future work
  (arbitrary orientation, photophoresis of pairs, N-particle agglomerates, walls).

## Appendices
- A. Single-sphere solution with thermal-stress slip (reference velocity U_0, re-derived).
- B. Geometric relations between the two frames and cross-frame derivatives.
- C. Velocity, pressure and stress components from Ψ, Φ; force and torque.
- D. Far-field reflection solution.
- E. Collocation matrix entries and convergence tables.

## Computation plan (Python, `figures/`)
- `tp_pair.py`: solver (thermal + hydro collocation, free pair and doublet), vectorised numpy; least-squares
  collocation with point clustering near the gap; double-check with sympy for the cross-frame derivatives.
- Validation runs first (single sphere vs closed form, C_h = 0 vs Keh & Chen 1995 asymptotics, pure hydro vs Saad
  2016 tables), then the parameter sweeps. All runs take minutes on a laptop; I will report run times.
