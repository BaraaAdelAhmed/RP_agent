# Changes of behaviour (2nd draft, Stage 4b)

Source: `rp.py curves` on `figures/data/*.csv` (all figure scripts save their data), plus root finding with the solver
(`code/quoted.py`, `code/arrest.py`, `code/regime.py`) and the far-field solution (`code/reflections.py`). Positions
from the curve tool were checked against brentq on the solver at default N (they agree to the 3–4 digits shown);
the default N has error below 3e-8 (fig:convergence), far below the spacing of any root, so no root is a truncation
artefact. Features of the convergence curves themselves (round-off floor ~1e-12) were ignored.

| Figure / curve | Kind | Exact location and dependence | Verified | Mechanism | Stated in manuscript |
|---|---|---|---|---|---|
| fig:kp_ab(b), fig:ct_ab(b), fig:d_ab(b), fig:thick(b), fig:sigma_ab(b), fig:cmw_ab(b), fig:separation(a) | sign change of U (arrest) | reference coating a/b = 0.958; k*=100: 0.875; Ct*=0: 0.746, 0.02: 0.786, 0.1: 0.893; d/a = 0.3: 0.970; kc*=0.01: 0.942; σ=1.5: 0.893, 2: 0.836; Cmw*=0: 0.871, 0.05: 0.922 | brentq on solver; Table equilibrium | creep along the warmed coating drives a counter-flow whose strength grows faster than the thermophoretic drive as the gap closes; stable since dU/d(a/b) < 0 | Sec. arrest, Table equilibrium, abstract, conclusion, contribution 1 |
| fig:kp(b), fig:ct(b), fig:d(b), fig:kc(b), fig:cmw(b), old Fig. 12 (σ) | sign change vs a parameter | k* = 30.85, 11.34, 6.22 (a/b = 0.9, 0.95, 0.99); Ct* = 0.0276, 0.107, 0.182, 0.309 (a/b = 0.8–0.99); d/a = 0.112 (0.99); kc* = 0.050, 0.408 (0.95, 0.99); Cmw* = 0.027, 0.087, 0.177; σ = 1.45, 1.07, 0.72 | brentq; macros \valKsRoot…, \valCtRoot…, \valSigRoot… | same as above; the threshold falls as the particle nears the wall | results text of each figure |
| fig:regime | boundary of the arrest region | arrest only right of k*(1−Ct*) = 1; slip-range arrest for k* ≥ 3.2 (coating), 4.6 (deposit), radius ≥ 1.1 / 2.0 µm; bare wall: none (0 of 325) | 325-point grids with consistent scaling, cached | arrest needs a coating that slows the particle, i.e. a conducting particle | Sec. arrest, caption, abstract, conclusion, contribution 1 |
| all walls | switch accelerate ↔ slow | exactly k*(1−Ct*) = 1 (R1 = 0), all a/b, all walls (10⁻¹⁴) | test_thermally_neutral_particle | particle does not disturb the temperature field | Eq. iso_R1, results fig:kp, abstract, conclusion, contribution 2 |
| fig:kp(a) | maximum over k* | k* = 1.73 (a/b=0.5) → 0.71 (0.99); at the neutral value 1/(1−Ct*) when a/b = 0.639 | minimize_scalar (\valKsMax…) | thermal reflection (a/b)³ favours conducting, creep/jump (a/b)⁴ favours poorly conducting particles; both ∝ R1 | results fig:kp (new in 2nd draft) |
| fig:kp_ab(a), fig:ct_ab(a) | crossings at small a/b | k* pairs: 0.473 (0.1/10), 0.323 (1/10), 0.122 (10/100); Ct* pairs 0.04–0.15 | one-reflection solution gives 0.42, 0.30, 0.121 | same competition of cubic thermal and quartic creep terms | results fig:kp (added) |
| fig:ct_ab(b), fig:sigma_ab(b), fig:cmw_ab(b), fig:kp_ab(b) | minimum near contact | a/b ≈ 0.93–0.99 (e.g. Ct*=0: 0.931, −0.446; k*=100: 0.987, −0.299) | solver at N=100 (budget 3e-8) | viscous gap resistance ~ ln(gap) and 1/gap slows all motion as contact approaches, so U → 0 from below | results fig:ct_ab (minimum and rise toward zero) |
| fig:d_ab, fig:d | saturation in d | change ≤ 0.011 between d/a = 1 and 10; overlap of d/a = 0.3 and 1 | Eq. Phi: tanh(τd) → 1 for τd ≳ 2 with τ ~ 1/a | disturbance decays over ~a inside the coating | results fig:d, abstract (Result 3), conclusion, contribution 3 |
| fig:thick | limits | kc* = 10 ≈ bare (isothermal); kc* = 0.1 ≈ 0.01 (insulated) | Eq. Phi limits | reflection factor between ±1 | results fig:thick |
| fig:cmw_ab(a), fig:cmw(a) | bare-wall sign change | Cmw*=0: a/b = 0.981; Cmw* = 0.0067 at a/b = 0.99 (with Ctw* = 0.2) | brentq (\valCmwUncRoot) | no-slip wall with strong jump-driven creep: inconsistent coefficients (Ctw ≠ 0 with Cmw = 0) | results fig:cmw_ab ("continuum model doubtful"); arrest section explains why consistent coefficients give no bare-wall arrest |
| fig:stream | topology | stagnation point at z = valStagCoat·a (k*=10 coated); dividing streamline heights | field computation | creep toward warm spot under particle | results fig:stream, conclusion (mechanism) |

Consistency review: abstract, keywords, contributions, results, captions, Table equilibrium, regime map and conclusion
now state the same conditions for the arrest (consistent scaling; bare wall none; coating and deposit sizes and gaps)
and the same neutral value. The 1st-draft statement "no arrest near the uncoated wall within the model's range" was
replaced by the qualified statement with consistent coefficients, since a bare no-slip wall with Ctw* = 0.2 reverses
at a/b = 0.981.
