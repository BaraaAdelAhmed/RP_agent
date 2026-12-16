# Outline

Target: a top fluid-mechanics or aerosol journal (no venue fixed). LaTeX `article` 11pt with 2 cm margins, natbib numerical citations, `\cref` throughout. Six sections and two appendices.

Working title (recommended): Herded by warm stripes: thermophoretic trapping of aerosol spheres above a micro-heater array. The alternatives are in `title_options.md`.

## Symbols (fixed now, used in every section)
- Gas: thermal conductivity k_f, viscosity mu, kinematic viscosity nu, density rho_g, mean free path l, reference temperature T0.
- Particle: radius a, thermal conductivity k_p, kappa = k_p/k_f, density rho_p.
- Heater: wall temperature T_w = T0 + A sin(kx), wavenumber k, period L = 2 pi/k.
- Particle centre (x_c, 0, h); H = h/a; phase phi = k x_c; size ka.
- Slip coefficients on the particle: C_t (temperature jump), C_m (frictional slip), C_s (thermal creep), C_h (thermal stress slip). On the wall: C_sw (thermal creep). beta = C_sw/C_s.
- Kn = l/a; scaled coefficients C~_t = C_t Kn, C~_m = C_m Kn, C~_h = C_h Kn.
- Velocity scale U_ref = C_s nu A k/T0. Settling ratio G = U_s/U_ref, where U_s is the Stokes settling speed with the Cunningham correction.
- Results: U_x = U_ref f_x(H) cos(phi), U_z = U_ref [f_z(H) sin(phi) - G m(H)], Omega_y = (U_ref/a) f_Omega(H) cos(phi). Here m(H) is the wall-hindered settling mobility (Brenner 1961, with slip). The parameters ka, kappa, Kn, beta and C_h are implicit.
- Brock factor F(kappa, Kn, C_h): the isolated-sphere thermophoretic velocity divided by U_ref.

---

## Abstract (guide bullets, plus a commented one-paragraph draft)
- Context: micro-heater arrays and patterned heating in clean manufacturing (wafer and EUV-reticle protection), MEMS particle sorters and patterned deposition. Particles of 0.5 to 5 um at atmospheric pressure are in the slip-flow regime.
- Gap: wall studies of thermophoresis use uniform gradients and no-slip walls. A wall with a temperature pattern also drives thermal creep of the gas along it, with the same velocity scale as the thermophoresis.
- What we do: an exact theory, for any size ka and height h/a, of a sphere above a wall at T0 + A sin(kx). It includes the gas creep along the wall, and temperature jump, frictional slip, thermal creep and thermal stress slip on the particle.
- Key results (numbers come from the computations): the creep cell and thermophoresis trap particles in closed orbits at kz_c = 1 - F/beta; the orbits are exactly closed for any size without gravity; gravity together with finite size turns the trap centre into an attractor or a repeller, by a closed-form criterion; critical settling ratio and smallest heater amplitude; deposition footprints and sorting maps.
- Implication: a design rule for the heater amplitude and period that holds, sorts or lands particles of given size and material.

## 1. Introduction (guide points only; the author writes the prose)
1.1 Patterned heating and aerosol particles
- Thermophoretic protection of surfaces: Stratmann et al. (1988); EUV masks, Klebanoff et al. (2015) and Yook et al. (2007). MEMS particle devices: Poenar (2019). Thermophoretic levitation: Roy et al. (2022). Measured thermophoretic forces near walls: Helden et al. (2015).
- Slip-flow thermophoresis: Brock (1962); the slip coefficients and rarefied-gas basis, Gallis et al. (2002); thermal stress slip, Li & Keh (2017) and Chen & Keh (2026).
1.2 Walls, creep flows and trapping
- Wall effects in uniform gradients: Keh & Chen (2003, parallel); Keh & Chang (2006) and Chen (1999), normal. Creep along a confining wall: Li & Keh (2017, cavity). Flow driven by an interface against thermophoresis: Faltas et al. (2026). Gas over walls with nonuniform temperature: Taguchi & Tsuji (2020); thermo-osmotic slip measured by Tsuji et al. (2023).
- Particles steered by patterned walls: Uspal et al. (2016); self-thermophoresis near walls, Poddar et al. (2021). Trapping in cellular flows: Maxey & Corrsin (1986); phoresis in cells, Volk et al. (2022) and Raynal et al. (2025).
- The gap: no finite-size theory of a particle above a patterned heater, and no account of the wall creep cell.
1.3 Contributions and organisation (the four bullets of the novelty report, with the exact-closure result added)

