# Referee report (second draft, Stage 1)

**Manuscript:** "Mobilities of a slip sphere bisected by a permeable fluid–porous interface" (state after draft 1).

**Approach.** The referee looked for what is wrong, not for confirmation. Every check below was run, and its output is kept in `notes/checks/` or `results/`.

**Severity:** **F** = fatal, **M** = major, **m** = minor.

## 1. Method sharpness

| # | Issue / check | Evidence | Sev. | Response |
|---|---|---|---|---|
| 1.1 | Independent derivations of the building blocks | Sympy, `notes/checks/check_brinkmanlet.py` and `check_brinkman_sphere.py`. All residuals are exactly 0. The Brinkman sphere traction derived independently is 6πλ(1+α+α²/9). | — | Already in the paper (§4.1). |
| 1.2 | **No independent check at large α**, where the results matter most for real media. The paper only gave a scaling argument and stopped at α = 10, with the drag still rising. | — | **M** | **New Darcy-limit analysis** (`code/asymptotics.py`; cross-check in `notes/checks/check_darcy_limit.py` by a different quadrature). See the detail below the table. |
| 1.3 | Convergence rate not stated; tables only | `results/convergence.npz` | **M** | New error-analysis figure `fig_convergence`. It shows the relative change against N_r = 24, on log axes. Observed rates are listed below the table. Production error is ≤ 0.23% (diagonal) and ≤ 0.02% of K_p^t (coupling). |
| 1.4 | Classical limits | `tab:limits`: unbounded Stokes and Brinkman to 2e-12; independent half-space solver to 5e-7; duality to 7e-9; g_n = (1+λ)/2 to 3e-5. | — | Retained; the Darcy limit is now added. |
| 1.5 | Corner analysis relies on a sign-change search that cannot see even-multiplicity roots | `results/corner.json` | m | Already narrowed in draft 1 (Appendix B). |

**Detail of 1.2, the Darcy-limit analysis.**
- **Setup.** At leading order the porous medium is Darcy, and the clear liquid holds p = 0 on the interface. An odd reflection of the pressure gives a full-sphere potential problem.
- **Result:**
  - normal translation: f_n,P/(λα²) → 1/18 exactly;
  - parallel translation: f_p,P/(λα²) → 0.03036, from a Legendre series that converges at order 2 and is Richardson-extrapolated.
- **Agreement with the solver.** Extrapolating the solver's porous-hemisphere forces in powers of 1/α (α ≥ 3) gives c0 within `\valDarcyExtrapDev`% of these limits for all four λ.
- **Second-order term.** c1 ≈ 0.50 for normal translation, which is half the Brinkman-layer term of a full sphere.
- **What it adds to the paper:**
  - an independent validation of the solver at large α;
  - results valid beyond α = 10;
  - an explanation of the growing parallel half-sum deficit, which tends to 45%.

**Observed convergence rates (item 1.3).**
- Cases B and C (no slip, λ ≠ 1): algebraic, about N_r^−3. This is consistent with the corner exponent ν < 1.
- Cases D and E: rate ≥ 5.
- Case A (λ = 1): the error is at rounding level.
- Case F (α = 10, λ = 5, β = 1) is the slowest.

## 2. Physical soundness of the findings

| Finding | Expected from physics | Literature | Verdict |
|---|---|---|---|
| F1: slip most effective at α ≈ 3 | Slip removes shear, not pressure. The shear term ∝ α dominates the pressure term ∝ α²/9 until α ≈ 9 for a full sphere, so the largest effect is expected at moderate α. | Brinkman 1949 | Sound. Location is approximate (4 α values); stated. |
| F2: interface acts as a partially resisting wall (+ for normal, − for parallel) | Now **derived** at large α. For normal translation the p = 0 plane is a symmetry plane of the dipole, so the half-sum is exact at leading order and the excess is an O(1/α) relative correction from the Brinkman layers. For parallel translation the image half-sphere moves backwards, so f_p/half-sum → 0.546. | Brenner 1961; Goldman et al. 1967 | Sound, and **strengthened**. The wording was revised: the parallel deficit is caused by the clear liquid short-circuiting the Darcy pressure at the interface. |
| F3: rolling along the more resistive medium, reversal for λ < 1 | Lubrication intuition: a free sphere rotates to reduce sliding against the side that resists more. Duality at α = 0 gives Kc(λ) = −λKc(1/λ), so the sign for λ < 1 is opposite to λ > 1 at α → 0. | Goldman et al. 1967 | Sound. Crossover now located by root finding over 11 values of λ (regime map, fig_regime): 9.41, 3.30, 0.44 at λ = 0.3, 0.5, 0.9, beyond 10 at λ = 0.2, none for λ ≥ 1. |
| F4: D_n/D_p < 1, reversed by βs = 1 | Positive βs adds friction only to tangential interface flow, which is driven by parallel motion. | Brenner 1961; Faucheux & Libchaber 1994 | Sound. The reversal is a model prediction tied to βs, worded as such. |
| F5: exchange eddy | Mass conservation: liquid expelled near the sphere must re-enter the matrix farther out, because the far field decays. | Beavers & Joseph 1967 | The eddy is sound (streamlines plus the independently computed ρ_*). The causal link to the half-sum excess is an interpretation; it is weakened to "suggests … contributes" in draft 2, and finding 2 now attributes the excess mainly to the Brinkman layers. |
| Stress jump admissible for βs < 0 | Dissipation identity covers βs ≥ 0 only. | Ochoa-Tapia & Whitaker 1995 | Numerical evidence only; already stated as such. |
| Positivity | Dissipation ≥ 0; diagonal > 0; positive-definite block | — | Holds on all computed cases (PosDefMin 0.911, DiagMin 0.043). |

