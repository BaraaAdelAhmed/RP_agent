# Stage 1: idea discussion (2026-12-16)

Source: `inputs/research_guide.md` (transcribed from the author's Claude Doc of 2026-12-11).

## The idea as it stands
A rigid aerosol sphere in the slip-flow regime (Kn = l/a up to about 0.1) sits above a plane wall whose temperature is T0 + A sin(kx). The gas temperature T0 + A sin(kx) exp(-kz) is harmonic, and its gradient turns with position. Far from the wall a sphere's thermophoretic velocity is Brock's mobility times the gradient at its centre, for any size, because the l = 1 surface projection of a harmonic field is the centre gradient. Near the wall, reflections bring the higher-degree parts of the field into l = 1, so the drift depends on ka and the sphere rotates. Contribution type: theoretical and semi-analytical (multipole collocation with exact wall images), with numerical evaluation in Python.

## Point 1: the wall itself drives a gas flow (missing from the guide)
The guide takes v = 0 on the wall. In the same slip-flow theory that gives thermal creep on the particle, a wall with a tangential temperature gradient also has thermal creep: the gas slides along the wall toward the hotter region with speed

    u_w = C_s,w nu (dT_w/dx) / T0 = C_s,w nu A k cos(kx) / T0,

with C_s,w of order 1 (about 1.0 to 1.2 for full accommodation). No mean free path enters, so this does not vanish as Kn -> 0 the way the jump and frictional slip do. Its size equals U_ref = C_s nu A k / T0, the velocity scale of the paper. For an insulating particle Brock's speed is about U_ref, and for a conducting particle it is smaller by about 2/(2 + kappa). The wall-driven flow is therefore of the same order as the thermophoresis, and larger for conducting particles.

The flow it drives in the half-space is the Stokes cell

    psi = U_w z exp(-kz) cos(kx),  u = U_w (1 - kz) exp(-kz) cos(kx),  w = U_w k z exp(-kz) sin(kx),

with U_w = C_s,w nu A k / T0. The gas converges along the wall onto the hot stripes, rises over them, and sinks over the cold lines. The horizontal velocity changes sign at kz = 1. Near the wall the gas pushes particles toward the hot stripes while thermophoresis pushes them toward the cold side, so the two compete. Away from the wall they act in the same direction.

Leaving this out would be a physical error that a referee from the rarefied-gas community (the Sone and Aoki school) would catch at once. Including it changes the paper for the better: the "herding" becomes the competition between two creep flows, one on the particle and one on the wall, and their ratio C_s,w/(C_s times the Brock factor) becomes a second steering parameter set by the particle's conductivity. On the method side, the wall boundary condition becomes an imposed slip u = u_w(x) on z = 0. Its undisturbed flow is the cell above, and the sphere's disturbance still satisfies no slip at the wall. So the hydrodynamic machinery is unchanged: the sphere sees an extra background flow, and the Faxén-type terms of that flow are exactly what the collocation captures.

## Point 2: the physical hook needs correcting
For an isolated sphere the velocity is -V_T grad T, where V_T is the Brock mobility. With T - T0 = Im[A exp(ik(x + iz))], the paths are the level curves of the harmonic conjugate, exp(-kz) cos(kx) = c. Each is an arch that leaves the wall in the hot half (0 < kx < pi), passes over the T0 line kx = 0 (or pi) at height -ln|c|/k, and comes down at the mirror point in the cold half. With no wall-driven flow and no gravity, every particle therefore deposits on the cold half, and the hot halves stay clean. Particles do not rise away over the cold lines: there the gas temperature increases with height, so thermophoresis pushes particles down onto the wall. "Herding" is still the right word, but the herd is driven onto the cold half of each period, and the wall-driven cell above can change where it lands.

## Point 3: a realistic range
For air at 300 K:

| Stripe period | U_ref (A = 1 K) | Rayleigh number (A = 10 K) | ka for a = 1 um / 5 um |
|---|---|---|---|
| 50 um | 7.4 mm/s | 5e-7 | 0.13 / 0.63 |
| 100 um | 3.7 mm/s | 4e-6 | 0.06 / 0.31 |
| 500 um | 0.74 mm/s | 5e-4 | 0.013 / 0.06 |
| 1 mm | 0.37 mm/s | 4e-3 | 0.006 / 0.03 |

The buoyancy-driven flow relative to the wall creep scales as g/(C_s nu^2 k^3). That ratio is 2e-2 at a 500 um period and 0.15 at 1 mm, so buoyancy can be neglected for micro-heater arrays with periods of about 500 um or less. For a = 5 um, settling (3 mm/s) is comparable to U_ref at a 500 um period and A = 1 K, so G = O(1) is reachable. The finite-size effect (ka of order 0.1 to 0.6) is large only for micro-patterned heaters with periods of 50 to 200 um. Those heater arrays are the natural application to name.

## Point 4: what a first-reflection estimate should check before the full build
The correction to "follow the local gradient" is of order (a/h)^3 in the thermal problem, times ka-dependent factors. For ka -> 0 the known parallel and normal wall results of Keh and Chen (2003) and Chen and Keh (1995) are recovered. The new content at finite ka is O(ka) and O((ka)^2) relative to these. This should be quantified early (Stage 4, first script) so the paper puts its weight where the effect is large.

## Questions for the author
1. Include thermal creep along the wall (recommended), with C_s,w as a parameter? Or keep the no-slip wall as an idealisation and state it as a limitation?
2. Target scale: micro-heater arrays (period 50 to 500 um) as the application, which justifies neglecting buoyancy and gives ka up to about 0.6?
3. Thermal stress slip on the particle: include it (as in the side-by-side paper) or leave it out?
4. Venue: Physics of Fluids (default), or J. Aerosol Sci.?

## Author's decisions (2026-12-16)
"include wall creep, micro-heater arrays, add thermal stress slip, generic journal. do the Realistic range, i want a top tier article with excellent application"

The realistic range is computed by `code/realistic_range.py` and written to `notes/realistic_range_tables.md`.
