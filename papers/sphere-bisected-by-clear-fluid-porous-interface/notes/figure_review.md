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

### fig_p1_normal_translation (f_n vs alpha, lambda family; a: no slip, b: beta = 1)
- Expected: plateau at small alpha between 1 and lambda; growth ~ lambda alpha^2 at large alpha; ordered in lambda;
  slip lowers every curve.
- Seen: as expected. Plateaus ordered in lambda, transition at alpha ~ 1, steep rise to alpha = 10. Panel (b) lower
  than (a) at every point. Verdict: physically consistent.

### fig_p2_slip (f_n, f_p vs beta, alpha family, lambda = 1)
- Expected: monotonic rise with beta between a finite perfect-slip value and the no-slip value; change concentrated
  in 0.1 < beta < 100; relative effect of slip smaller at large alpha (Darcy pressure drag unaffected by slip).
- Seen: as expected; sigmoid in log beta; alpha = 10 curve has the smallest relative rise. Verdict: consistent.

### fig_p4_inplane_rotation (g_p vs alpha, lambda family; a: no slip, b: beta = 1)
- Expected: like f but linear growth in alpha at large alpha; with slip much weaker dependence (torque slip-limited).
- Seen: as expected; panel (b) values 0.23-0.30 around the unbounded slip value 1/4. Axis (b) changed to linear
  because the log labels were unreadable. Verdict: consistent.

### fig_p5_normal_rotation (g_n, g_p vs beta, alpha family, lambda = 1)
- Expected: g -> beta/3 as beta -> 0 for every alpha (torque set by the slip friction alone); separation for beta > 1.
- Seen: all curves collapse on beta/3 at small beta and separate above beta ~ 1. The overlap at small beta is the
  physics (stated in the caption), not a plotting defect. Verdict: consistent.

### fig_p8_porous_share (porous share of K_n^t, K_p^t vs alpha, lambda family, no slip)
- Expected: 1/2 at alpha -> 0 for lambda = 1, about lambda/(1+lambda) otherwise; -> 1 as alpha grows.
- Seen: as expected (0.36, 0.5, 0.64, 0.80 at small alpha; 0.8-0.96 at alpha = 10). Verdict: consistent.

### fig_streamlines (normal translation, lambda = 1, beta = 10, alpha = 0.1, 1, 3, 10)
- Expected: near-unbounded pattern at alpha = 0.1; flow diverted into the clear liquid as alpha grows; return flow.
- Seen: as expected; closed eddy in the clear liquid next to the interface for alpha = 3 and 10; porous flow confined
  near the sphere. Verdict: consistent.

### fig_creative (dissipation shares; collar flux and reversal radius)
- Expected: equal viscous shares at small alpha; Darcy share -> dominant at large alpha; slip share ~ constant at
  moderate alpha; budget closure good when the flow is screened, poorer at small alpha (Stokes tail beyond r = 8).
- Seen: as expected; the unresolved share beyond r = 8 is shown explicitly (13% at alpha = 0.1, < 1% for alpha >= 1).
  Reversal radius moves in from > 8 to ~1.2 as alpha grows; slip moves it closer. Discrete markers (9 alpha values)
  because each point needs a volume integration. Verdict: consistent.

### fig_p3_stress_jump (f_p relative to beta_s = 0, beta_s family, lambda = 1; a: no slip, b: beta = 1)
- Expected: effect -> 0 as alpha -> 0 (Sj ~ alpha), peak at moderate alpha, small at large alpha; beta_s > 0 raises f_p.
- Seen: beta_s = +1 raises f_p up to +15% (alpha ~ 1), beta_s = -1 lowers it by 36% (alpha ~ 1.5); asymmetric.
  Surprise: the effect decays only slowly as alpha -> 0 (-2.7% still at alpha = 0.01), explained by the large area
  of slowly decaying parallel flow on which the jump acts; and the effect is not small at alpha = 10 (~ -20% for
  beta_s = -1). No kink at alpha = 3 now (uniform Nr = 16). Verdict: consistent, expectations refined.

