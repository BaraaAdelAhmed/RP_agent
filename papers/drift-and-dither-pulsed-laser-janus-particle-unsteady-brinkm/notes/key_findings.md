# Key findings (1st draft) — shown in blue with \finding{...}; switch off with \showfindingsfalse in main.tex

1. **Stirring outlives swimming** (Sec. 5.1, `sections/medium.tex`). The force-free stresslet mode is not filtered by
   particle inertia, and the thinning oscillating viscous layer (thickness ~ omega^{-1/2}) compensates the thermal
   filter: at Omega_T = 10 a silica particle keeps 0.76 of its steady stresslet while the dither is 0.09 of the drift.
   Support: Stokes (1851) oscillating viscous layer [stokes1851effect]; unsteady squirmer of Wang and Ardekani (2012)
   [wang2012unsteady].
2. **Effusivity ratio sets the high-frequency thermal response** (Sec. 3.1, `sections/analysis.tex`, Eq. cnhigh). At
   high frequency the cap heat is shared between particle and medium in proportion to k/sqrt(alpha), so material enters
   only through kappa/sqrt(gamma). Support: classical periodic-conduction result (Carslaw and Jaeger); no DOI-bearing
   entry found, so the text carries \TODO{supporting reference needed}.
3. **Puller–pusher alternation of conducting particles** (Sec. 5.1, `sections/medium.tex`, Fig. map). For kappa above
   about 6 (liquid, gamma = 2.6 kappa) fluid inertia amplifies the stress dipole; with beta > 0.28 (kappa = 300) the
   particle is a pusher for a fraction 0.41 of each cycle although its mean dipole is a puller's; Brinkman screening
   suppresses the regime (kappa above about 20 at lambda = 3). Support: puller/pusher hydrodynamics
   [lauga2009hydrodynamics, ishikawa2006hydrodynamic].
