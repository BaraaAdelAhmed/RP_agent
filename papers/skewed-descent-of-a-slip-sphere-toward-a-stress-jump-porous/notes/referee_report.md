# Referee report — 2nd draft

Manuscript: "Resistance and trajectories of the skewed descent of a slip droplet near a stress-jump porous layer"
(retitled in this draft; see `draft2_report.md`). Review of the 1st draft (snapshot `versions/v3`).

Severity: **fatal** (the result is wrong or unsupported), **major** (a claim needs new evidence or a change of
scope), **minor** (presentation, completeness).

## 1. Method sharpness

- *Independent re-derivation.* The normal and tangential reflection of a point force by the stress-jump Brinkman half-space
  was derived again with sympy (`notes/checks/check_reflection.py`, output `.out`). The derivation is separate from the
  paper's series. At a rigid wall it gives 6πw h = −9/8 (normal) and −9/16 (tangential) exactly. For the reference
  drop, the first-reflection estimate f⁽¹⁾ = f∞/(1 + 6π f∞ w) converges to the full solution as h⁻³ for f_n and for f_t,
  over beds with α = 1 and 10 and at the wall. The largest difference at ε = 10 is 1.6×10⁻⁴.
- *Convergence.* The paper already had convergence with N in Fig. 3(a): exponential down to ~10⁻⁸ at ε = 0.1, and a
  floor of ~10⁻⁴ at ε = 0.03 that is attributed to the collocation fit. It also had agreement of the two methods in
  Fig. 3(b) and the quadrature and collocation tests. The error budget in §4.3 is adequate: about 10⁻⁴ at ε_c and better
  than 10⁻⁶ for ε ≥ 0.1. The plotted curves come from splines with a leave-one-out error below the stated value.
- *Classical limits.* Brenner (exact, every digit), Goldman–Cox–Brenner, the unbounded slip-drop drag (round-off),
  first reflection at a wall and reciprocity were all recovered (Tables 2–3).
- *Behaviour changes.* Changes located by root finding on the sweep splines were re-checked by direct solves at two
  truncations (`notes/checks/check_behaviour.py`).

## 2–6. Issues

| # | Location | Issue and evidence | Severity | Response |
|---|---|---|---|---|
| M1 | §6.3, Figs. 9–12; all near-contact descent results | The cut-off ε_c = 0.03 lies below the continuum bound of the Brinkman model, η/α = 0.1 for the reference bed and 1 for α = 1. The landing angle depends on f_n/f_t at ε_c, so the main descent findings rest partly on clearances where the model is questionable. | major | The descent was recomputed with ε_c = 0.1 (`record_results.py: robustness`). The landing angle is 48° for α = 1 (48° before), 65° for the reference bed (67°) and 74° at the wall. The delay falls by 2 % for α = 1, 6 % for the reference bed and 14 % at the wall. Separability holds within 8 % (6 % before). A paragraph was added to the validity discussion in §6.3, and a sentence to the abstract and the conclusion. |
| M2 | §4.3 | The tangential (m = 1) reflection by the bed is new and was checked only by the agreement of the two solutions. Both solutions use the same Fourier factors, so a common error in the factors would go undetected. | major | A separate symbolic derivation of the point-force reflection (`code/first_reflection.py`, `notes/checks/check_reflection.py`) was added. Fig. 3(c) is new and shows h⁻³ convergence of the full solution to the first reflection, for f_n and f_t, at α = 1 and 10 and at the wall. Text added in §4.3, and the abstract and contributions now mention the check. |
| M3 | Fig. 2 | The comparison with Faltas et al. (2021) used lines through 5 values of δ, so the shape of W_t(δ) between the tabulated values was not shown (also noted by the author). | major | The second solution was computed at 33 values of δ in [0.1, 0.9] for each of the five beds (`validation.py`, table "fig2"). The lines now come from these values, the first solution stays as markers and the 2021 values as open markers. The caption was updated. |
| M4 | Table 1 (applications) | All entries are TODO, so the realistic-parameter discussion in §2 and §6.3 cannot be checked. | major | Filled completely from published measurements (sources added with verified DOIs); derived K, α, ε_min, κ and Ca are computed in `code/applications.py`. The filter-cake row pairs the emulsion drops with solid-particle cake permeabilities, and the biofilm Ca assumes buoyant rise; both are stated in the caption. §6.3 now places each application against the model's validity bounds (the sand streambed lies outside them). |
| m1 | §5.2, well-posedness | The bound σ > −1/η was derived from the toroidal factor only. The poloidal factor also contains σ. | minor | Checked numerically (`notes/checks/check_wellposed.py`). The poloidal factors are bounded (≤ 2) for σ = 0.3, −0.5, −0.9 and −0.99, and both factors blow up together at σ = −1.1. A sentence was added to §5.2. |
| m2 | §6.1 | The drop's rotation reverses near the wall, but where the reversal begins was not stated. | minor | Located by root finding: ε = 0.17 for the drop at the wall; 0.43 (κ = 0.1), 1.17 (bubble) and 0.81 (β* = 0.1) over the reference bed; 0.13 for η = 0.25. Confirmed by direct solves. Added to §6.1, the abstract and the conclusion. |
| m3 | Fig. 3 | The panel (a) legend and its title overlapped the data. | minor | The legend was moved, the line-style key is now in the caption, and the log ticks of panel (c) were set by hand. |
| m4 | §5 | There were no flow fields, so the squeeze flow into the bed and the slip of the bed surface, which the text uses as mechanisms, were never shown. | minor | A new 4-panel figure (Fig. 10) of streamlines and speed (wall vs bed, normal vs tangential motion), computed from the method-II solution. |

**Scoop check** (`rp.py search --year-from 2025` and web search): no work on drops or slip particles near a
stress-jump Brinkman bed has appeared since the novelty report. Chen & Keh (2025, *Fluids*) treat particles near slip
walls; they are cited and distinguished.

**Number consistency:** every number in the text is a `\val...` macro written by a script (`results/numbers.json`).
`rp.py build` regenerates them, and the build reports REPRODUCED.

**Reproducibility:** `pipeline.txt` now also runs `code/first_reflection.py`, `code/streamlines.py` and
`figure_src/fig_streamlines.py`. Every figure has a generating script (`rp.py figures`).

## 7. Verdict

- **Before the fixes: major revision.** M1 put the main descent findings at clearances outside the model's validity
  without a robustness test. M2 left the new tangential reflection without independent confirmation. M3 and M4 left the
  benchmark comparison and the parameter mapping incomplete.
- **After the fixes: minor revision.** The re-run of items 1–6 gives this verdict. The method is now confirmed by an
  independent route in both modes. The descent findings survive the raised cut-off with the same ordering and
  separability. No major issue remains open; Table 1 is complete. The remaining points are minor: the two assumptions noted in the
  Table 1 caption and the author's check of the new statements highlighted in blue.
