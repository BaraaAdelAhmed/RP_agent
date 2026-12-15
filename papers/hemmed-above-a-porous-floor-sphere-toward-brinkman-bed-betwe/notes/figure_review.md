# Figure review: what physics predicts, before looking at the results

Written 2026-12-10, before the production results were plotted. Each figure is checked against these expectations
afterwards; every disagreement is investigated in the computation, not explained away.

Defaults: alpha = 10, gamma = 1, beta = 0.5, k* = 10, k_b* = 2, C_t Kn = 0.1, C_m Kn = 0.05, C_s = 1.17,
C_s^b = 1.17, h1 = h2 = 2 (W = 4). U* = U / U0 > 0 means motion toward the bed (down the gradient, toward cold).

## Limits that every curve must respect
- delta -> infinity with walls: U* tends to the value for the slit alone (two conducting walls, no floor), which is
  below 1 (Keh & Chen 2003 report U* < 1 for conducting walls); without walls U* -> 1.
- Bed only, far field: U* - 1 = O(delta^-3) for the thermal part plus O(delta^-1) for the hydrodynamic part (the
  normal-motion Stokeslet reflection), so the approach to 1 is slow (1/delta).
- U* is linear in C_s^b and in C_s^w (superposition), exactly.
- Mirror symmetry x -> -x of the whole problem: U*(x_c) = U*(-x_c) in P4/P8.
- alpha -> infinity: the bed becomes impermeable (rigid floor with bed creep); alpha = 1000 must be close to it.

## P1 (permeability)
- Near contact, a more permeable bed (small alpha) lets the squeezed gas escape into the bed, reducing the
  lubrication resistance: U* should increase as alpha decreases at small delta. Far away, alpha matters little.
- U* decreases monotonically as delta decreases (bed proximity slows the particle), for every alpha.

## P2 (bed conductivity)
- The image temperature coefficient R_T = (1 - k_b*)/(1 + k_b*). A highly conducting bed (k_b* >> 1) flattens the
  temperature near its surface and draws heat flux, reducing the tangential gradient on the lower part of the sphere:
  U* lower. A poorly conducting bed (k_b* << 1) does the opposite: U* higher. Expect monotonic decrease of U* with
  k_b* at fixed small delta, curves merging at large delta.

## P3 (channel width)
- Narrower channels (smaller h) give lower U* at all delta (extra wall drag; walls at the far-field temperature
  also constrain the disturbance). As h -> infinity the curve tends to the bed-only curve.
- At large delta the walls dominate; near the bed the bed dominates.

## P4 (off-centre position)
- Symmetric in x_c. Moving toward a wall (gap -> 0.2) reduces U* (wall drag for motion parallel to the wall), more
  strongly for the narrower channel (W = 4).

## P5 (stress-jump coefficient beta)
- beta enters the tangential stress balance at the bed surface only; effect confined to small delta. Larger beta
  means more tangential resistance at the bed surface: lower U* at small delta (weak effect).

## P6 (particle conductivity)
- U0 decreases with k* (Brock factor); U* = U/U0 depends on k* through the near-field thermal interaction only. At
  large delta U* is nearly independent of k*.

## P7 (bed creep)
- Creep along the bed surface is driven by the tangential gradient of the particle's temperature disturbance. A
  conducting particle (k* = 10 > 1) pulls isotherms toward it, so creep along the bed surface toward the hot region,
  under the particle, pushes gas up under it: expect bed creep to oppose deposition (U_b > 0 in the sign convention
  of the code, U* decreasing with C_s^b), growing as delta -> 0.

## P8 (wall creep)
- Uniform creep up the walls (toward hot) with zero net flux gives a downward core flow: w = C_s^w (1 - 6 xi(1 - xi)),
  -0.5 C_s^w on the centre line far above the bed, turning near the bed. Expect wall creep to speed up deposition in
  the core and slow it (or reverse it) near the walls; the effect decays as delta -> 0 (the background flow vanishes
  on the bed surface, apart from slip and seepage).
- Magnitude: U0 = 0.30 for k* = 10, while the core background flow is O(0.5 C_s^w) = 0.6: wall creep can dominate
  the particle's own thermophoresis for conducting particles.

## Interim check of the production data (100/329 cases, 2026-12-10)

- Narrow channel h1 = h2 = 2, delta = 10: U* = 0.9670-0.9692 across alpha = 1-1000, while the bed alone changes U*
  by 1e-4 there. The spread (about 2e-3) is numerical: the error of the wall collocation far from the bed. It is
  also slightly non-monotone between delta = 7 and 10. To quantify against the SLIT and CONV cases and quote as the
  accuracy of U* in the narrow channel; do not interpret differences below it.
- Wall creep: on the channel axis -U_w/U_0 = 1.26 (toward the bed, the core counterflow); near a wall it reverses
  (W = 6, delta = 1: +1.05 at the centre, -0.29 at x_c = 1.8 from the centre). Arrest is therefore possible near
  the walls.

## Verdicts after the production run (330 cases)