## 2. Problem formulation: an aerosol sphere above a micro-heater array (written in full)
2.1 Configuration, scales and assumptions
- Geometry (Fig. 1, schematic), coordinates, the parameters above.
- The realistic range for air at 1 atm, 300 K: Table 1, from `code/realistic_range.py` (periods 25 to 500 um, A up to 10 K, a from 0.5 to 5 um, seven particle materials).
- Assumptions stated in prose, each with its number: Kn of 0.014 to 0.14 and wall Knudsen number kl below 0.01 (slip-flow theory); A/T0 below 0.03 (linearised, constant properties); thermal Péclet number 0.003 to 0.03 and Re_p below 0.003 (Laplace and quasi-steady Stokes); Rayleigh number below 3e-5 (no buoyant convection); Brownian Péclet number above 2000 (deterministic trajectories, with diffusion estimated afterwards); isothermal wall (heater substrate of high conductivity, with the condition justified); thermal stress slip at the wall neglected, since it is O(kl) relative to the creep.
2.2 Thermal problem
- Laplace's equation inside and outside the particle. The wall is isothermal at T_w (the wall temperature jump is O(kl), neglected). Temperature jump and flux continuity on the sphere; regularity.
- Undisturbed field T_inf = T0 + A sin(kx) exp(-kz), harmonic; why the wall makes its curvature matter.
2.3 Flow problem and force-free closure
- Stokes equations in z > 0. On the wall: u = (C_sw nu/T0) dT_w/dx e_x, so the gas creeps toward the hot stripes, with no penetration. On the particle: thermal creep, frictional slip and thermal stress slip (in the form used by Li & Keh 2017). Decay far away.
- Splitting into the undisturbed creep cell psi_0 = U_w z exp(-kz) cos(kx) plus a disturbance that satisfies no slip on the wall. The problem is linear in A and in g, which allows the split.
- Force and torque balance, with gravity. Unknowns: U_x, U_z, Omega_y. Mirror symmetry about the planes kx = pi/2 + n pi, together with linearity, gives the exact phase dependence U_x ∝ cos(phi), U_z ∝ sin(phi), Omega_y ∝ cos(phi) (derived, not assumed).
- Why the problem is hard: a sphere-wall geometry without axisymmetry, fields that are not uniform and turn with position, slip conditions that need second derivatives of the surface temperature, and gaps down to 0.1a.

## 3. The creep cell and the thermophoretic trap (written in full; closed forms)
This section gives the physics before the heavy analysis, so the reader knows what the exact theory must decide.
3.1 Drift of a particle far from the wall
- For an isolated sphere in a harmonic field, the l = 1 surface projection is exactly the centre gradient. So U_TP = -U_ref F exp(-kz)(cos kx, -sin kx), exact for any ka. The derivation of F with thermal stress slip is in Appendix A.
- In the creep cell, the Faxén law U = u + (a^2/6) lap(u). Since lap(u) = grad(p)/mu and p is harmonic, the correction is divergence-free.
3.2 Stream function, trap and deposition footprint
- The point-particle drift has the stream function Psi = U_ref [exp(-kz) cos(kx)(beta z + F/k) + G x].
- Its fixed points: the centre at kz_c = 1 - F/beta, the saddles, and the trapped region. Small-orbit period t_orb = 2 pi exp(1 - F/beta)/(beta k U_ref), from the Jacobian at the centre (the orbit frequency is beta exp(-k z_c) k U_ref). Critical settling G_c = beta exp(F/beta - 1). Smallest heater amplitude A_min.
- Arch trajectories outside the trap; the deposition footprint on the cold halves, and the hot halves kept clean. The landing position follows in closed form from Psi = const.
3.3 What finite size can and cannot change
- The exact system has the form xdot = U_ref f_x(H) cos kx, hdot = U_ref [f_z(H) sin kx - G m(H)].
- Without gravity it has the first integral cos(kx) exp(∫ k f_x/f_z dh). The reason is the reversibility under x -> -x, t -> -t, which comes from the heater's mirror symmetry about its T0 lines. Every trapped orbit is therefore closed for any ka and H. Finite size moves the centre (f_x = 0) and reshapes the trap but cannot empty it.
- With gravity the centre becomes a focus with trace G d/dh ln(f_z/m) at h*. Particles accumulate at a levitated point when f_z/m decreases with height and escape when it increases. The hydrodynamic hindrance of normal motion largely cancels in f_z/m, so the sign is set mainly by the thermal wall reflections and by ka. These are the quantities the exact theory computes.

