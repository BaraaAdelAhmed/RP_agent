# Figure review (docs/paper-standards.md §3)

Defaults: Kn = 0.05, C_t = 2.18, C_m = 1.14, C_s = 1.17, C_h = 3 (or 0 for comparison). σ(k*) from Eq. (sigma):
σ(0.1) = −0.429, σ(1) = −0.034, σ(10) = 0.558, σ(30) = 0.668 (C_t* = 0.109).

## Fig. 1 schematic
Expected content: two spheres, radii, d, axes, gradient arrow, U_i, Ω_i, frames; no BCs, no equations.

## Fig. 2 identical spheres (fig_identical.pdf) — expectations written before plotting
1. s → 0: U/U0 → 1, Ω → 0.
2. Far field: U/U0 = 1 − (σ + 1/2)(s/2)^3; independent of C_h (solid = dashed for s ≲ 0.6).
   Predicted far-field slope at s = 0.5: k*=0.1: −0.009·(s/2)^3·8...; ordering of the reduction:
   k*=30 > 10 > 1 > 0.1 (σ + 1/2 = 1.17, 1.06, 0.47, 0.07).
3. U ≤ U0 for all k* here (σ > −1/2 for all k* > 0): neighbour always slows the pair in the far field.
4. Near contact: finite limits (no lubrication singularity for co-moving side-by-side spheres: Jeffrey & Onishi
   F1t(U2/U1 = 1) stays finite); C_h curves may separate from C_h = 0 curves.
5. Ω_1 = −Ω_2 (mirror symmetry), Ω ∝ d^-7 → very flat until s ≳ 0.6, then grows.

## Fig. 3 size ratio (fig_size.pdf) — expectations
1. s → 0: both → 1.
2. Far field: U_1/U_1^(0) = 1 − (a2/d)^3 [σ_2 + ½ U_2^(0)/U_1^(0)]; the small sphere feels the large one more
   strongly at the same s (a_j/d larger), so U_2/U_2^(0) for λ = 0.25 deviates most; the large sphere barely
   notices a small neighbour.
3. σ_j depends on a_j through C_tj* = C_t ℓ/a_j, so U_j^(0) differs from U_i^(0) even for the same material; ratio
   U_2^(0)/U_1^(0) ≠ 1 → weak C_h dependence even in the far field for λ ≠ 1.

## Fig. 4 conductivity contrast (fig_contrast.pdf) — expectations written before plotting
k1* = 1 (U^(0) > 0); k2* = 1, 10, 100, 1000, equal radii.
1. With C_h = 3: U_2^(0) < 0 for k2* = 100 and 1000 (reversal at k* ≈ 54 for Kn = 0.05): the two spheres move in
   opposite directions at every separation; with C_h = 0 both move towards the cold side.
2. Far field: U_1 = U_1^(0)[1 − σ_2 (a/d)^3] − ½ U_2^(0) (a/d)^3. When U_2^(0) < 0, the backflow of sphere 2 pushes
   sphere 1 forward (raises U_1) while the conducting neighbour's dipole lowers the gradient (σ_2 ≈ 0.7): competing.
3. (U_1 − U_2)/d is the rate of rotation of the line of centres; positive and larger with C_h for k2* ≥ 100.

## Fig. 7 far field (fig_farfield.pdf) — expectations
1. |U/U0 − 1| ∝ d^-3 with the coefficient of Eq. (farfield); the difference between collocation and Eq.
   (farfield) ∝ d^-6.
2. |Ω| ∝ d^-7.

## Verdicts (after plotting)
- Fig. 2 identical: all five expectations met. U/U0 → 1, ordering k*=30 > 10 > 1 > 0.1 of the reduction, C_h curves
  coincide for s ≲ 0.6 and separate near contact (k*=10: 0.928 vs 0.916 at s = 0.95; k*=30: 0.925 vs 0.890),
  shallow minimum near s ≈ 0.93–0.96 followed by a rise to contact. The rise persists from N = 40 to 120 (Table
  convergence, 6 digits) and has a mechanism: the co-moving side-by-side pair has a finite, decreasing drag near
  contact (Jeffrey & Onishi F1t(U2/U1=1) decreases to 0.725), while the thermal driving saturates. Ω_1 = −Ω_2 checked
  numerically to 1e-13. **Valid.**
