# Figure review: physics expected versus computed

Each entry gives what physics alone predicts, what the figure shows, and a verdict.

## Fig. 1 (fig1_schematic)
Expected: geometry, forcing and symbols only; creep along the wall from cold to hot (u_w ~ cos kx, toward +x at kx = 0 where the wall warms toward +x); gas rising above the hot stripes.
Shown: hot stripes orange at kx = pi/2, wall arrows toward +x at kx = 0 and toward -x at kx = pi, cells of width pi/k. No boundary conditions, no equations except the wall temperature label (the forcing).
Verdict: consistent.

## Fig. V1 (v1_validation)
Expected (a): wall corrections for ka -> 0 tend to 1 far away; the normal one falls strongly near the wall (Keh & Chang 2006: 0.386 at a/b = 0.9 for a nonconducting continuum sphere); the parallel one stays near 1 (Keh & Chen 2003). Independent solvers must agree.
Shown: normal correction 0.52 at H - 1 = 0.04, 0.89 at H = 1.5; Hankel solver agrees to 6e-7 at all 14 heights (after ka = 1e-6; with ka = 1e-4 an offset of 3.5e-5 appeared that scales with ka, a finite-ka effect checked earlier at ka = 1e-3, 1e-4, 1e-5). Parallel correction 0.98-0.99; direct collocation agrees to 5e-5 (its own accuracy at H = 1.25-1.5).
Expected (b): ratio f/f_iso -> 1 as H -> infinity for any ka (exactness of the degree-one argument). Near the wall the small-ka curves follow panel (a).
Shown: all ratios -> 1; ka = 0.05 follows (a); ka = 1 lateral ratio rises to 1.4 near contact (wall image of higher multipoles feeding l = 1). Sign and magnitude plausible: the effect grows with ka as (ka)^l weights predict.
Verdict: consistent.

## P1 (p1_lateral), P2 (p2_normal)
Expected: point curve e^{-Z}[(1 - Z) - F] and e^{-Z}(Z + F); at large Z exact -> point plus Faxén (ka)^2/3 e^{-Z} (+ for f_x, - for f_z in the creep cell). Near the wall f_x -> about beta (sphere dragged by the wall creep; the thermophoretic drift opposing it is reduced by the wall), f_z -> 0 (gap squeezing).
Shown: exactly these trends; f_x/f_x^pt = 1.25 and f_z/f_z^pt = 0.33 at the smallest gap for ka = 0.2; the zero of f_x moves up with ka (0.78 point, about 1.25 for ka = 1); ka = 1 curves show the Faxén offsets at large Z.
Verdict: consistent.

## P3 (p3_rotation)
Expected: far field f_O = -beta ka e^{-Z} (half the creep vorticity, -2 U_w k e^{-kz} cos kx), independent of kappa. Near the wall thermal reflections add a kappa-dependent part.
Shown: far-field curves coincide for all kappa and match -0.3 e^{-0.3 H} (e.g. -0.165 at H = 2); near the wall kappa = 0.5 reverses sign below a gap of about 0.05; conductors more negative.
Verdict: consistent. The coincidence of curves far from the wall is physics, not a visibility problem.

## P8 (p8_stress_slip)
Expected: thermal stress slip term proportional to lambda C_h (1 + kappa Ct - kappa): small for kappa near 1, negative (opposing creep) for conductors, growing with Kn.
Shown: PSL changes by a few per cent; silica changes sign of the Kn trend; differences grow with Kn.
Verdict: consistent.

## P4 (p4_conductivity)
Expected: point value at H = 3, ka = 0.2 (Z = 0.6): f_x = e^{-0.6}(0.4 beta - F). beta = 0 gives -F e^{-Z}: negative while F > 0, crossing zero where F changes sign (kappa of order 100 with C_h = 3). Each beta shifts the curve up by 0.4 beta e^{-0.6} = 0.22 beta. For beta = 1 the zero is at F = 0.4, i.e. kappa between 0.5 (F = 0.79) and 5.7 (F = 0.22).
Shown: beta = 0 crosses zero near kappa = 60; the shifts are 0.11 per 0.5 in beta; beta = 1 crosses at kappa = 2.4. Exact and point curves differ by at most 0.015 (largest for beta = 1.5, where the creep part, enhanced near the wall, is largest).
Verdict: consistent.

## P5 (p5_trap_height)
Expected: ka -> 0 gives 1 - F (0.21, 0.78, 0.99, 1.03). Because f_x exceeds its point value near the wall (P1), the zero of f_x should move up with ka. A trap below contact cannot exist: kappa = 0.5 must lose its centre when kh* meets kh = ka.
Shown: all four start on their dotted lines and rise; 10 % shift at ka = 0.47 (PSL), 0.56 (silica), 0.57 (alumina), 0.12 (kappa = 0.5); the kappa = 0.5 curve ends at ka = 0.61 on the contact line.
Verdict: consistent.

