# Figure review (physics first)

All data from `figures/compute_data.py` (solver `figures/osc_pair.py`), plotted by `figures/make_figures.py`.
Base case: equal particles, a/b = 0.5, alpha_hat = 10, phi = 0.9, lambda = 0, xi = 0. Shaded / thin parts of curves:
Gamma = phi Wo^2/alpha_hat^2 > 1 (unsteady Brinkman model outside its range).

## Solver bugs found and fixed while checking physics (before any figure was discussed)
1. `ive` scaling for complex arguments (exp(-|Re z|), not exp(-z)): shell I-modes were wrong whenever gamma_k was
   complex. Detected because Z12 != Z21 although the reciprocal theorem requires symmetry; also a divergence-theorem
   test of the volume flux failed for the I mode only. Fixed; reciprocity now 1e-8 .. 1e-12.
2. Force definition: the traction on r = b_k includes the rate of change of the pore-fluid momentum; the force on the
   solid parts (the measurable one, and the one for which reciprocity holds) subtracts it (Eq. force_closed).
3. Stress jump: with the absolute velocity (guide papers) reciprocity fails by 1–16 %; with the velocity relative to
   the moving matrix (Galilean invariant) it holds to 1e-8. Adopted the relative form; flagged to the authors (it also
   affects the steady porous-medium draft and Aamer et al. 2025 whenever xi != 0).

## Fig. convergence (fig_convergence.pdf)
- Expected: exponential decay of E(N) (analytic fields, spectral collocation), slower as delta -> 1; weak dependence on
  Wo because Stokes layers are radial and handled exactly by the Bessel modes.
- Observed: see figure (data/convergence.npz). Verdict: pending render.

## Fig. isolated (fig_isolated.pdf)
- Expected: (i) Wo -> 0: Re Z -> steady soft drag (< 1, increasing to 1 with alpha_hat; Neale); C diverges like
  9/(sqrt2 Wo) (Basset). (ii) Rigid sphere: Re Z = 1 + Wo/sqrt2, C = 1 + 9/(sqrt2 Wo) (Stokes). (iii) dense shell
  (alpha_hat >> Wo): rigid sphere of radius b plus the pore fluid carried as mass, C -> 1 + 2(1 - a^3/b^3)/phi = 2.94
  as Wo grows (Gamma << 1). (iv) Gamma -> O(1): pressure-driven Darcy flow through the shell, shell becomes
  transparent, C falls towards the bare core; dissipation (Re Z) rises sharply. (v) Re Z > 0 always.
- Observed: all five. alpha_hat = 100 sits at C ~ 3.1–3.5 for Wo = 10–30 (locked limit 2.94 + Basset); transparency
  only past the Gamma = 1 markers; min Re Z > 0.69. Verdict: valid.

## Fig. delta (fig_delta.pdf)
- Expected: delta -> 0: Z12 -> 0. Mutual damping decays faster with separation at larger Wo (vorticity screened over
  delta_v, potential part r^-3 carries only inertia). Rigid pair: lubrication divergence of Re Z12 as delta -> 1; soft
  pair finite (fluid escapes through the shells). C12 > 0 at low Wo (history/Oseen-like O(kappa) correction of
  co-moving spheres), C12 < 0 at high Wo (potential flow of two spheres in line: m12 < 0; -0.047 and -0.195 at
  delta = 0.5, 0.8).
- Observed: all of the above. Soft vs rigid differences: at Wo = 6 and delta = 0.99, C12/C11 = -0.031 (soft) vs -0.305
  (rigid); Re Z12/Re Z11 = 0.19 vs 2.7. Verdict: valid.

## Fig. wo (fig_wo.pdf)
- Expected: -Re Z12 non-monotonic in Wo (decreasing as vorticity is screened, then increasing as Stokes-layer shear
  ~ Wo grows); C12 changes sign once in the valid range (history-dominated -> potential-dominated); rigid C12 ->
  potential values. Crossover expected where delta_v ~ gap or distance; panel (c) tests the scaling.
- Observed: one sign change in the valid range (Wo_c ~ 1.6–2.2 soft, 0.9–1.7 rigid); extra crossings for the soft pair
  only at Wo > 10 (Gamma > 1, shaded). Panel (c): pending crossover data. Verdict: (a),(b) valid; (c) pending.

## Fig. shell (fig_shell.pdf)
- Expected: denser shell (larger alpha_hat) -> closer to rigid; thicker shell (smaller a/b) at given alpha -> weaker
  coupling at low Wo; the potential (added-mass) coupling is lost once Gamma ~ 0.1–1 because the oscillating pressure
  drives Darcy flow through the shell (u_rel/U ~ Gamma/phi).
- Observed: as expected; alpha_hat = 100 follows rigid up to Wo ~ 50; a/b = 0.3 recrosses zero near Wo ~ 8 (Gamma ~ 0.6,
  edge). Verdict: valid (features at Gamma > 1 drawn thin, not discussed as results).

## Fig. slipjump (fig_slipjump.pdf)
- Expected: slip lowers drag; effect largest when the flow reaches the core (thin permeable shell: a/b = 0.8,
  alpha_hat = 3) and grows with Wo (shear stress ~ mu U/delta_v grows, slip velocity tau/beta grows); bounded by perfect
  slip. Stress jump: small effect of sign set by xi; vanishes as xi -> 0; dissipation positive (min Re Z > 0.88).
- Observed: slip lowers Re Z_inf by 5–30 % and Re Z12 by 13–55 %, more at higher Wo; mutual coupling more sensitive
  than self drag. Jump: xi = +0.3 lowers, xi = -0.3 raises; +-4 % (self) and +-11 % (mutual) at low Wo, up to 10 % and
  17 % near Wo ~ 5–7. Verdict: valid.

## Fig. energy (fig_energy.pdf)
- Expected: <P1>/<P1_inf> = [Re Z11 + |Ur|(Re Z12 cos phi - Im Z12 sin phi)]/Re Z_inf; minimum at phi* = pi - arg Z12;
  low Wo: Z12 ~ negative real -> phi* ~ 0 (in phase: neighbour drags particle 1); high Wo rigid: Z12 ~ +i|.| (negative
  mutual added mass) -> phi* -> pi/2. Absorption threshold |Ur|* = Re Z11/|Z12| > 1 at low Wo (steady pair cannot
  harvest with equal amplitudes, since Re Z must be positive definite... for in-phase), may fall below 1 at high Wo for
  rigid pairs where the reactive coupling dominates.
- Observed: phi* from ~0 to 0.5 pi (rigid); soft pair phi* stays < 0.1 pi in the valid range. |Ur|* min: soft 1.57
  (delta = 0.95), rigid 1.21 in Wo < 10.5; rigid |Ur|* < 1 for Wo > 18 (delta = 0.95) and Wo > 31 (delta = 0.8).
  Verdict: valid.

## Fig. map, stream — pending data.