- Fig. 3 size: expectations met; λ = 4 (small sphere 1 next to a large sphere) shows the strongest reduction and the
  largest C_h effect (0.237 vs 0.369 at s = 0.995) because the backflow term ½U_2^(0)/U_1^(0) is large and C_h lowers
  U_1^(0) more than U_2^(0) (sphere 1 has the larger reduced slip lengths). λ = 0.25 and λ = 4 are not mirror cases
  since Kn = ℓ/a1. **Valid.**
- Fig. 4 contrast: expectation 1 met (k2* = 100, 1000 move to the hot side with C_h = 3 at all s); 2: U_1 almost
  unchanged by the neighbour (competing dipole and backflow); 3: (U_1 − U_2)/d grows linearly with s, larger with C_h.
  **Valid** (presentation fixed: U_1 and U_2 now in separate panels).
- Fig. 7 far field: collocation and Eq. (farfield) overlap for d ≳ 4; their difference follows d^-6; |Ω| ∝ d^-7 for
  both pairs. **Valid** (tick labels fixed).

## Fig. 5 surface slip (fig_slip.pdf) — expectations written before plotting
k* = 10, C_h = 3, θ-amplitude of the cos φ part along sphere 1. Isolated sphere (dotted): creep = −C_s(1−σ) cos θ
= −0.517 cos θ; thermal-stress slip = +3 C_m* C_h σ cos θ = +0.286 cos θ (opposes creep because σ > 0); frictional
slip = 3 C_m* U cos θ-type (small, ∝ C_m* U0 ≈ 0.02). Pair at s = 0.95 (solid): deviations concentrated near the
gap (θ1 → 0) and larger in relative terms for the stress slip than for the creep (curvature more sensitive to the
neighbour than the gradient).

## Fig. 6 rigid doublet (fig_doublet.pdf) — expectations
k1* = 10, k2* = 10, 100, 1000, s = 0.99, U_d = velocity of the centre of sphere 1.
1. λ → 0: U_d → U^(0)(k*=10) (0.138 with C_h = 3, 0.310 with C_h = 0); Ω_d → 0.
2. λ = 1, k2* = 10: identical, Ω_d = 0 exactly (mirror symmetry).
3. C_h = 3, k2* ≥ 100: sphere 2 pushes backwards → Ω_d < 0 (U_2 < U_1, Ω_d d = U_2 − U_1 for the rigid body);
   U_d decreases with λ as the backward-driven sphere grows.
4. C_h = 0: all thermophoretic forces forward; Ω_d of either sign but small.

## Verdicts (continued)
- Fig. 5 slip: isolated-sphere curves match the closed forms (creep −0.517 cos θ, stress +0.286 cos θ at θ = 0 and
  π); in the pair the gap-side creep drops to −0.26 (50 %) and the stress slip to 0.05 (80 %), with a local
  overshoot of the stress slip at θ1 ≈ 35°. Expectation met; this is the mechanism of the near-field C_h effect.
  **Valid.**
- Fig. 6 doublet: expectations 1–4 met (λ → 0 limits 0.14 / 0.31; Ω_d = 0 at λ = 1, k2* = 10 to round-off;
  Ω_d < 0 and |Ω_d| larger with C_h for k2* ≥ 100). The positive Ω_d at λ ≲ 0.25 with C_h = 3 is real within the
  model (the small sphere has a larger U^(0) because ℓ/a2 is large) but lies where ℓ/a2 > 0.2, outside the
  slip-flow range: the plot now starts at λ = 0.25 and shades λ < 0.5 (ℓ/a2 > 0.1). **Valid after fix
  (plot range).**

## Fig. map (fig_map.pdf) — expectations written before plotting
(a) U^(0)(C_h=3)/U^(0)(C_h=0) over (k*, Kn): = 1 + C_m* C_h (1 + C_t* k* − k*)/(C_s(1 + C_t* k*)); > 1 for small k*
(poor conductors are sped up), < 1 for large k*, zero contour (reversal) only where C_m* C_h (1 − C_t*) > C_s C_t*,
i.e. a band of intermediate Kn (≈ 0.01–0.15 for C_h = 3); this is a closed form, so the map is a check of the plot.
(b) Δ_h = part of the C_h = 3 interaction at s = 0.95 not proportional to U^(0), in units of the C_h = 0 isolated
velocity: zero as k* → 0 (σ → −½, little curvature from the neighbour?) and growing with k* and Kn (C_m* larger);
sign negative (extra slowing) by Fig. 2 (k* = 10: −0.012 × U03/U00 ≈ −0.5 %); finite across the reversal line
(no division by U^(0)(C_h = 3)).