### fig_p6_coupling (rolling ratio; a: lambda family, b: beta_s family)
- Expected: K^c > 0 (rolling along the porous side) when the porous side resists more, sign change for lambda < 1.
- Seen: as expected; lambda = 0.5 changes sign at alpha = 3.3. Surprise: beta_s < 0 increases the rolling
  (-0.44 vs -0.33 at alpha = 10), beta_s > 0 reduces it slightly. Text corrected (draft said the opposite).

### fig_p7_anisotropy (D_n/D_p; a: beta_s family lambda = 1, b: lambda family)
- Expected: D_n/D_p < 1 for alpha > 0.
- Seen: true for beta_s <= 0 and for all lambda at beta_s = 0 (down to 0.65). Surprise: for beta_s = +1 the ratio
  exceeds one (1.11 at alpha ~ 0.5): interfacial friction makes parallel motion harder than normal motion.
  Panel (a) was changed from a beta family (curves nearly coincident) to the beta_s family. Verdict: consistent.

### fig_p4 update: panel (b) on a linear axis.

### fig_halfsum (ratio to the half-sum estimate)
- Expected: 1 at alpha -> 0 for lambda = 1; deviation = interface interaction.
- Seen: K_n^t up to +15% (lambda = 1, alpha ~ 2.9), +23% for lambda = 0.5; K_p^t first above (+6% near alpha ~ 1)
  then far below (-17% at alpha = 10, still growing); rotations +6-8%. Verdict: consistent; the large-alpha trend
  of K_p^t is outside the computed range and is flagged in the text.

## Remaining `rp.py curves` visibility warnings (accepted, with reasons)
- fig_p5_normal_rotation (a, b): curves for alpha = 0.1, 1, 3 coincide at small beta because the torque is limited
  by the slip friction alone (g -> beta/3 for every alpha); the coincidence is the result and is stated in the caption.
- fig_halfsum (a): K_n^r and K_p^r ratios nearly coincide: both rotations deviate from the half-sum by the same
  6-8%; distinguished by line style and stated in the text.
- fig_p6_coupling (b): the rolling ratio changes little for beta_s >= -0.5 and noticeably only for beta_s = -1; this
  insensitivity is the finding (values quoted in the text). A ratio to beta_s = 0 would divide by a coupling that is
  at the noise level of the solver (~1e-4) for alpha < 0.1.
- fig_creative (a-c): 9 values of alpha per curve, plotted with markers, because each point needs a volume
  integration of the dissipation (821 s for the whole set on 4 cores); normal and parallel translation give similar
  shares, which is itself a result (the share is set by the media, not the direction of motion).

## Draft 2: new figures

### fig_asymptotics (accuracy §4)
- Expected: as α → ∞, K/(λα²) tends to the Darcy limits 1/18 (normal, equal to the half-sum) and 0.0304 (parallel);
  approach linear in 1/α, with slope about 1/2 for normal translation (half of the full-sphere Brinkman-layer term).
- Seen: solver points for α ≥ 3 lie on straight lines in 1/α that extrapolate to 0.0554–0.0556 and 0.0298–0.0300,
  within about 1.9 % of the Darcy values (stars); the dotted 1/18 + 1/(2α) follows the normal points. Verdict: consistent.
- Quality: linear axes in 1/α (log axes hid the approach); one grey dashed fit line; legend outside the data.

### fig_convergence (accuracy §4)
- Expected: algebraic convergence for cases with the contact-circle singularity active (cases B and C), fast for
  the smooth cases.
- Seen: B and C decay like N_r^−3 (reference line), A at rounding level, D and E fast, F slowest. Verdict: consistent
  with the corner exponent of the appendix.
- Quality: log axes, slope label moved off curve F.

### fig_regime (flow §6.1)
- Expected: crossover only for λ < 1, with α_c → 0 as λ → 1 and growing as λ decreases; no crossover for λ ≥ 1.
- Seen: α_c = 9.41, 3.30, 0.44 for λ = 0.3, 0.5, 0.9, linear in 1 − λ near λ = 1; beyond α = 10 for λ = 0.2. The
  porous-share-0.9 curve exists only for λ > 1 within α ≤ 10. Verdict: consistent; λ = 0.5 root equals the
  independently computed CrossHalf.
