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

## P4, P5, P6, P7, T1, D1, S1
To be reviewed after the extended trap tables (they need the C0 table and the trap tables down to contact).
