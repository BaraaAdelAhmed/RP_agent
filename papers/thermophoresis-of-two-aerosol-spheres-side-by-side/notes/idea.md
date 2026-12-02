# Stage 1 — Idea (from the author's drafts, 2026-12-02)

## Inputs read
- `inputs/thermal_side_by_side.docx` — geometry, Laplace problems inside/outside, temperature-jump and flux BCs,
  multipole series in two spherical frames, collocation equations for S_1m, S_2m, R_1m, R_2m, frame-transformation
  derivatives (∂r2/∂r1, ∂θ2/∂r1, ...).
- `inputs/hydro_side_by_side.docx` — Stokes problem in the O'Neill et al. (1986) ψ/χ (here Ψ/Φ) representation,
  Keh-type slip-flow BC at each surface (thermal creep C_s, frictional slip C_m ℓ, thermal-stress slip C_h),
  projection of particle-2 stresses onto frame 1 (and vice versa), the six collocation conditions No 1–6.
- `inputs/Hydrodynamic_equations.docx` — velocity components and stresses Π_rr, Π_rθ, Π_rφ from the series
  Ψ = Σ(A_n r^{-n} + B_n r^{-n+2}) sinθ P_n^1, Φ = Σ C_n r^{-n} sinθ P_n^1.
- `inputs/Required_temperature.docx` — the temperature derivatives needed in No 2, 3, 5, 6 (first and mixed
  second derivatives across frames).
- `inputs/saad2016_two_slip_spheres_side_by_side.pdf` — Saad, Fluid Dyn. Res. 48 (2016) 015502: two slip spheres
  moving side by side (non-axisymmetric), boundary collocation; the hydrodynamic template of this work.

## The idea in one sentence (draft)
The quasi-steady thermophoretic translation and rotation of two unequal aerosol spheres of different thermal
conductivities, placed side by side with the imposed temperature gradient perpendicular to their line of centres,
are computed in the slip-flow regime (temperature jump, thermal creep, frictional slip, thermal-stress slip) by a
two-frame multipole boundary-collocation method, giving the interaction-corrected velocities U_i and angular
velocities Ω_i for all separations down to near contact.

## Problem as drafted
- Two spheres radii a1, a2, centres distance d on the z-axis; far-field T∞ = T0 − E∞ x (gradient ⟂ line of centres).
- Thermal: ∇²T_i = 0 inside, ∇²T = 0 outside; T_i − T = C_ti ℓ ∂T/∂r_i, k_i ∂T_i/∂r_i = k ∂T/∂r_i on r_i = a_i.
  Everything varies as cos φ, so the problem reduces to (r_i, θ_i) with P_m^1.
- Flow: Stokes, velocity in the cos φ / sin φ representation (two scalar functions per sphere), slip-flow BC
  u = U_i e_x + Ω_i e_y × r + (C_s μ/ρT0)(I−e_r e_r)·∇T + (C_m ℓ/μ)(I−e_r e_r)·(e_r·Π) − (C_m ℓ C_h μ/ρT0)(I−e_r e_r)·(e_r·∇∇T).
- Unknowns U_i, Ω_i follow from force-free and torque-free conditions on each sphere.

## Checks already done on the drafts (to fix during writing)
1. **Tangential stress projection (hydro draft p. 6, last line).** The φ-component is written
   Π^{(1)}_{r1φ} + Π^{(2)}_{r2φ}(cos τ − sin τ). From e_r1 = cos τ e_r2 − sin τ e_θ2 it must be
   Π^{(1)}_{r1φ} + Π^{(2)}_{r2φ} cos τ − Π^{(2)}_{θ2φ} sin τ. Condition No 3 already has the correct form, so only the
   intermediate line is wrong. The θ-component ½ sin 2τ (Π_rr − Π_θθ) + cos 2τ Π_rθ was re-derived and is correct,
   as are No 5 and No 6 (with Π^{(1)}_{θ1φ}, as marked in red).
2. **No 3 typo:** "U e_φ" should be "U_1" in −(U_1 + a1 Ω1 cos θ) sin φ (marked in red by the author).
3. **Series start index:** all thermal sums start at m = 0, but P_0^1 ≡ 0; they should start at m = 1
   (similarly n = 1 for the flow).
4. **e_r·∇∇T tangential part** e_θ ∂_r(r^{-1}∂_θ T) + e_φ ∂_r((r sin θ)^{-1}∂_φ T) — verified correct.
5. Far-field term: −E∞ x = −E∞ r1 sin θ1 cos φ = −E∞ r2 sin θ2 cos φ, exact in both frames because the gradient is
   perpendicular to the line of centres (the draft's remark is right and worth stating as a justification).
6. Missing so far: the force and torque on each sphere in terms of the leading multipole coefficients, and the
   force-free / torque-free system that closes the problem for U_i, Ω_i; the single-sphere limit (Brock / Talbot
   et al. form) as the validation check; and the d → ∞ and a2 → 0 limits.
7. Notation to unify: ρ vs ρ_A, μ vs μ̃, C*_m defined, Ψ/Φ (drafts) vs ψ/χ (Saad 2016).

## Open questions for the author
See the chat message of 2026-12-02 (target venue, whether code exists, scope: perpendicular only vs arbitrary
orientation, inclusion of the thermal-stress slip term, parameters of interest).

## Author's answers (2026-12-02)
- Target journal: **Physics of Fluids** (AIP).
- No collocation code exists yet: write it in Python, validate it against the no-slip and single-sphere limits.
- Scope: **gradient perpendicular to the line of centres only** (no axisymmetric part in this paper).
- **Keep the thermal-stress slip term C_h.**
- Cover all parameters thoroughly: k_i/k, size ratio a2/a1, Knudsen number ℓ/a, separation, identical vs
  dissimilar particles, and the slip/jump coefficients C_t, C_m, C_s, C_h.
