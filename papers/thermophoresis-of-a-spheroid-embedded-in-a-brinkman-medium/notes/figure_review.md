# Figure review (physical validity first)

Written BEFORE looking at the plots (Stage 4, 2026-12-07). Sections 2–4 of each entry are filled in after the
figures are made.

Defaults: k* = 10, Ct* = 0.1, Cm* = 0.05, Ch* = 0 (DEFAULT); insulating creep-only case k* = 0, Ct* = Cm* = Ch* = 0
(HOOK). U* > 0 means migration to the cold side.

## Expected behaviour from physics alone

Fig. 2 (validation: perturbation vs collocation)
- O(ε²) perturbation error vs |ε| must scale as |ε|³ (log slope 3), O(ε) truncation error as |ε|² (slope 2);
  any other slope means an error in one of the two solutions.
- ε → 0: both reduce to the sphere in a Brinkman medium.

Fig. 3 (streamlines, HOOK, chi = 0.6 and 1.6, alpha = 0 and 5)
- alpha = 0: the flow of an insulating particle with pure creep is irrotational (Morrison-type): a potential dipole,
  closed streamlines from the front to the rear, no Stokeslet, decay as r^-3. Same pattern for both shapes up to the
  dipole strength.
- alpha = 5: the disturbance outside a layer of thickness ~1/alpha is still a potential dipole (the Brinkman modes
  decay exponentially); inside the layer the creep-driven flow is rotational. The particle moves slower than at
  alpha = 0.

Fig. 4 (U* vs alpha, HOOK, curves chi)
- alpha → 0: U* → 1 for every chi (shape invariance, Morrison/Mohan & Brenner). Exact in the collocation.
- Monotone decrease with alpha (more Darcy resistance, no compensating driving).
- Sphere: U* = 9(1+alpha)/(alpha² + 9 alpha + 9) (derived, test passes); alpha → ∞: U* ≈ 9/alpha.
- For alpha > 0 the shape matters; the sign of the shape effect is not known a priori. Panel (b) U*/U*_sphere must
  be exactly 1 at chi = 1 and → 1 as alpha → 0 for every chi.

Fig. 5 (U* vs chi, DEFAULT, curves alpha)
- At chi = 1 each curve equals the sphere value; at alpha = 0 and k* = 10 the speed already depends on shape
  (conducting particle: invariance does not hold even in a clear gas).
- At fixed chi, U* decreases with alpha. Panel (b) ratio = 1 at chi = 1.
- Smooth in chi, no singularity at chi = 1 (oblate/prolate are one family).

Fig. 6 (U* vs k*, curves chi, alpha = 0.5 and 5)
- A more conducting particle short-circuits the tangential gradient on its surface: U* decreases monotonically with
  k*. Limits: k* → 0 finite (insulating), k* → ∞ finite and small (temperature jump keeps a residual gradient: for a
  sphere at alpha = 0, U* → 2Ct*/((1+2Cm*)(1+2Ct*)) ≈ 0.152 with the defaults).
- Plateaus at both ends on the log axis.

Fig. 7 (U* vs Ct*, two shapes, curves alpha)
- For k* = 10 > 1 a temperature jump insulates the particle from the gas and restores the tangential gradient:
  U* increases with Ct* (Brock numerator 1 + k* Ct*). Monotone, concave.
- Curves ordered: higher alpha lower.

Fig. 8 (U* vs Cm*, curves chi)
- Frictional slip lowers the drag but also lets the creep-driven flow slip: for a sphere at alpha = 0,
  U* ∝ 1/(1 + 2Cm*), so U* decreases monotonically with Cm*.

Fig. 9 (U* vs Ch*, k* = 0.1 and 10, curves alpha)
- The thermal field does not depend on Ch*, and the flow problem is linear in the slip forcing, which is linear in
  Ch*; the drag does not depend on Ch*. Hence U* is EXACTLY linear in Ch* (straight lines).
- Sign: for a sphere at alpha = 0, the slope is negative for k* < 1 and positive for k* > 1 (the normal gradient on
  the gas side is proportional to (1 − k*) for Ct* = 0); same expected for the spheroid.

Fig. 10 (shape coefficients U₁*(alpha), U₂*(alpha), curves k*)
- HOOK-type (k* = 0 with Ct*=Cm*=0): U₁*(0) = U₂*(0) = 0 (invariance); nonzero for alpha > 0.
- U₁* has the sign of the shape effect seen in Figs. 4–5 (U* decreasing in chi ⇒ U₁* < 0).
- Large alpha: decay like U₀* ~ 1/alpha.

Fig. 11 (regime map of the shape effect)
- Zero along chi = 1. For HOOK zero along alpha → 0. Sign changes only across chi = 1.

Fig. 12 (dimensional application)
- U ∝ ∇T; for fixed filter, alpha ∝ b so larger particles feel more Darcy resistance; with Ct*, Cm* ∝ 1/b the
  slip-regime corrections fade with size.

## After plotting (2026-12-07)

