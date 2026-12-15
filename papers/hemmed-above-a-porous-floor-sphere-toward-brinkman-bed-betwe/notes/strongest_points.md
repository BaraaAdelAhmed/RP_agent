# The 5 strongest points (ranked)

Every point survived the referee review (`notes/referee_report.md`). Numbers are from the reproduced build.

## 1. Isothermal side walls speed the final approach to a porous collector by screening the bed creep that opposes it

- **Sentence:** Near the bed, a narrow channel deposits faster than an open bed (U* = 0.665 for h1 = h2 = 1.5 against 0.616 without walls at δ = 0.05; 0.746 against 0.720 at δ = 0.2). The isothermal walls absorb the temperature disturbance that the sphere spreads along the bed surface, which cuts the opposing bed creep from C_s^b U_b* = −0.109 to −0.070. The wall factor exceeds one below δ ≈ 0.40.
- **Evidence:**
  - fig:p3 (a, b);
  - the U* split in sec:channel;
  - the interaction term (+0.053 at δ = 0.2, −0.001 at δ = 3).
- **New compared with prior work:**
  - Keh & Chen (2003) and Keh & Chang (2006) treat rigid walls only, with no porous floor and no bed creep.
  - Faltas et al. (2021) treat a porous floor only, with no walls.
  - The reversal of the wall effect, and its creep-screening mechanism, need both.
- **Why it matters:** For a thermophoretic sampler or a collector in a slot, the walls help exactly where capture is decided. Confinement corrections for the bed and the walls cannot simply be added near the bed.

## 2. Bed permeability and bed conductivity, not the particle, set the near-contact deposition velocity

- **Sentence:** At δ = 0.05 in the channel, U* is 0.310, 0.649 and 0.987 for α = 1000, 10 and 1. It is 0.376 against 0.817 for k_b* = 0.1 against 10 (0.540 against 0.853 at δ = 0.2). The far-field part is the exact image term 𝒜R/(4h³), whose relative error decays as h⁻³; near contact, a poorly conducting bed amplifies the opposing bed creep by the factor (1 + R).
- **Evidence:** fig:p1, fig:p2 and fig:asymptote; the U* split for k_b* in sec:bed.
- **New compared with prior work:**
  - Goren (1979): finite resistance of a permeable wall, hydrodynamics only.
  - Chen (1999) and Keh & Chang (2006): rigid planes.
  - The coupled thermal and hydrodynamic effect of a conducting Brinkman bed has not been quantified before.
- **Why it matters:** Collector design. A fine nanofibre mat (α ~ 10) doubles the final approach speed compared with a solid surface, and a conducting mat keeps it high.

## 3. Wall creep dominates transport away from the bed and can arrest deposition near the walls of wider channels; bed creep cannot arrest it

- **Sentence:**
  - On the axis of W = 4, wall creep with C_s^w = 1.17 raises U*_tot to 2.45 times the unbounded thermophoretic velocity.
  - In W = 6, particles closer to a wall than 1.33a (δ = 1) to 1.45a (δ = 3) are carried away from the bed once C_s^w exceeds 3.22 (δ = 1) or 1.61 (δ = 3).
  - Bed creep would need C_s^b = 9.2 to stop deposition at δ = 0.05.
- **Evidence:** fig:background, fig:p8, fig:arrest, fig:p7.
- **New compared with prior work:** Sharipov (1999) and Sone (2007) describe the creep circulation in closed channels. Its coupling to thermophoretic deposition onto a permeable floor that the flow can enter has not been treated.
- **Why it matters:** It explains why channel samplers deposit faster than the classical thermophoretic estimate, and when particles near the walls escape capture.

## 4. Admissibility bound on the stress-jump coefficient, β > −√γ

- **Sentence:** The long-wave friction of the stress-jump interface is α(√γ + β). Fitted coefficients with β ≤ −√γ make the problem ill-posed. As β approaches the bound, the near-contact velocity grows strongly (U* = 1.72 at β = −1 against 0.77 at β = 0).
- **Evidence:** app:fourier (toroidal denominator), `notes/checks/check_regular.py` and fig:p5p6 (a).
- **New compared with prior work:** Ochoa-Tapia & Whitaker (1995b) and Valdés-Parada et al. (2007) report fitted β of either sign without such a bound.
- **Why it matters:** Users of the stress-jump condition need a simple check before taking fitted values into confined geometries.

## 5. Exact 3D image system for a stress-jump Brinkman bed with bed creep, combined with collocation on the walls

- **Sentence:** Every Stokes multipole, point force and thermal multipole has an exact reflection at a conducting, stress-jump Brinkman bed with bed creep, reduced to one-dimensional Hankel integrals.
- **Validation:**
  - against an independent MFS solver: 6 × 10⁻⁸;
  - against Brenner's exact drag: 3 × 10⁻⁷;
  - against a reciprocal identity: 5 × 10⁻⁹;
  - resistance-matrix symmetry: 10⁻⁴.
- **Evidence:** sec:images, app:fourier, tab:validation, fig:convergence.
- **New compared with prior work:** Faltas et al. (2021) treat the axisymmetric case only; Blake (1971) treats the rigid plane only.
- **Why it matters:** It lets any number of rigid bodies be placed above a porous bed without discretising the bed.