No figure shows wrong physics. The signs, limits and monotonicity were checked in `notes/figure_review.md`.

## 3. Realistic parameters (**M**: missing in draft 1)

Using α = a/(K^{1/2} λ^{1/2}):

| System | K | λ | a | α |
|---|---|---|---|---|
| Agarose gels 2–7.3% (Johnson & Deen 1996) | 616–22 nm² | > 1 | 1 μm | ≈ 40–200 |
| Same gels | 616 nm² | > 1 | 0.1 μm | ≈ 4 (continuum marginal) |
| Sparse fibre networks, solid fraction ≈ 1% (Jackson & James 1986: K/r_f² ≈ 55) | r_f = 50 nm | ≈ 1 | 1 μm | ≈ 2–3 |
| Sand beds (Nield & Bejan 2017) | 2×10⁻¹¹–1.8×10⁻¹⁰ m² | — | 10–100 μm | ≈ 1–20 |

- **Effective viscosity:** λ > 1, increasing as porosity decreases (Martys et al. 1994). λ = 0.5 is included as the theoretical bracket used for the duality test.
- **Slip:** β = a/ℓ_s. Hydrophobic slip lengths are nm to tens of nm (Lauga et al. 2007), so β = O(1) needs nanoparticles or superhydrophobic surfaces. No slip is the common case for micron particles.

**Response:**
- A parameter paragraph was added to §6.3 (Range of validity).
- Dense gels and micron particles fall outside the computed range. The new Darcy limits now cover them:
  - f_n ≈ λα²/18 + λα/2;
  - f_p ≈ 0.0304 λα² + O(λα).
- The continuum requirement a ≫ K^{1/2} is restated.

## 4. Scoop check (searches since 2025: `notes/search_scoop_2025.txt`, plus an extended web search)

- No study of a particle bisected by a permeable interface was found.
- Related recent work:
  - Faltas et al. 2026, Chin. J. Phys.: a porous sphere near a Brinkman half-space with a stress jump. Now cited as recent work.
  - Daddi-Moussa-Ider 2026: phoresis in two-medium wedges. Different physics; not cited.
- The novelty claim stands.

## 5. Number consistency

- Every number in the text is a `\val` macro, and the build check reports no typed results.
- One caption typed "1.5"; it was fixed to `\valJumpPtAlpha` in draft 1.
- Remaining typed decimals are parameter values (0.01, 0.95 = figure width).
- No mismatches.

## 6. Reproducibility

- `pipeline.txt` regenerates every figure. The new scripts are `code/asymptotics.py`, `code/regime.py`, `figure_src/fig_asymptotics.py` and `figure_src/fig_convergence.py`.
- `rp.py build` must report REPRODUCED. See draft2_report.md for the final state.

## 7. Verdict

**Before the fixes: major revision.**
- There was no independent check at large α, and the results ended at α = 10 while realistic media have α ≫ 10.
- No convergence rate was given.
- No realistic parameter mapping was given.
- One finding's causal claim was too strong.

**After the fixes, with items 1–6 re-run: minor revision.**
- Remaining minor points:
  - βs < 0 admissibility is numerical only;
  - the location of the slip maximum is approximate;
  - no experimental comparison exists for this geometry.
- These are stated in the text as limitations.
