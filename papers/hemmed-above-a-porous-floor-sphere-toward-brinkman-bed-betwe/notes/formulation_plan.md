# Formulation plan — the research-guide configuration (2026-12-09)

Configuration C of the guide: a rigid no-slip sphere translates normal to a stress-jump Brinkman floor, off-centre
between two rigid side walls (d1 ≠ d2). Prescribed translation, drag F_z reported (F_x, T_y come out of the same
solution at no cost and can be listed or left out). Scales: length a, velocity U, stress μU/a.

## 1. Geometry and parameters
- Sphere r = |x| = 1 at the origin, velocity e_z (toward the floor when U < 0).
- Clear fluid Ω1: z > −h, −h1 < x < h2 (all y). Brinkman bed Ω2: z < −h.
- Side walls x = −h1 and x = h2 for z > −h.
- Parameters: h = z0/a (floor distance; gap δ = h − 1), h1 = d1/a, h2 = d2/a, α = a/√k, γ = μe/μ, ε (porosity),
  β (stress-jump coefficient). Derived Brinkman screening λ_B = α/√γ.

## 2. Governing equations
  Ω1:  ∇²v¹ = ∇p¹,  ∇·v¹ = 0
  Ω2:  γ∇²v² − α²v² = ∇p²,  ∇·v² = 0