### P2 (bed conductivity): prediction WRONG in sign; computation verified
U* increases with k_b* (delta = 0.05: 0.376 at k_b* = 0.1, 0.817 at k_b* = 10). Two causes, both checked:
1. Thermal image (creep-free part U_a*): the sphere's disturbance is the dipole A cos(theta)/r^2 with
   A = (1/k* - 1 + C_t Kn)/(1 + 2 C_t Kn + 2/k*) = -0.571 (conducting particle). Its bed image changes the uniform
   gradient at the sphere by A R_T/(4h^3): negative for a poorly conducting bed (R_T > 0). The prediction above had
   the sign of the image field wrong. Bed-only check, U*(k_b*) - U*(1) against A R_T/(4h^3):
   h = 4: -1.85e-3 vs -1.83e-3; h = 6: -5.43e-4 vs -5.41e-4; h = 11: -8.79e-5 vs -8.78e-5 (both signs of R_T).
   In the channel the isothermal walls screen this image interaction (6 times smaller at delta = 3).
2. Bed creep: the gas temperature on the bed surface is (1 + R_T) times the direct one, so the opposing bed creep
   is strongest for an insulating bed: C_s^b U_b* = -0.199 (k_b* = 0.1) to -0.029 (k_b* = 10) at delta = 0.05.

### P3 (channel width): partly as predicted; crossover near the bed explained
At delta >= 0.5 narrower channels give lower U*, as predicted. Below delta ~ 0.3 the order reverses (delta = 0.05:
0.665 at h = 1.5, 0.617 without walls). Decomposition at delta = 0.05: U_a* changes little (0.736 vs 0.726), while
the opposing bed creep drops from -0.109 (no walls) to -0.071 (h = 1.5): the walls, held at T_inf, pin T' = 0 and
cut off the tangential gradient along the bed surface beside the sphere. Near contact the bed resistance dominates
the drag, so the creep screening outweighs the extra wall drag.

### Far-field limit: prediction of a 1/delta approach WRONG; data follow h^-3
The force-free particle carries no Stokeslet, so the hydrodynamic reflection is O(h^-3), not O(h^-1). Bed only,
alpha = 10: (1 - U*) h^3 = 0.67 at delta = 10 and 0.61 at delta = 7, consistent with h^-3.

### P1 (permeability): as predicted
More permeable beds give larger U* near contact (alpha = 1: 0.98, alpha = 1000: 0.31 at delta = 0.05 with walls);
U* monotone in delta for alpha >= 3. For alpha = 1, U* has a shallow minimum near delta ~ 0.3 above the bed alone
(the bed hardly resists, and the creep term varies non-monotonically); differences are 5e-3, above the accuracy.

### P4 (off-centre): prediction of a decrease toward the wall WRONG; U* mostly increases (< 1.5 %)
Walls at T_inf enhance thermophoresis parallel to them (Keh & Chen 2003, isothermal wall: U* = 1.0089 > 1 at
a/b = 0.8, k* = 10, reproduced in the validation table) and screen the bed creep; this nearly compensates the wall
drag. Symmetric in x_c by construction (computed for x_c >= 0, mirrored).

### P5 (stress jump): predicted weak effect holds for beta >= 0; strong as beta -> -sqrt(gamma)
The toroidal denominator kappa + gamma lambda + S -> alpha (sqrt(gamma) + beta) as kappa -> 0: the long-wave
interfacial friction vanishes at beta = -sqrt(gamma) (-1 here). The drag factor at delta = 0.05 falls from 4.39
(beta = 0) to 2.78 (beta = -1) and U* rises above 1. beta = -0.5 added to show the approach.

### P6 (particle conductivity): not anticipated in detail; explained
U_a* rises monotonically with k*; the bed-creep share changes sign at k* ~ 1.1 (A = 0): +0.013 at k* = 0.1,
-0.138 at k* = 100 (delta = 0.2). The maximum of U* near k* ~ 2 is the crossing of the two trends.

### P7 (bed creep): as predicted
Bed creep opposes deposition and grows as delta -> 0; exact linearity in C_s^b.

### P8 / arrest (wall creep): as predicted, quantified
On the axis U_w* = 1.26 per unit C_s^w far from the bed (descending core); it decays toward the bed. In W = 4 the
share is positive at every accessible x_c (no arrest with C_s^w > 0); in W = 6 it reverses within ~1.2a of the
walls. Extra x_c = 1.5, 1.6, 1.7 computed to resolve the arresting coefficient.

### Background flow: as predicted, plus seepage
Fully developed zero-flux profile from about one width above the bed; near the bed the core stream enters the bed
and returns near the wall feet (v_z = -0.08 C_s^w across the core at z = 0.25a).

### C3 (1st-draft audit): beta = -1, the marginal value beta = -sqrt(gamma) — VALID
Concern: at beta = -sqrt(gamma) the long-wave interfacial friction alpha(sqrt(gamma)+beta) vanishes, the toroidal
reflection grows like kappa^-2 as kappa -> 0 and the reflected field decays only like 1/rho, so U* could depend on
the small-kappa quadrature. Check (`notes/checks/check_beta_marginal.py`, bed alone, defaults):
(i) quadrature refined (32 Gauss nodes per panel instead of 16, panels three times narrower, longer tail; 3648
nodes instead of 1344): U* unchanged to all printed digits at delta = 0.05, 0.2, 1 (2.030344, 1.942535, 1.409837);
(ii) continuity: at delta = 0.05, U* = 1.607, 1.968, 2.024, 2.030 for beta = -0.9, -0.99, -0.999, -1; at delta = 0.2,
1.535, 1.879, 1.936, 1.943. The marginal value is the continuous limit of the admissible range, so beta = -1 stays in
Fig. 6 and is described as that limit.