Fig. 3 (streamlines + log10 |q|/U*)
- Shows: closed dipole-like streamlines in all four panels; at alpha = 5 the speed decays faster away from the
  particle (lighter shading at r ≈ 3) and is concentrated near the surface.
- Disagreements with expectation: none. At alpha = 0 the flow is the potential dipole (U* = 1 for both shapes).
- Verdict: physically valid.

Fig. 4 (U* vs alpha, creep only)
- Shows: all shapes give U* = 1 for alpha → 0 (to 1e-5 at alpha = 0.01); monotone decrease; prolate faster than
  oblate at every alpha > 0; ratio to sphere 1.83 (chi = 0.6) and 0.56 (chi = 1.6) at alpha = 30.
- Disagreements: the sign of the shape effect was not predicted beforehand; now explained by the added-mass law
  U* = 1 − alpha² M/R (verified to 1e-6, tests/test_added_mass_law). Part of the effect at fixed b is the smaller
  volume of prolate particles; at equal volume the ratio at alpha = 30 is still 1.41 (chi = 0.6) and 0.72
  (chi = 1.6), so the effect is genuine shape, not size.
- Verdict: physically valid.

Fig. 5 (U* vs chi, default)
- Shows: U* decreases with chi already at alpha = 0 (conducting particle, invariance does not hold), each curve
  passes through the sphere value at chi = 1, ratio panel exactly 1 at chi = 1, spread grows with alpha.
- Disagreements: none. Smooth through chi = 1.
- Verdict: physically valid.

Fig. 6 (U* vs k*)
- Shows: monotone decrease with plateaus at both ends; the k* → ∞ plateau of the sphere at alpha = 0.5 is ≈ 0.15,
  close to the clear-gas value 0.152; the shape ordering (prolate fastest) holds for all k*.
- Disagreements: none.
- Verdict: physically valid.

Fig. 7 (U* vs Ct*)
- Shows: monotone, concave increase (k* = 10 > 1), curves ordered by alpha.
- Disagreements: none.
- Verdict: physically valid.

Fig. 8 (U* vs Cm*)
- Shows: monotone decrease with Cm*, shape ordering preserved.
- Disagreements: none.
- Verdict: physically valid.

Fig. 9 (U* vs Ch*)
- Shows: exactly straight lines; negative slope for k* = 0.1, positive for k* = 10, as for the sphere.
- Disagreements: none; the sign itself depends on the C_h convention still to be confirmed (TODO in the text).
- Verdict: physically valid, conditional on the sign convention.

Fig. 11 (regime map)
- Shows: shape effect zero along chi = 1; creep-only case zero for alpha → 0 and growing for alpha ≳ 0.5;
  default case nonzero already at alpha = 0. The O(eps²) 1 % error line lies near |eps| ≈ 0.27 for the default case at
  small alpha and recedes to the corners for the creep-only case.
- Disagreements: an apparent vertical seam at alpha ≈ 0.7 was a rendering artefact of contourf (data smooth;
  fixed with set_edgecolor("face")).
- Verdict: physically valid.

Fig. 2 (validation)
- Shows: O(eps) error slope 2.00, O(eps²) error slope ≈ 3 (3.2 fitted over 0.01–0.05, fourth-order contamination);
  the prolate O(eps²) error dips where it changes sign; at alpha = 10 the O(eps²) curve departs from collocation for
  chi > 1.3.
- Disagreements: first version used |eps| up to 0.6 (chi = 0.4, outside the collocation range) — corrected to 0.4.
- Verdict: physically valid; both solutions confirmed to O(eps²).

Fig. 10 (shape coefficients)
- Shows: creep-only U1* = 0 at alpha → 0, minimum −0.419 at alpha ≈ 9.4, decay at large alpha, exactly the closed
  form; perturbation markers on the finite-difference curves (difference 9e-8). Conducting particles: U1* < 0 already
  at alpha = 0; |U1*| largest near k* = 1 (not monotone in k*), U1*/U0* grows with k* and saturates.
- Disagreements: expectation "U1 ~ 1/alpha at large alpha" confirmed (−72/(5 alpha)).
- Verdict: physically valid.

Fig. 12 (dimensional)
- Shows: velocities 20–270 um/s for 10 K/mm (U_c = 0.62 mm/s); decrease with b in the filter and in clear gas (slip
  coefficients ∝ 1/b); in the 5 um filter the sphere follows the clear-gas curve at small b (alpha small), departs at
  large b; prolate/oblate ratio grows from 2.0 to 5.7 over 0.7–10 um in the 1 um filter.
- Disagreements: none.
- Verdict: physically valid.

Build (2026-12-07): `rp.py build` REPRODUCED. Curve sets changed for visibility: Figs. 5, 7, 9 now use
alpha ∈ {0, 3, 10, 30}; Fig. 12(a) drops the clear-gas curve (it coincides with chi = 1). The 7 remaining
visibility warnings are in Fig. 2(a), where perturbation and collocation curves are meant to coincide (validation).