Floor z = −h (Ochoa-Tapia–Whitaker, written as in the authors' 2021 EJMB/F paper; check the exact form there):
  v¹ = v²  (3 conditions)
  −p¹ + 2∂_z v¹_z = −p² + 2(γ/ε)∂_z v²_z           (normal stress; confirm the γ/ε factor against 2021)
  (γ/ε)∂_z v²_t − ∂_z v¹_t = βα v_t,  t = x, y       (stress jump; with ∂_t v_z terms if the 2021 form keeps them)
Sphere: v¹ = e_z on r = 1. Far field: v → 0.

## 3. Wall–bed junction (three models; choose one)
- (W-a) Thick walls resting on the bed ("walls stop at the floor", the author's choice, made consistent): the channel
  walls are solid blocks occupying x < −h1 and x > h2 above the floor; the bed continues under them and is sealed there.
  Conditions: v¹ = 0 on the wall faces; v² = 0 on the floor strips z = −h, x < −h1 and x > h2. Application:
  microchannel bonded on a porous substrate (membrane, hydrogel, packed bed). Sources may sit inside the wall solids.
- (W-b) Walls continue into the bed (slot through a packed bed / fracture with a settled pack): v¹ = 0 on the walls
  above the floor and v² = 0 below it. Needs sources also behind the walls below the floor.
- (W-c) Thin plates standing on an unbounded bed with fluid on both sides: forces must lie ON the wall planes
  (single layer). Weakest application; not recommended.
Recommended: (W-a), as it keeps "walls stop at the floor" and is physically clean.

## 4. Representation of the solution
  v¹ = v_s + v_R[v_s] + Σ_k G(x, x_k)·f_k,        v² = v_T[v_s] + Σ_k G_T(x, x_k)·f_k
- v_s: Lamb's general solution about the sphere centre, n = 1..N, m = 0..n,
  v_s = Σ_n [ ∇×(x χ_{−n−1}) + ∇Φ_{−n−1} − (n−2)/(2n(2n−1)) r²∇p_{−n−1} + (n+1)/(n(2n−1)) x p_{−n−1} ],
  with p, Φ, χ decaying solid harmonics r^{−n−1}P_n^m(cos θ){cos mφ, sin mφ}.
- v_R, v_T: exact reflected (Ω1) and transmitted (Ω2) fields of every Lamb mode at the floor (Section 5).
- G = Stokeslet + its floor reflection, G_T = its transmission: the Green's function of the Stokes–Brinkman pair of
  half-spaces. f_k: unknown point forces at x_k inside the wall solids, on an L-shaped surface offset by s from the
  wall faces and from the sealed floor strips (W-a). Every term satisfies the floor conditions exactly.

## 5. The floor operator (the key derivation)
Fourier transform in (x, y): wave vector k = κ(cos φ_k, sin φ_k), ζ = z + h.
- Clear-fluid reflected field (decays upward), Papkovich–Neuber form with three harmonics ~ e^{ik·x − κζ}:
  v_R = ∇(ζψ + φ0) − 2ψ e_z + ∇×(ω e_z),  p_R = 2∂_z ψ.
- Brinkman transmitted field (decays downward):
  v_T = ∇Π + ∇×∇×(g e_z) + ∇×(q e_z),  p_T = −α²Π,
  Π ~ e^{ik·x + κζ} (Darcy-pressure part), g, q ~ e^{ik·x + λζ}, λ = √(κ² + α²/γ).
- Split the tangential velocity into its poloidal (along k̂) and toroidal (along e_z × k̂) parts. The six floor
  conditions decouple into a 2×2 toroidal system (ω, q) and a 4×4 poloidal system (ψ, φ0, Π, g). Their solutions are
  reflection and transmission coefficients R_ij(κ; α, γ, ε, β), T_ij(κ; ...) in closed form, depending on κ only.
- Incident fields in Fourier form: every decaying solid harmonic follows from Hobson's theorem,
  r^{−n−1}P_n^m(cos θ)e^{imφ} = c_nm (∂_x + i∂_y)^m ∂_z^{n−m}(1/r),
  together with 1/r = (1/2π)∫ e^{ik·x} e^{−κ|z|}/κ d²k. Below the sphere (z < 0) the operators become
  ∂_x + i∂_y → iκe^{iφ_k} and ∂_z → κ. So mode (n, m) has spectrum ∝ κ^{n−1} e^{imφ_k} e^{κz}. The constants c_nm and
  the sign convention of P_n^m are fixed in code and tested numerically.
- The φ_k integral is done analytically (Jacobi–Anger), so each image reduces to one-dimensional Hankel integrals
  ∫_0^∞ κ^j R(κ) e^{−κ(2h + z)} J_{m+l}(κρ) dκ, l ∈ {−1, 0, 1}. For m = 0 this must reproduce the 2021 axisymmetric
  solution (first test). Large κ: R(κ) tends to a constant, and the integrals converge through e^{−κ(2h+z)} (field
  points above the floor).
- Point force at x_k: the same coefficients applied to the Stokeslet spectrum give G and G_T as Hankel integrals of
  orders 0, 1, 2 in cylindrical coordinates about the vertical line through x_k. Tabulate them in
  (ρ, z + h, z_k + h) and interpolate, or integrate adaptively; this is where the computing time goes.

## 6. Collocation and force
- Symmetry about y = 0: v_x, v_z even and v_y odd in y. Keep cos mφ for p and Φ and sin mφ for χ (φ measured from the
  x axis), and pair the forces at ±y_k with (f_x, −f_y, f_z). Only y ≥ 0 is collocated. No x symmetry, since d1 ≠ d2.
- Points: on the sphere (half sphere y ≥ 0, clustered toward the floor and the nearer wall); on the wall faces
  (patch −h < z < Z, |y| < Y with Z, Y ≈ 8–12 × max(h, h1, h2), clustered near the sphere's footprint and the wall–floor
  junction); and on the sealed strips (W-a), within a few × max(h1, h2) of the walls.
- Unknowns: about 3(N+1)²/2 Lamb coefficients (N ≈ 12–20: 250–650) plus 3M forces (M ≈ 400–800 per wall).
  Overdetermined least squares with column scaling and SVD (truncated if needed).
- Force: F = −4π∇(r³p_{−2}) → F_z = −4π × (coefficient of p_{−2}, m = 0). Report K = F_z/(6πμaU).
  F_x comes from p_{−2} (m = 1, cos φ) and T_y from χ_{−2}, free of charge.

## 7. Verification ladder (tests written before results)
1. Floor operator: reflected + transmitted fields satisfy all six floor conditions to machine precision at random
   points, for random κ and every (n, m) up to N.
2. m = 0, no walls: 2021 EJMB/F normal drag. m = 1, no walls: the parallel-mode resistance of the skewed-descent project
   (independent bipolar values) as a check of the non-axisymmetric images.
3. α → ∞ (impermeable floor): Brenner (1961) normal drag.
4. Floor far away: one wall → Goldman–Cox–Brenner (1967) parallel translation; two walls → Ganatos–Pfeffer–Weinbaum
   (1980), Bhattacharya et al. (2005).
5. Rigid floor plus walls (k → 0): the rigid channel. Check against boundary-integral or published data if any.
6. Convergence in N, M, patch size, offset s and strip width. Report condition numbers and the wall residual between
   collocation points.
7. Junction regularity: local analysis of a no-slip wall meeting a sealed/stress-jump floor, plus a numerical check
   that the wall residual stays small near the junction.

## 8. Analytical companions (closed form)
- Far field (a ≪ h, h1, h2): K ≈ 1 + c_f(α, γ, ε, β)/h + c_w(1/h1 + 1/h2) + O(a²), c_w = 9/16 (Faxén, parallel
  translation). c_f comes from the normal point-force reflection R(κ) as a one-dimensional integral, closed form at
  α → 0 and α → ∞.
- Near contact (δ → 0): lubrication on a stress-jump Brinkman bed; the walls enter at higher order.

## 9. Open decisions for the author
(a) Wall model W-a / W-b. (b) Report F_x and T_y as well, or F_z only. (c) Off-centre range: h1, h2 sweeps, or one
fixed asymmetry ratio d1/d2. (d) Optional force-free variant (thermophoresis) on top of the same machinery: it needs
the analogous Laplace problem with the same floor and wall operators.