## P6 (p6_focus_rate)
Expected: trace = G m d ln(f_z/m)/dZ at Z*. The point trap sits exactly at the maximum of f_z^pt (f_z^pt' = f_x^pt = 0), so the leading finite-size change is m' > 0 (hindrance decreasing with height), which makes the trace negative (attracting). The effect should vanish as ka -> 0 (point limit) and be largest when the trap is close to the wall relative to a (kappa = 0.5).
Shown: all negative; tend to 0 as ka -> 0; kappa = 0.5 largest in magnitude (-0.38 near ka = 0.12), then smaller as its trap approaches contact where f_z also drops. Silica and alumina nearly coincide (both F near 0): marked by diamonds; physics, not a visibility defect.
Verdict: consistent.

## P7 (p7_critical_settling)
Expected (a): G_c = f_z/m at Z*; ka -> 0 gives beta e^{F - 1} (0.80, 0.46, 0.37, 0.36); m < 1 near the wall raises G_c with ka. Insensitive to Kn (enters only through F and lambda). Expected (b): G_l >= G_c by definition; equal when f_z/m is largest at Z* itself (no levitation band). PSL: f_z/m monotone decreasing with height (force-free phoresis hindered less than settling, Keh & Chang vs Brenner) so G_l is reached at the smallest gap and is several times G_c.
Shown: (a) all start at dotted point values and rise; PSL at design ka 1.26 x point; Kn spread 2.4 % for silica. (b) PSL 2.4 at design ka (G_c 0.58), kappa = 0.5 about 4-5; silica and alumina G_l = G_c below ka = 0.11, then rise.
Verdict: consistent. Caveat written in text: G_l of PSL depends on the smallest admitted gap (0.03a).

## T1 (t1_trajectories)
Expected: (a) level curves of Psi, centres at kx = 0, pi and kz = 0.78, arches landing on cold halves (-pi < kx < 0). (b) closed orbits of I; integrated orbits must lie on contours (first-integral drift at integration tolerance). (c) G = 0.5 G_c: foci at Z*, sin X* = 0.5, i.e. X* = pi/6 and 5 pi/6, attracting (P6). (d) G = 1.2 G_c: no foci; hot-line node at f_z/m = G below the trap; cold-side particles deposit.
Shown: as expected; I drift 3e-7; foci at the predicted phases; node at kh = 0.38 (H = 2.41) with paths converging from both sides.
Verdict: consistent.

## D1 (d1_deposition)
Expected: F > 0: landing only on the cold halves at any G below the point where settling dominates the lift; F < 0 (alumina with C_h = 3): thermophoresis toward the hot halves near the wall, so heavy particles land there. Held-aloft fraction: zero at G = 0 for particles outside the separatrix (first integral), nonzero once gravity breaks reversibility; above G_c only hot-line levitation can hold particles, so PSL (G_l >> G_c) keeps some aloft, alumina (G_l ~ G_c at this size) none.
Shown: PSL and kappa = 0.5 land on cold halves at G = 0.1; alumina 73 % on hot halves at G = 0.5; PSL aloft about half for G >= 0.2 including above G_c; alumina aloft 0 above G = 0.45; kappa = 0.5 aloft only above G = 0.6 (its trap is small and near the wall). At G = 0 alumina is 85 % aloft because its separatrix extends above the release height kh = 2.5 (orbits closed, not captured).
Curves checker: hot fraction of kappa = 0.5 and PSL both near zero (indistinguishable): this is the result (insulators never land on hot halves), markers differ. Panel (b) has 21 G values (simulation points, shown with markers).
Verdict: consistent.

## S1 (s1_design)
Expected: A_c = v_s/(G_c U_ref per kelvin), A_l = same with G_l; v_s ~ a^2 times slip factor; G_c increases with ka, so A_c grows slower than a^2. Silica needs larger A (F ~ 0). Silica levitation band opens only where G_l > G_c (ka > 0.11, a > 1.8 um on a 100 um array).
Shown: PSL A_c 0.07, 0.36, 1.06 K at a = 1, 2.5, 5 um; silica 0.18, 0.98, 3.15 K; ratio 2.6-3.0; silica band opens at 1.8-2 um. Interpolation crossings of A_l and A_c (spline artefacts) removed by enforcing G_l >= G_c.
Verdict: consistent.

## Remaining visibility warnings of `rp.py curves` and why they stay
- P1, P2: ka = 0.05 and 0.2 lie on the point curve over most of the kh range. That is the point limit, which the figure is meant to show; the curves separate near their own contact heights, where the log axis spreads them.
- P3, P5, P6, P7(a): silica (kappa = 53) and alumina (kappa = 1000) nearly coincide because both have F near zero (0.006 and -0.026) and the creep, which does not depend on kappa, sets their motion. The alumina curve carries open diamonds in P3 and P6.
- P4: each exact curve lies on its point-particle curve (largest difference 0.015). That agreement is the result: at H = 3 the conductivity acts through F alone.
- D1(b): the hot-landing fractions of kappa = 0.5 and PSL are both near zero, which is the finding that particles with F > 0 never land on the hot halves. The 21 points per curve are separate trajectory ensembles and are drawn with markers.

## Draft 1 additions and changes

**F1 thermal lines (isotherms and heat-flux lines).** Physics expected: far from the particle the isotherms follow the undisturbed field sin(kx) e^{-kz}; an insulator (kappa < 1) diverts the heat flux and has a steeper internal gradient; a conductor (kappa >> 1) is nearly isothermal and attracts the flux lines; the field is pinned at the wall. Shown: all of these. The internal temperature range is 0.587 A for kappa = 0.5 and 0.025 A for silica. Verdict: valid.

**N1 settling mobility and f_z/M.** Expected: M tends to 1 far away, to the Brenner curve as Kn tends to 0, and decays more slowly near contact with slip; f_z/M falls with height below the trap for strong thermophoresis. Shown: yes; Kn = 0.01 lies just above Brenner. The curves for the three Kn overlap above a gap of about 0.5 (physics: slip matters only in the lubrication region); the log axis separates them near contact. Visibility warning justified. Verdict: valid.

**N2 bifurcation diagram.** Expected: the focus at constant kh* for G < G_c (only X* moves); at G = G_c the foci merge with the hot-line equilibrium at kh*; hot-line saddles where f_x < 0 (above the trap); nodes below where f_z/M falls with height; a fold for silica, whose f_z/M is not monotone. Shown: yes. The silica branch is S-shaped, with the lower fold at G/G_c = 1.22 = G_l/G_c (Table T4), consistent. Verdict: valid.

**P1(b), P2(b), P4(b) deviation panels.** The departures vanish far from the wall and are confined to gaps below a few radii, as they must be. The beta dependence in P4(b) is the Faxen term of the creep cell, (ka)^2/3 e^{-kh}, which raises the creep drift to 104 per cent of its point value at H = 3, ka = 0.2; this was checked by hand. Verdict: valid.

**P3, P5, P6, P7 with the kappa = 2 family.** Alumina is replaced by kappa = 2, so all four curves are separate; kappa = 2 lies between kappa = 0.5 and PSL in every panel, as F (0.463) does. `rp.py curves` reports no visibility warnings for these figures. Verdict: valid.

## Draft 2 additions

### C1 convergence (figure_src/fig_convergence.py)
Expected before looking: exponential (spectral) convergence of the method of fundamental solutions and of the multipole truncation, slower as the gap closes; the thermal rate should follow the decay of the multipoles of a sphere and its image, χ^l with χ = e^{-arccosh H}, squared for the coupled pair; a round-off or collocation floor.
Seen: (a) the drag error against Brenner falls exponentially (0.16, 0.26, 0.30 decades per ring at H = 1.1, 1.5, 3), slower near the wall, to a floor near 1e-8; at H = 1.1 the decay is irregular between 24 and 40 rings, with a plateau near 1e-5, before it resumes. (b) the thermal change decays at 0.33, 0.55, 1.18 decades per multipole against 0.27, 0.54, 1.14 predicted, to round-off.
Verdict: correct. The production rule lies beyond the exponential range at every height (Table 2). The H = 1.1 plateau is below the 1e-6 drag target of the ring rule (48 rings there).

### N1(c) far field (figure_src/fig_equilibria.py)
Expected: H(1 - M) → (9/8)(1+2λ)/(1+3λ) as H → ∞, approached from below with an O(H^{-2}) correction (the (a/h)^3 term of the reflection series).
Seen: the three curves approach their limits from below and reach them to 6e-5 at H = 81.
Verdict: correct.

### L1 streamlines (figure_src/fig_streamlines.py)
Expected: in the particle frame at the trap centre the particle is at rest, so the field is the creep cell perturbed by the sphere. The cell centre is at kz = 1, kx = 0, i.e. z = 3.33a for ka = 0.3. A κ = 2 particle (F = 0.46) sits below the centre (point kh = 0.54; exact H = 1.92, kh = 0.58). Silica (F ≈ 0) sits at the centre. Above the hot line the wall creep converges and rises; a particle with F > 0 rises faster than the gas, and silica rises with the gas.
Seen: (a) the eddy of the cell centre above the κ = 2 particle at z ≈ 3.4a; wall creep in +x below (toward the hot side), return flow above. (b) Silica at H = 3.41 in the middle of the circulation. (c) In the frame of the κ = 2 particle the gas streams downward past it. (d) Weak relative flow at silica, with eddies of the neighbouring cells on either side. Impermeability on the surface holds to 2e-6 to 2e-4 of U_ref with orders m = 0 to 8 (recorded as Stream*Imp).
Verdict: correct. Quality: equal aspect, one colour scale, the particle drawn. Panels (a) and (b) have different heights because the windows follow H.
