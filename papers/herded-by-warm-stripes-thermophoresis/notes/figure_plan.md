# Figure plan (draft 2, Stage 4)

## Inventory

| Figure | Varies | Fixed | Quantity | Claim it supports | Weakness found | Action |
|---|---|---|---|---|---|---|
| 1 schematic | n/a | n/a | geometry, wall temperature, creep cell | the setting | none in draft 1 (redrawn then: few colours, no conditions or equations) | kept |
| C1 convergence (new) | N_r; N | PSL, ka 0.2, Kn 0.03 | drag error, change of f | exponential convergence, bispherical rate (point 4) | n/a | new |
| V1 validation | kh, H | ka → 0; β = 0 | wall corrections; thermal part | agreement with Keh and Chang and two independent solvers (published-data comparison) | none | kept |
| F1 thermal lines | n/a | ka 0.5, H 1.5, κ 0.5 and 53 | isotherms, heat-flux lines | the particle distorts the temperature over about a radius | no saved csv (npz instead) | kept |
| L1 streamlines (new) | κ; phase | ka 0.3, Kn 0.03, β 1 | gas streamlines relative to the particle, speed | how the sphere sits in the creep cell at the trap, and how it is pushed off the wall above the hot line | n/a | new |
| P1 lateral mobility | kh; gap | PSL, Kn 0.03, four ka | f_x and its departure | the trap rises with size (point 1) | none | kept |
| P2 normal mobility | kh; gap | as P1 | f_z and its departure | squeeze-film hindrance | none | kept |
| P3 rotation | gap | ka 0.3, four κ | f_Ω | sign reversal for κ = 0.5 | none | kept; reversal now located exactly |
| P4 conductivity | κ | H 3, ka 0.2, four β | f_x and its departure | reversal conductivity 2.4; creep part independent of κ | none | kept |
| P8 stress slip | Kn | H 1.5, ka 0.2, PSL and silica | f_x, f_z with C_h = 0, 3 | role of thermal stress slip | none | kept |
| N1 settling | gap; H | three Kn; four κ | M, f_z/M, H(1 - M) | why the focus attracts and why levitation exists (points 2, 3) | no asymptotic overlay | panel (c) added: far-field approach to Lorentz; lubrication limit in (a) |
| P5 trap height | ka | four κ | kh* | trap rises with size (point 1) | none | kept |
| P6 focus rate | ka | four κ, G = 0.2 | tr J/√det J | the focus attracts for all (point 2) | minima not discussed | minima located and explained in the text |
| P7 G_c and G_ℓ | ka | four κ | G_c, G_ℓ | levitation band (point 3) | none | kept |
| N2 bifurcation | G/G_c | PSL, silica, ka 0.157 | equilibrium heights | continuous end and fold (point 3) | none | kept |
| T1 trajectories | n/a | design PSL | paths | closed orbits, spirals, deposition | no csv | kept |
| D1 deposition | release phase; G | three κ | landing phase, fractions | landing side follows F (point 5) | D1(b) on 21 points (each a count of released particles) | kept; values quoted only at the computed G |
| S1 design map | radius | 100 μm array, PSL and silica | A_c, A_ℓ | operating conditions; this is the regime map (trapped / levitated / deposited) in physical variables | none | kept as the regime map |

There are seven parametric figures of the main outputs (f_x, f_z, trap height, focus rate, G_c and G_ℓ) against
their main parameters: P1, P2, P4, P5, P6, P7 and P8. That meets the minimum of six.

## Gaps and decisions

- Streamlines: added as L1, four panels, computed from the paper's own solution. I extended the direct collocation of
  `code/direct.py` to the azimuthal modes m ≥ 2, which carry no force or torque but do enter the flow field, and summed
  modes 0 to 8 plus the creep cell. Impermeability on the surface is checked to the recorded level. The panels give
  two contrasts: an insulator against a conductor (κ = 2 and 53), and a particle at rest at the trap centre against
  one pushed off the wall above the hot line.
- Error analysis: C1, on log axes with the observed rates. The thermal rate is compared with the bispherical
  prediction χ^{2N}.
- Regime map: S1 already divides the (radius, amplitude) plane into trapped, levitated and deposited regions for
  both materials. A second map in (ka, G) would repeat P7, which shows the same boundaries G_c and G_ℓ against ka.
  No new figure.
- Asymptotic against exact: point-model overlays already appear in P1, P2, P4, P5 and P7. N1 now also has the
  lubrication limit and the far-field Lorentz limit.
- Comparison with published data: V1 (Keh and Chang 2006). No experiment exists for this configuration (scoop check,
  December 2026).
- Creative angle: the square-wave closed form (eq:square) is a design result. It is stated in the text with its
  numbers rather than plotted, because a single equation covers every material.
- Schematic: reviewed. It already follows §5. No change.

## Budget

18 figures. No figure was removed, because each supports a different claim. N1 grew from two panels to three
instead of adding a separate asymptotics figure.
