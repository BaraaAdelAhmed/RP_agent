# The five strongest points (draft 2)

Ranked by how much each sets the paper apart. Each point survived the referee review in `notes/referee_report.md`.

## 1. A heater array traps aerosol particles with its own thermal creep

**Statement.** The thermal creep that a periodically heated wall drives in the gas forms closed cells. Together
with the particle's thermophoresis these cells hold a particle at the height kh = 1 - F/β, above the lines where the
wall is at T0. The trap holds particles up to the settling ratio G_c, with G_c^pt = β e^{F/β - 1}. On a 100 μm array
amplitudes of 0.07 K (PSL) and 0.18 K (silica) trap 1 μm particles (`\valAcritPslOne`, `\valAcritSilicaOne`).

**Evidence.** Eqs. (point model, eq:orbit_time) in Sec. 3; Figs. P5, T1; Tables T4 and T5 (design amplitudes for
periods of 50 to 200 μm).

**Why new.** Wall studies of thermophoresis treat a uniform gradient and a wall without creep. Examples are
Keh and Chang (2006) near an isothermal wall and Chang and Keh (2012) with thermal stress slip. Studies of thermophoresis in
confinement, such as Li and Keh (2017) in a cavity, also take a uniform imposed gradient. In those settings creep only shifts
the drift velocity and cannot trap. The scoop check (December 2026) found no study of a periodically heated wall.

**Why it matters.** It gives a passive, electrode-free way to hold, sort and place micrometre aerosol particles at
amplitudes well below a kelvin for micrometre particles.

## 2. The trap collects particles for every material, and without gravity its orbits stay closed at any size

**Statement.** The phase structure gives a first integral, so without gravity the trapped orbits are closed for any
size and gap, as for reversible systems (Roberts and Quispel 1992). With gravity the trap is a focus whose stability
follows from the mobility functions alone, through eq:trace. The focus attracts for all four conductivities, all 18
sizes and all three Knudsen numbers computed. The reason is that the wall hinders settling (M grows with height,
Brenner 1961) more than it hinders thermophoresis. Particles therefore collect at one point instead of circulating.

**Evidence.** eq:first_integral, eq:trace; Figs. P6, N1(a), T1(b, c); Table T4 (focus rates all negative).

**Why new.** For a point particle the focus is neutral to leading order; its sign comes from finite-size wall
hindrance, which only an exact solution can compute.

**Why it matters.** It decides whether the device collects particles or loses them, and the criterion transfers to
any phoretic trap near a wall.

## 3. Particles too heavy for the trap are levitated above the hot lines

**Statement.** Above the hot lines a force-free phoretic particle is hindered by the wall far less than a settling
particle. As a result f_z/M grows toward the wall, and particles with G_c < G < G_ℓ are held at a stable node close to
the wall, an equilibrium that a point particle cannot have. For the design PSL particle G_ℓ = 2.38 against G_c = 0.58.
The band ends continuously for PSL and through a fold with bistability for silica. The band survives when gaps below
0.1a or 0.2a are excluded: G_ℓ = 1.68 and 1.30, still above G_c.

**Evidence.** eq:hot_line; Figs. N1(b), N2, T1(d), D1(b); Table T4; cut-off check (Sec. 5.3).

**Why new.** The contrast between force-free and forced wall hindrance is classical: wall corrections decay as
(a/h)^3 against a/h (Keh and Anderson 1985). Here it creates a new equilibrium.

**Why it matters.** It extends the range of particle weights the array can hold by a factor of about four, and
levitated particles sit a few micrometres above the heater, where they can be sampled or deposited on command.

## 4. An exact slip-flow solution for any size and gap, with exponential convergence of known rate

**Statement.** Temperature jump, frictional slip, thermal creep and thermal stress slip are solved exactly. The
temperature uses multipoles with exact images; the motion uses the reciprocal theorem with Blake-ring resistance
problems. The solution is validated against Brenner, Keh and Chang, Lorentz's far-field reflection and an independent
Hankel-transform solver. The thermal truncation error decays as ρ^{2N}, with ρ = H - √(H²-1), and the flow error decays
exponentially in the number of rings. Benchmark values are tabulated.

**Evidence.** Sec. 4; Fig. 2 (validation); new convergence figure; Tables 2 and 3.

**Why new.** Earlier exact wall solutions for thermophoresis are for a uniform gradient, and none include wall creep
of a periodic field together with thermal stress slip.

**Why it matters.** Other methods can be tested against the benchmark table, and the convergence rate tells a user
how to choose truncations at any gap.

## 5. Design rules for real heaters: amplitude, sorting by conductivity, and the smoothness of the wall temperature

**Statement.** The design amplitude falls in proportion to the heater period (Table T5). The landing side follows
the sign of F: insulators land on the cold stripes, while conductors with F < 0 land partly on the hot stripes, which
allows sorting. For a heater with sharp temperature steps every harmonic drives a creep cell as strong as the
fundamental, and the trap height obeys Z_c = (1 - F/β) tanh(Z_c + kδ) (eq:square). The wall temperature must therefore
be smoothed over about a sixth of the period (kδ ≳ 1) for the computed trap heights to hold.

**Evidence.** Fig. D1, S1; Table T5; eq:square with code/sensitivity.py.

**Why new.** No prior work gives operating conditions for thermophoretic traps above heater arrays. The square-wave
result runs against the common assumption that higher harmonics only add small corrections.

**Why it matters.** These are conditions a device designer can apply directly: amplitude, period and passivation
thickness.
