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
