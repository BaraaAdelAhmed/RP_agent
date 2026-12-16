# Herded by Warm Stripes — Thermophoresis of an Aerosol Sphere Above a Sinusoidally Heated Wall (Research Guide)

Source: Claude Doc https://claude.ai/artifact/5P1eQYT7DoHkud62aNQmuz (dated 2026-12-11, author Baraa A. Ahmed, single author). Transcribed 2026-12-16.

## 1. The idea, and why the wall is essential
An aerosol sphere moves by thermophoresis above a plane wall heated in stripes, with wall temperature T0 + A sin(kx). The undisturbed field T0 + A sin(kx) e^{-kz} is exactly harmonic. Its gradient has two components and turns with position, unlike the usual uniform or one-directional gradients.

Why the wall is essential. Far from walls, a sphere's thermophoretic velocity depends only on the degree-1 part of the temperature on its surface. For a harmonic field that is exactly the gradient at the particle's centre, so an isolated sphere follows the local gradient whatever its size. Near the heated wall, wall reflections feed the field's curvature (its higher-degree parts) back into degree 1. This produces size-dependent drift, coupling between sideways and normal motion, and rotation.

Physical hook (to be confirmed). Particles are pushed away from the hot stripes (kx = pi/2), toward the cold lines (kx = 3pi/2) and upward. kx = 0 and pi are where the wall is at T0 and the lateral gradient is strongest. With gravity, there may be equilibrium heights and lateral trapping lines. Applications: protecting wafers from particle deposition, patterned deposition, sorting particles by size over heater arrays.

Provisional title: Herded by warm stripes: thermophoretic drift of an aerosol sphere above a sinusoidally heated wall.

## 2. Configuration, assumptions and parameters
Rigid sphere radius a (conductivity k_p), centre (x_c, 0, h) above no-slip wall z = 0, gas conductivity k_f. T_w = T0 + A sin(kx). Force- and torque-free (gravity optional); U = (U_x, 0, U_z), Omega = (0, Omega_y, 0).
Assumptions: Re << 1, Pe << 1; quasi-steady; slip-flow regime Kn = l/a <~ 0.1; temperature jump, thermal creep and frictional slip (optionally thermal stress slip); isothermal wall.
Parameters: ka (key new parameter), H = h/a, phi = k x_c, kappa = k_p/k_f, C~_t = C_t l/a, C~_m = C_m l/a, C_s, G = settling/thermophoretic speed.
Velocity scale U_ref = C_s nu_g A k / T0.

## 3. Thermal problem
Spherical coordinates about the sphere centre, polar axis z. Imposed field:
T_inf = T0 + A Im[ e^{i phi} e^{-kh} sum_n (ka r)^n/n! (i sin(theta) cos(varphi) - cos(theta))^n ]  (exact; (i,0,-1) is null).
(cos t - i sin t cos f)^n = P_n + 2 sum_{m=1}^n (-i)^m n!/(n+m)! P_n^m cos m f  (check Condon-Shortley).
Inside: sum a_nm r^n P_n^m cos m f. Outside: T_inf + sum b_nm r^{-(n+1)} P_n^m cos m f + images (opposite-sign image at (0,0,-2h); axial translation theorem keeps m).
Conditions at r = 1: temperature jump T_f - T_p = C~_t dT_f/dr; flux continuity kappa dT_p/dr = dT_f/dr. One linear system per m; only m = 0, 1 needed.

## 4. Flow problem
Stokes flow in z > 0, no slip on the wall. Lamb's general solution about the sphere centre plus exact wall image (Hankel integrals of order m; shared with the three-interface paper's Stage A with k -> 0; bispherical alternative). m = 0 gives U_z; m = 1 gives U_x and Omega_y.
Slip: v_t = (U + Omega x r)_t + (C_s nu_g/T0) grad_s T_f + (C_m l/mu)(tau.e_r)_t; thermal stress slip optional.
Closure: F = -4 pi grad(r^3 p_{-2}), T = -8 pi mu grad(r^3 chi_{-2}); F = 0, T_y = 0 (or F_z = (4/3) pi a^3 Delta rho g).
Collocation or Galerkin, check convergence in N at H -> 1 and large ka.

## 5. Results to report
1. Mobility functions U_x = f_x(H,ka) cos phi, U_z = f_z(H,ka) sin phi (to be checked), f_omega.
2. Size effect: ratio to "follow the local gradient" value (exactly 1 far from wall).
3. Rotation Omega_y; rolling vs anti-rolling.
4. Trajectories and deposition maps, with and without gravity; trapping; equilibrium height.
5. Size sorting: landing position / trapping height vs ka.
6. Parameter effects: kappa, Kn.

## 6. Validation limits
H -> inf: isolated sphere, Brock (1962) at centre gradient, any ka. ka -> 0: sphere near wall in uniform gradient (Chen & Keh normal; parallel motion papers). C_s = 0: no motion. Thermal alone: sphere near isothermal wall in uniform gradient. Hydrodynamics alone: Brenner (1961), Goldman, Cox & Brenner (1967), O'Neill (1964). Symmetry in phi; convergence in N.

## 7. Open questions
Novelty search first (wall thermophoresis, nonuniform fields, patterned/periodically heated surfaces, heater arrays). Is the size effect large enough (first-reflection estimate)? Wall thermal condition (isothermal). Gravity: realistic sizes 0.1-10 um, G = O(1) reachable? Shared machinery with three-interface paper. Scope: single sphere, isothermal wall. Targets: Physics of Fluids, J. Aerosol Sci., Aerosol Sci. Technol.