## Fig. fields (fig_fields.pdf) — expectations
Lab-frame streamlines in the plane y = 0 and isotherms of T (including −E∞x, so straight horizontal lines far
away). (a, b) identical k* = 10: isotherms pulled into the spheres (conductors), flow symmetric about z = d/2,
fluid pushed ahead of each sphere and returning around it (source-dipole pattern). (c) k1* = 1, k2* = 1000 with
C_h = 3: sphere 2 moves towards −x, its local flow reversed; isotherms strongly bent into sphere 2. (d) λ = 0.5.
- Fig. map: (a) matches the closed form: ratio 1 + 2.9 Kn at k* → 0 (1.58 at Kn = 0.2), ratio = 1 at
  k* = 1/(1 − C_t*), reversal contour only for Kn ≲ 0.115 (expected band). Fixed: colour scale centred at 1 (values
  above 1.2 had saturated to white). (b) Δ_h ∈ [−1.06 %, +0.12 %]; expectation partly wrong: the minimum is at small
  Kn (0.01) and k* ≈ 50, not at large Kn. Investigated: creep ∝ (1 − σ) → 0 for good conductors at small Kn while
  the stress slip ∝ σ remains, so near the reversal line the near-field redistribution (Fig. slip) dominates —
  mechanism stated; persists at N = 80 (s = 0.95 converged to 6 digits, Table convergence). Colour scale now centred
  at 0. **Valid after fix (presentation).**
- Fig. fields: signs of the temperature disturbance correct (σ < 0 for k* = 0.1: cooler at +x; σ > 0 for k* = 10:
  warmer at +x; k* = 1 sphere almost no disturbance); dipole flow pattern; reversed flow around the hot-side-moving
  sphere in (c). Changed panel (a) from a duplicate C_h = 0 case (temperature identical to (b)) to k* = 0.1, and
  added the temperature disturbance as colour because grey isotherms were hidden. **Valid after fix.**