## 4. Exact solution by multipoles and wall reflections (written in full)
4.1 Temperature
- The exact solid-harmonic expansion of T_inf about the centre (the null vector (i, 0, -1)), with the projection onto P_n^m cos(m varphi) by Laplace's integral, the sign convention checked. Interior and exterior multipoles. The opposite-sign image at the mirror point, re-expanded about the centre by the axial translation theorem, which keeps m. One linear system per m. Only m = 0, 1 and 2 enter (m = 2 through the thermal stress slip and the tangential gradients); this is checked in the code.
- The surface temperature and its first and second tangential and normal derivatives, as input to the slip.
4.2 Flow
- Lamb's general solution about the centre, for the modes m = 0 and 1 that carry force and torque, plus the higher m that the slip generates. The wall reflection of each mode is written as a Hankel integral of order m (the rigid-wall form, as in the coated-wall paper) and made to cancel on z = 0. The creep cell is expanded about the centre as a regular Stokes field. Collocation or Galerkin projection on the sphere at truncation order N.
- Force and torque from the n = 1 Lamb harmonics. The 3x3 resistance system for (U_x, U_z, Omega_y). Extraction of f_x, f_z, f_Omega and m(H).
4.3 Algorithm, convergence and limits
- Algorithm environment: the steps from the parameters to the mobility functions to the trajectories. Cost per point, and convergence in N (to 1e-6 at H >= 1.1, and to the stated tolerance at H = 1.05).
- Limits used as tests: H -> infinity (Brock, with Li & Keh's thermal stress slip; Faxén); ka -> 0 (uniform-gradient wall corrections, Keh & Chen 2003 and Chen 1999, by reflections and collocation); C_s = 0 with C_sw nonzero (a sphere carried by the creep cell); hydrodynamics alone (Brenner 1961; Goldman, Cox & Brenner 1967); the exact phase dependence; the first integral at G = 0.
- A reciprocal-theorem check on the force from the creep cell, as an independent route.

## 5. Results and discussion (written in full)
5.1 Parameters, validation and convergence
- Table 2: the parameters of the computations (from Table 1).
- Fig. V1: validation. (a) The ka -> 0 limit against Keh & Chen (2003) and Chen (1999), with values read or recomputed by reflections; (b) the H -> infinity limit, with the exact f_x and f_z approaching the Brock and Faxén values for ka = 0.1 to 1.
- A convergence table (in the body or in Appendix B).
5.2 Mobility functions: where size and wall matter
- Parametric figures P1 to P4 and P8 (below), each followed by a discussion of the mechanism: the thermal reflection, which feeds curvature into l = 1; the hydrodynamic hindrance; creep advection against phoresis; the sign of rotation (rolling or anti-rolling).
5.3 Trapping, landing and sorting over a heater array
- Fig. T1: the flow and trajectory field in four panels: the point particle at G = 0; the exact result at G = 0 (closed orbits, moved centre); the exact result at G = 0.2 (focus, spirals); the exact result at G above G_c (all deposit). Silica, a = 2.5 um, period 100 um.
- Parametric figures P5 to P7: trap height, focus rate and critical settling.
- Fig. D1: deposition maps. The landing phase against the starting phase and height for three materials; the deposited fraction on the hot and cold halves.
- Fig. S1: the design and sorting map. Particle radius (0.5 to 5 um) against heater amplitude A (0.01 to 10 K), with regions trapped and attracted, trapped and repelled (leaking), and deposited, for PSL and silica over a 100 um array. Boundaries from the exact G_c and trace.
- The Brownian leakage time against the focus contraction time, and the smallest particle the trap holds.
- Limitations and sensitivity: beta (accommodation), C_h, an insulated wall, finite stripe length, and higher temperature amplitudes.

## 6. Conclusion (guide bullets)
- The two creep flows; trap height and G_c in closed form; exact closure without gravity; the focus criterion; the design rule with numbers; deposition and sorting; limitations; extensions (two-dimensional heater lattices, time-modulated heaters for pumping, porous or coated heaters, two particles).

## Appendices (mathematics only)
- A. The isolated sphere with thermal stress slip in a harmonic field; the solid-harmonic expansion; translation theorems; the thermal linear system.
- B. Wall reflections of the Lamb modes (Hankel integrals of order m), the expansion of the creep cell, the collocation system, and the convergence data.

---

## Creative angles (for approval)
1. Exact closure from the heater's symmetry. The first integral at G = 0 shows that no amount of wall interaction can empty the trap. Only gravity, or another effect that breaks the x -> -x, t -> -t reversibility, can make particles accumulate or escape. This is checked numerically against the exact mobility functions.
2. A focus criterion in closed form. The trace G d/dh ln(f_z/m) at the centre gives accumulation or escape with no trajectory computation. It is plotted as a map over (ka, kappa) and verified against integrated trajectories. Because the hydrodynamic hindrance cancels in f_z/m, this criterion isolates the thermal wall reflection, the effect the paper set out to measure.
3. Collapse and design. The trap height, G_c and A_min collapse onto the single variable F/beta for all materials and sizes at the point-particle level. The exact theory shows how far the data leave this master curve as ka and 1/H grow. Inverted, the curve gives a design rule: which heater period and amplitude levitate, sort or land a given particle.

## Parametric figures (at least 6; each varies one parameter on the x-axis with a family of curves)
Fixed defaults unless stated: kappa = 53 (silica), Kn = 0.03, beta = 1, C_h from Li & Keh (2017), phi as in the mobility functions. Curve values are spread so that every curve is visible; this is checked with `rp.py curves`.
- P1. f_x/f_x^point against H (1.05 to 30, log axis). Curves ka = 0.05, 0.2, 0.5, 1.0. Claim: the departure from point-particle drift grows with ka and with proximity to the wall.
- P2. f_z/f_z^point against H, same curves. Claim: the normal lift is changed differently from the lateral drift, which moves the trap.
- P3. f_Omega against H. Curves kappa = 0.5, 5.7, 53, 1000 at ka = 0.3. Claim: the rotation changes sign with conductivity (rolling against anti-rolling).
- P4. f_x at H = 3 against kappa (0.1 to 1e4, log axis). Curves Kn = 0.01, 0.03, 0.1. Claim: near the wall, the lateral drift reverses from toward the cold side to toward the hot side as the creep cell overtakes phoresis. Gives the reversal conductivity.
- P5. Exact trap-centre height k h* against ka (0.02 to 1, log axis). Curves kappa = 0.5, 5.7, 53, 1000. Dashed: the point-particle value 1 - F/beta. Claim: finite size moves the trap, by an amount that can reach (to be computed).
- P6. Focus rate (trace / orbit frequency) against ka. Curves kappa = 0.5, 5.7, 53, 1000 at G = 0.2. Claim: the sign gives accumulation or escape, and where it changes.
- P7. G_c against ka. Curves Kn = 0.01, 0.03, 0.1 (silica). Claim: the largest particle that can be held, and its size dependence beyond the point-particle law.
- P8. f_x and f_z against Kn (0.005 to 0.14). Curves C_h = 0 and the Li & Keh value for kappa = 5.7 and 53. Claim: the size of the effect of thermal stress slip near the wall.

Other figures: Fig. 1 schematic (a cut-away perspective of the heater stripes with the sphere, a faint creep cell and the symbols only); Fig. V1 validation; Fig. T1 trajectories (four panels); Fig. D1 deposition maps; Fig. S1 design and sorting map. Tables: Table 1 realistic range; Table 2 computational parameters; a convergence table.
