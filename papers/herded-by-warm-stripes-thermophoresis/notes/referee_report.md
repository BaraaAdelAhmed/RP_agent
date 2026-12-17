# Referee report, second draft

Manuscript: "Thermophoretic trapping of a spherical aerosol above a micro-heater array" (title of draft 1; the
new title is set in Stage 3 and listed at the end of this file).

The review was done as an independent referee would do it. I re-derived the classical limits and evaluated them
with scripts written for this review, not with the paper's tests. The scripts are in `notes/checks/`, and their
outputs sit next to them as `*_out.json`.

## Summary of the submission

The paper computes the slip-flow motion of a heat-conducting aerosol sphere above an isothermal wall whose
temperature varies sinusoidally, including the thermal creep along the wall. It combines a multipole thermal
solution, which uses exact images, with a reciprocal-theorem flow solution built on three auxiliary Navier-slip
resistance problems. It then reduces the motion to a planar dynamical system. The main claims are:

- the creep cell gives a trap at height 1 - F/beta;
- the focus attracts for all materials;
- a hot-line levitation band exists between G_c and G_l;
- the trap rises with particle size;
- the landing side depends on F.

## Independent checks

| Check | How | Result | Verdict |
|---|---|---|---|
| Far-field settling mobility (Lorentz reflection, slip sphere) | `far_field.py`: 1 - M against (9/8)(a/h)(1+2λ)/(1+3λ) for Kn = 0.01, 0.03, 0.1 | Coefficient 1.12493 at H = 80, against 9/8. Relative error about 1e-3 at H = 20 (the expected O((a/h)^3) remainder). | pass |
| Faxén law of the creep cell, slip sphere | `faxen_slip.py`: (f - point)/((ka)²e^{-kh}/3) at H = 40, 60 | Ratio to the no-slip value: 0.938 (Kn 0.03) and 0.819 (Kn 0.1), against 1/(1+2λ) = 0.936 and 0.814 | pass. The text stated the no-slip factor for the slip sphere (fixed, item 1). |
| Faxén coefficient, no-slip sphere, against H | `faxen_noslip_decay.py`, ka = 0.1 and 0.2, H = 10 to 80 | 0.86 to 1.00. It approaches 1 as H grows, consistent with a wall correction to the (ka)² term. The (ka)² term itself is below 0.4 per cent of the motion, so the deficit is below 1e-4 of the mobility functions. | pass, no effect on any result |
| Convergence rates | new `figure_src/fig_convergence.py` | Drag error against Brenner decays exponentially in N_r down to a plateau of 1e-8. The thermal truncation error decays at 2 arccosh(H)/ln 10 decades per multipole: measured 0.34, 0.55, 1.18 at H = 1.05, 1.2, 2, against 0.28, 0.54, 1.14 predicted from the bispherical decay ratio. | pass. Now a figure (item 5). |
| Brock factor and its thermal-stress extension | `check_formulae.py` (draft 1) and `ch_square.py` | F reproduces Brock for C_h = 0. Zero of F at κ = 66 (C_h = 3), 20 (C_h = 4.5), none for C_h ≤ 1.5. | pass. Sensitivity was missing (item 3). |
| Heater harmonics | `code/sensitivity.py` (closed form checked against the harmonic sum to 1e-10) | For a square wave the trap height obeys Z_c = (1 - F/β) tanh(Z_c + kδ) and goes to the wall as kδ → 0 | the draft's claim was wrong (item 2) |
| Levitation limit against the gap cut-off | `Mobility.Glev(gap_min)` | PSL: G_ℓ = 2.38, 2.09, 1.68, 1.30 for cut-offs 0.03, 0.05, 0.1, 0.2. κ = 0.5: 4.45 to 2.92. Silica: 0.54 to 0.51. All above G_c. | qualitative claim robust, value not (item 4) |
| Brownian spread at the hot-line node | linearisation at (π/2, Z_e), design PSL, A = 1 K | rms 0.27 μm sideways, 0.18 μm in height, for a gap of 3.5 μm | negligible (item 6) |
| Physical soundness | signs, reciprocity, linearity in β, symmetry of the phase structure; tests re-run | all tests pass. The trap and levitation mechanisms follow from the point model and survive the exact solution. | pass |
| Realistic parameters | `notes/realistic_range_tables.md` against air at 300 K, periods 50 to 200 μm, A ≤ 10 K, a = 0.5 to 5 μm | Kn 0.014 to 0.14, Re_p ≤ 0.025, buoyancy forcing ≤ 1e-3 of creep, Brownian Pe 2300 to 25000 at A = 1 K (recorded values) | pass |
| Scoop check (Dec 2026) | `rp.py search` (four queries, 2025 onward) and a web search | Nothing on a sphere above a periodically heated wall with wall creep. The nearest recent work is on thermophoresis in channels and on plasmonic traps. | novelty stands |
| Number consistency | every number in the text is a `\val` macro; `rp.py numbers` and `rp.py build` | see the draft-2 report for the build result | pass |
| Reproducibility | `pipeline.txt` regenerates every figure and number; tests run first | REPRODUCED (see draft2_report.md) | pass |

