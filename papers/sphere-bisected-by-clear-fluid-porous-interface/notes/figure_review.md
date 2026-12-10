# Figure review (physical validity first)

Expected behaviour written BEFORE looking at the plots (Stage 4), then compared.

## Common expectations
- All diagonal coefficients positive (dissipation); K_p^t K_p^r - (K^c)^2 > 0 when beta_s >= 0.
- alpha -> 0, lambda = 1, beta_s irrelevant (Sj = beta_s alpha sqrt(lam) -> 0): unbounded Basset sphere,
  f = (beta+2)/(beta+3), g = beta/(beta+3), c -> 0.
- alpha -> 0, lambda != 1: two Stokes liquids of viscosities 1 and lambda; coefficients between the unbounded values
  for viscosity 1 and lambda; duality K(lambda) = lambda K(1/lambda), c(lambda) = -lambda c(1/lambda).
- Large alpha: the porous half dominates; drag grows like lambda alpha^2 (Darcy pressure on the porous hemisphere),
  so f_n, f_p ~ alpha^2 on log axes; rotation coefficients grow like alpha (Brinkman layer, torque from viscous
  shear in a layer 1/alpha) -> g ~ lambda alpha/3 per the unbounded formula halved.
- Monotonic increase of all diagonal coefficients with alpha, with lambda and with beta (more friction).
- Slip: beta -> 0 gives finite translation drag (perfect slip still resisted by pressure and the porous Darcy
  friction), rotation coefficients -> 0 (a perfectly slipping sphere exerts no torque) unless... for the Brinkman
  half, a shear-free sphere rotating about an axis has zero torque too (tangential traction zero) -> g -> 0 as beta->0.
- Stress jump: beta_s > 0 adds tangential friction on the interface -> increases f_p (and f_n slightly); effect vanishes
  as alpha -> 0 (Sj -> 0) and is expected small at large alpha (interface velocity screened). Peak at moderate alpha.
- Coupling sign: with the porous medium in z > 0 and translation along +x, the porous half is dragged more strongly,
  so the torque about y should be like rolling on the porous side... T_y = -K^c U_x: expected sign of K^c: the larger
  traction on the upper (porous) hemisphere acts in -x at z > 0, giving torque T_y = z F_x... (r x F)_y = z F_x - x F_z;
  upper-half force -x at z > 0 -> T_y < 0 -> K^c > 0 for porous above. Expected K^c > 0 when the porous side resists
  more (alpha > 0 or lambda > 1), K^c < 0 for lambda < 1 at small alpha.
- Hemisphere shares: 1/2 at alpha -> 0, lambda = 1; -> 1 as alpha grows; share increases with lambda.
- Anisotropy D_n/D_p: = 1 for the unbounded sphere. Normal motion forces liquid through the interface, so expected
  f_n > f_p and D_n/D_p < 1 for alpha > 0.

## Figures
(Filled in below after the computations, one entry per figure.)