- Quality: plain tick labels on the λ axis; the dotted extension to λ = 1 is marked as a fit in the caption.

### fig_streamlines_par (flow §6.2)
- Expected: Stokeslet-like open streamlines at small α; at large α a Darcy potential-dipole flow in the matrix
  (closed loops in the plane of motion, irrotational, speed well below U), and, since p ≈ 0 on the interface,
  outflow from the matrix ahead of the sphere and inflow behind (u_z = −∂p/∂z with p > 0 ahead).
- Seen: exactly this; the velocity next to the sphere front is +x (sign checked); speed at |z| = 1.5 above/below the centre: 0.05 vs 0.34 (α = 3), 0.12 vs 0.30 (α = 10), matrix vs clear.
  Verdict: consistent, and it shows the pressure-relief mechanism of the parallel half-sum deficit.
- Quality: same layout and colour scale as fig_streamlines; 4 panels; equal aspect.

### Draft-2 visibility warnings (accepted)
- fig_asymptotics (b): λ = 0.5, 1, 2 nearly coincide because K/(λα²) collapses onto one λ-independent Darcy limit;
  the collapse is the result. Points are solver evaluations (markers), not a sampled curve.
- fig_convergence: three N_r values per case (each a full solve); plotted with markers on log axes.

### fig_asymptotics redrawn (author request: "very hard to read")
- Cause: the four lambda curves showed the porous hemisphere scaled by lambda alpha^2, which is lambda-independent to
  within 2.4 % (DarcyLamSpread), so they lay on top of each other whatever lambda values were chosen.
- Now: whole-sphere coefficients for lambda = 0.5, 1, 2, 5 (separated by the clear-hemisphere term, which decays as
  1/(lambda alpha^2)) converging to the Darcy stars; porous half for lambda = 1 as one thick grey line with its fit;
  alpha >= 2; legend above the panels; width 0.9 linewidth.
- Remaining `curves` warning: lambda = 5 runs close to the porous-half line, as it must (the clear half is smallest
  for the largest lambda); distinguished by colour and line weight.

## Figures added at the author's request (items 1, 2, 6 of the further-candidates list)

### fig_corner (§2, now Fig. 2)
- Expected: nu = 1 at lambda = 1 (single liquid, regular); invariance under lambda -> 1/lambda (exchange of the
  wedges); nu in (0, 1) otherwise so the stress is integrable; finite limit as lambda -> 0, infinity.
- Seen: symmetric in ln(lambda), nu -> 0.405 (stress exponent -0.595) at both ends, 1 at lambda = 1. The clustered
  root search agrees with corner.py to 1e-10 at lambda = 0.2, 2, 5, 20 (asserted in code/corner_curve.py).
  Verdict: consistent. Quality: single curve, stress exponent on the secondary axis.

### fig_pressure_par (§6.2)
- Expected: single-liquid dipole pressure at small alpha; at large alpha a Darcy pressure of order lam alpha^2
  confined to the porous side, held near zero on the interface by the clear liquid (the assumption of the Darcy
  analysis); continuity of p across z = 0 (normal-stress continuity with continuous velocity gradients there).
- Seen: exactly this. Max |p| on the interface / max on the sphere: 0.96, 0.86, 0.66, 0.39 for alpha = 0.1, 1, 3, 10;
  the porous-side and clear-side interface pressures agree to the printed digits. Verdict: consistent.

### fig_stressjump_aniso (§6.1)
- Expected: beta_s acts on the tangential interface velocity, so mainly on parallel motion; D_n/D_p increasing in
  beta_s; at alpha = 10 the values must reproduce AnisBsMinusTen and AnisBsPlusTen of the coarse sweep.
- Seen: monotone increase for all alpha; K_n^t changes by at most 1.9 % against -36 % to +15 % for K_p^t;
  alpha = 10 gives 0.5603 and 0.7683, identical to the coarse sweep. Isotropy at beta_s = 0.09 (alpha = 0.3) and
  0.29 (alpha = 1). Verdict: consistent.