## Comments to the authors

| # | Severity | Comment | Fix | Response |
|---|---|---|---|---|
| 1 | major | Sec. 5 (discussion of Figs. 4 and 5) states that the Faxén correction is (ka)²/3·e^{-kh}. For a slip sphere it is (ka)²/[3(1+2λ)]·e^{-kh}. | Corrected the sentence and stated the check (H = 40 and 60, Kn = 0.03 and 0.1). | Fixed in results.tex. |
| 2 | major | The limitations paragraph claimed that the third heater harmonic perturbs the trap only weakly. Creep and thermophoresis are proportional to the wall gradient, so every harmonic of a square wave drives a creep cell as strong as the fundamental's. For a sharp profile the trap moves to the wall. | Derived the closed form Z_c = (1 - F/β) tanh(Z_c + kδ) for a square wave buried a depth δ in a conducting substrate (new eq:square). Quantified PSL and κ = 0.5. Stated the design rule kδ ≳ 1 (smoothing over a sixth of the period). | New paragraph in Sec. 5.3, new script code/sensitivity.py. This adds a design condition to the application, and it is listed among the strongest points. |
| 3 | major | C_h and β are said to be uncertain, but the consequence is not quantified. | Added F for C_h = 0, 1.5, 4.5 for PSL and silica, and the conductivity at which F = 0. The landing side of conductors is stated as conditional on C_h. | Fixed, Sec. 5.3. |
| 4 | major | The PSL levitation limit is attained at the gap cut-off. How sensitive is it? | Added G_ℓ for cut-offs 0.1a and 0.2a for PSL and κ = 0.5, all above G_c. | Fixed, Sec. 5.3. |
| 5 | major | Convergence is shown only by one refinement step (Table 2). A referee wants observed rates. | New figure: error against N_r (exact Brenner reference) and against N, with the bispherical rate 2 arccosh H overlaid. | New figure in Sec. 4, with the rates quoted. |
| 6 | minor | Brownian motion is estimated only at the focus. The hot-line node sits much closer to the wall. | Added the rms spread at the node and the gap. | Fixed, Sec. 5.3. |
| 7 | minor | The flow field that carries the particle is never shown. Readers need to see how the sphere modifies the creep cell. | Streamline figure, four panels (Stage 4). | Done in Stage 4. |
| 8 | minor | The regimes (trapped, levitated, deposited) are spread over several figures. | Regime map in (ka, G) (Stage 4). | Done in Stage 4. |
| 9 | minor | No comparison with an experiment. | No experiment exists for this configuration (scoop check). The paper compares with the published wall corrections of Keh and Chang (Fig. 2) and with an independent Hankel-transform solver. The asymptotic overlay against Lorentz's reflection result is added in Stage 4. | Stated in the report. An experiment remains for future work. |
| 10 | minor | The reference goldman1967slow is in the bibliography but not cited. | Cite it at the parallel-drag test (Stage 5). | Done in Stage 5. |

## Verdict

First pass: major revision (items 1 to 5). After the fixes above, minor revision; items 7 to 10 are done in later
stages. On the second pass every claim in the abstract has a figure, a table or an equation behind it, and the
corrections do not change any of the five findings. The square-wave result narrows the application: the heater
temperature must be smoothed over about a sixth of the period.

Final verdict: accept with minor revision.

## Title

Old title (draft 1): "Thermophoretic trapping of a spherical aerosol above a micro-heater array".
New title: see Stage 3 in `notes/draft2_report.md`.