## 1st-draft pass — new figures
### Fig. C_h sweep (fig_ch.pdf) — expectations written before plotting
C_t* = 0.109, C_m* = 0.057, s = 0.95, identical spheres k* = 0, 1, 10, 100 and a dissimilar pair k1* = 1, k2* = 100,
1000. (a) U and U^(0) linear in C_h (U^(0) ∝ N, Eq. U0N, linear in C_h): slope +C_m*(1 + C_t*k*) > 0 for k* = 0,
≈ 0 near k* = 1/(1 − C_t*) ≈ 1.12 (k* = 1: small positive slope), negative for k* = 10, 100; U^(0)(k* = 100) crosses zero at
C_h/C_s = C_t*(1 + ... ) — closed form: C_s(1 + C_t*k*) + C_m*C_h(1 + C_t*k* − k*) = 0 → C_h ≈ 1.17·11.9/(0.057·88.1) ≈ 2.77,
C_h/C_s ≈ 2.37. The pair velocity is linear in C_h too (problem linear in the coefficients' contributions). (b)
U/U^(0): k* = 0 exactly 1 (non-interaction theorem); others decrease with C_h near contact. (c) U_2 (k2* = 100)
changes sign near C_h/C_s ≈ 2.4 (slightly shifted by interaction); k2* = 1000 earlier (closed form: C_h/C_s ≈ 2.1);
U_1 ≈ U_1^(0) almost independent of C_h? No — U_1^(0) depends on C_h through k1* = 1: slope C_m*(1 + C_t* − 1) small.

### Fig. C_m* sweep (fig_cm.pdf) — expectations written before plotting
C_t* = 0.109 fixed, s = 0.95, k* = 0, 1, 10; C_hs = 0, 1, 2.56. (a) U^(0) = 2[C_s(1 + C_t*k*) + C_m*C_h(...)]/
[(1 + 2C_m*)(2 + k* + 2C_t*k*)]: for C_h = 0, decreasing as 1/(1 + 2C_m*) (halved at C_m* = 0.5, −37 % at 0.3); with C_h
the numerator grows linearly in C_m* (k* = 0, 1: weaker decrease or slight increase; k* = 10: stronger decrease, sign
change possible for C_hs = 2.56 when C_m*·C_h·(1 + C_t*k* − k*) < −C_s(1 + C_t*k*), i.e. C_m* > 1.17·2.09/(3·7.91) ≈ 0.10).
(b) U/U^(0): k* = 0 exactly 1 for every C_m* and C_h (non-interaction theorem); others weakly dependent on C_m*,
with divergence where U^(0) crosses zero (k* = 10, C_hs = 2.56). (c) Ω: zero for k* = 0; decreasing magnitude with
C_m* (slip reduces the viscous coupling that transmits torque).
Verdict fig_cm: (a) matches the closed form (k* = 10 reversal at C_m* ≈ 0.10 for C_hs = 2.56 and 0.264 for C_hs = 1;
k* = 0 with C_hs = 2.56 increases with C_m*, as C_m*C_h(1 + 0) > 0 outweighs 1/(1 + 2C_m*)). (b) originally plotted
U/U^(0), which diverged at the reversal points (normalization artefact) → replaced by the interaction velocity
U − U^(0), finite everywhere; k* = 0 identically zero (theorem). (c) Ω decreases with C_m* and changes sign for
k* = 10 with C_h (stress slip dominating the near-gap redistribution). **Valid after fix (panel b quantity).**

### Fig. C_t* sweep (fig_ct.pdf) — expectations written before plotting
C_m* = 0.057 fixed. U^(0) ∝ [C_s(1 + C_t*k*) + C_m*C_h(1 + C_t*k* − k*)]/(2 + k* + 2C_t*k*): k* = 0 independent of
C_t* (insulator: jump irrelevant); for k* = 1, 10 the jump makes the particle effectively less conducting → U^(0)
increases towards the insulating value as C_t* grows (C_h = 0); the jump also weakens σ (σ = (k*(1 − C_t*) − 1)/...)
so the interaction (U − U^(0)) shrinks in magnitude with C_t* for conductors; k* = 0 again exactly no interaction.
Verdict fig_ct: k* = 0 independent of C_t* (no heat crosses an insulating surface) ✓; U increases with C_t* for
k* = 1, 10 ✓. Expectation "interaction shrinks" holds relative to U^(0) (−10 % → −5.3 % for k* = 10) but not in
absolute value, because U^(0) grows ×3.4 while σ falls 0.75 → 0.18 — explained, not an artefact. Panel (b) redrawn as
U − U^(0) (the first rendering still had U/U^(0) with a divergence at the reversal, C_t* ≈ 0.03). **Valid after fix.**
Verdict fig_ch: expectations met (reversal of identical k* = 100 at C_hs = 2.33 vs closed-form 2.37 for the isolated
sphere; dissimilar pair reverses earlier, 2.13 and 1.93, by the neighbour's backflow; k* = 0 ratio exactly 1).
Panel (b) curve k* = 100 removed (divergent normalization). **Valid after fix.**
Schematic: redrawn (author request): shaded spheres, hot-to-cold colour field with undisturbed isotherms, gas
molecules; geometry, U_i, Ω_i, a_i, k_i, d, axes, forcing; no boundary conditions or equations (§5). **Valid.**

## 2nd-draft figures
### Fig. convergence (fig_convergence.pdf)
Expected: exponential decay of the truncation error with N, slower as s → 1; temperature (S_11) faster than the flow;
rotation (near-contact quantity) slower than translation. Observed: all three; rates 0.46/0.18/0.086 per term
(s = 0.9/0.99/0.999); at s = 0.999 a floor near 1e-6 (U) and 1e-5 (Ω) set by the N = 170 reference. **Valid.**
### Fig. map (a) regime map (fig_map.pdf)
Expected: four quadrants separated near the isolated reversal k* = 54; the boundary of a conductor shifted
downwards next to a poor conductor (backflow of the cold-ward neighbour pushes it hot-ward), essentially unshifted
next to a conductor. Observed: boundary at k2* = 31.7 (k1* = 0.1), 42.1 (4.6), 52.4 (32), 56.0 (≥ 1470); symmetric
under k1* ↔ k2*. **Valid.** Replaces the former closed-form panel (a) (isolated-sphere ratio, now described in words).
