# Referee report (2nd draft): severe review, then response

- **Manuscript:** "Hemmed above a porous floor: thermophoresis of an aerosol sphere toward a Brinkman bed between rigid side walls" (1st-draft version, `versions/v3`).
- **Reviewer stance:** looking for what is wrong.
- **Independent checks:** scripts in `notes/checks/`; their outputs are quoted below.

## Verdict on the submitted version: **major revision**

The physics is interesting and the method is ingenious. However:

- the frictional slip near a plane, which every result depends on, had no independent validation;
- the only external comparison for it disagreed;
- the convergence was never shown at the gap where the headline numbers are quoted;
- the headline gap is about one mean free path for the stated particle;
- one mechanism was explained wrongly.

## Issues

| # | Severity | Location | Issue and evidence | Response |
|---|---|---|---|---|
| M1 | **major** | Table 2, Sec. 4.1 | **Frictional slip near a plane not independently validated.** The rows that test the slip sphere near a boundary are the "independent code" row and the Faltas et al. (2021) row. The former agrees to 5 × 10⁻¹⁵, which shows it shares the image formulation and is not independent. The latter disagrees by 1.3 × 10⁻³. `notes/checks/check_faltas_table2.py` reproduces 24 entries of Faltas et al. (2021), Table 2: the difference grows from 0.1 % at a/z₀ = 0.2 to 2–6 % at a/z₀ = 0.8, **including the rigid-plane rows** (3.878 against 3.646 at a/z₀ = 0.8). The Keh & Chen rows use C_m = 0, so they do not test slip. | **Fixed.** I wrote an independent solver (`code/blake_mfs.py`): MFS with Blake's closed-form image system, stresses by finite differences, no shared code. Checks: no-slip at δ = 2/3 gives 2.669536 (Brenner exact 2.669536); slip with β* = 5 gives 1.617244 / 2.277545 / 3.878200 at a/z₀ = 0.4 / 0.6 / 0.8. These are identical to the paper's solver to 6 × 10⁻⁸ (new Table 2 row). **The paper's slip results are correct; the tabulated values of Faltas et al. (2021) are not reproduced.** Changing the stress definition in the slip law (∂u_t/∂n only) does not reproduce them either. The text now states this neutrally, and the earlier-code row is relabelled. **Author action:** check Table 2 of the 2021 paper (you are a co-author). |
| M2 | **major** | Sec. 4.1 | **No convergence at δ = 0.05**, where all headline numbers are quoted. The spread in N was shown only at δ = 0.2 and 1. | **Fixed.** New production cases: channel at δ = 0.05 with N = 8–16 plus a fine layout, and bed alone with N = 6–28 at δ = 0.05 and 0.2. Convergence is exponential (new fig:convergence). Spread at δ = 0.05: `\valConvNContact` in N, `\valConvLayContact` with the fine layout. The error budget is stated: about 10⁻³, set by the wall layout. |
| M3 | **major** | Sec. 4.1, abstract | **Continuum validity at δ = 0.05.** For the stated particle (a = 1.5 µm, Kn = 0.045), the gap 0.05a ≈ ℓ_g, where the slip-flow model is at its limit. | **Fixed.** Sec. 4.1 now says so. Every near-contact finding is also quoted at δ = 0.2, about 4 ℓ_g (new recorded macros), and all conclusions hold there: α: 0.625 / 0.746 / 0.978; k_b*: 0.540 / 0.853; walls 0.746 against 0.720; β = −1: 1.57; bed-creep arrest needs C_s^b ≈ 14. The Limitations and the Conclusion state it. |
| M4 | **major** | Sec. 4.2 (P2) | **Wrong error law and mechanism.** The text claimed the relative error of 𝒜R/(4h³) falls as h⁻² "as the next (quadrupole) image term requires". A new computation over 1.5 ≤ h ≤ 12 (`code/image_asymptote.py`) gives exponent −3.0 for both k_b* = 0.1 and 10. A sphere's thermophoretic velocity depends only on the mean gradient, so the quadrupole does not move it. The next term is the second reflection, O(h⁻⁶). | **Fixed.** The text is corrected, with the recorded exponent and the largest error for h ≥ 4. New fig:asymptote overlays exact and asymptotic results. |
| m1 | minor | Sec. 4.2 (P1) | The α = 1 curve is non-monotonic (minimum 0.973 at δ ≈ 0.35 above the bed alone), which the text did not discuss. | **Fixed.** Explained by the U* split: U_a* reaches 1.004 at δ = 0.05, because the conducting bed's image speeds the particle while a transparent bed adds little drag. |
| m2 | minor | Sec. 4.2 (P6) | The maximum of U*(k*) was quoted "on the computed grid". | **Fixed.** A refined sweep (P6F) and a parabolic fit in log k* give `\valPsixKmax` and `\valPsixUmax`. |
| m3 | minor | Sec. 4 | No flow-field visualisation supports the mechanisms invoked (squeeze flow, seepage into the bed, bed creep). | **Fixed.** New fig:flowfields with 4 panels, computed from the solution. |
| m4 | minor | Sec. 5 | The bed creep coefficient of a fibrous surface is not known. C_s^b = 1.17 is a gas–solid value. | **Addressed.** The arrest conclusion is robust: the required C_s^b is 9.2 at δ = 0.05 and about 14 at δ = 0.2, both far above any kinetic-theory value. Noted in the text. |
| m5 | minor | Sec. 5.3 | The arrest map near the walls assumes no lateral drift. | Kept as a stated limitation, with future work named (F_x = 0 with U_x free). |
| m6 | minor | Refs | Missing: the recent work on slip-flow thermophoresis (Chen & Keh 2026), and a source for the Brinkman validity range and the conductivity bounds. | **Fixed.** Added via `addref` (chen2026thermophoresis, nield2017convection). |

## 1. Method sharpness: independent re-derivations

All previous checks pass (first draft, `notes/checks/`):

- Brock U₀;
- image spectra by Hankel synthesis, 2.5 × 10⁻¹³;
- sympy derivation of the 4×4 and 2×2 systems;
- the Hobson formula;
- R;
- regularity for β > −√γ;
- the O(κ) mirror argument;
- the marginal value β = −1.

New in this draft:

- `check_slip_wall_mfs.py` and `code/blake_mfs.py`: an independent solver for the slip sphere near a plane (M1).
- `check_faltas_table2.py`: a 24-entry comparison with the published table (M1).
- `code/image_asymptote.py`: the far-field error law (M4).

**Convergence and error budget:**

- N-truncation is exponential: bed alone (fig:convergence a); channel spread 10⁻⁵–10⁻⁴ (b).
- Wall layout: about 10⁻³.
- Patch truncation: below 10⁻⁴ for δ ≤ 3, 1.5 × 10⁻³ at δ = 10.
- Quadrature: below 10⁻¹².
- Kernel interpolation: 3 × 10⁻⁶.
- **The plotted U* carries an error of about 10⁻³.** Differences below that are not interpreted, which is stated in the text.

**Classical limits recovered:**

- unbounded slip drag (Basset);
- Brock's velocity;
- Brenner (two gaps);
- slip sphere near a plane (independent MFS);
- Keh & Chen (insulated wall, isothermal wall, slit);
- the reciprocal identity.

## 2. Physical soundness of each finding

| Finding | Expected from physics | Literature | Verdict |
|---|---|---|---|
| P1: permeability sets the slowdown | Lubrication resistance diverges for a rigid wall and stays finite for a permeable one. | Goren (1979) | Sound. The α ordering is monotone near contact. |
| P2: conductivity, 0.376 against 0.817 | Image sign R ∝ (1 − k_b*). Bed creep ∝ (1 + R). | Chen (1999) for the plane, extended here | Sound. The far field is exact, with error law h⁻³ confirmed. |
| P5: β → −√γ | Long-wave interface friction α(√γ + β) → 0, so the resistance collapses. | Ochoa-Tapia & Whitaker; Valdés-Parada | Sound. The bound is derived and verified (scan, refined quadrature). |
| P3: walls speed deposition near the bed | Isothermal walls fix T′ = 0 on their faces, so they reduce the bed-surface gradient and the creep. | Keh & Chen (2003), isothermal-wall enhancement | Sound. The creep share drops from −0.109 to −0.070; the U_a* change is small. |
| P7: bed creep cannot arrest | U* is affine in C_s^b, so the arrest value is exact. | Talbot et al. (1980) | Sound (9.2 at δ = 0.05, 14 at δ = 0.2). |
| P8: wall creep, 2.45× on the axis | Closed-channel creep circulation with zero net flux; sphere averaging (Faxén). | Sharipov (1999); Sone (2007) | Sound. The core downflow −0.5 C_s^w and the Faxén correction account for U_w* = 1.26. |
| Arrest near the walls (W = 6) | The rising wall layer has width ~0.21W, so it is reachable only in wider channels. | — | Sound. The positions agree with the zero of the profile. |

## 3. Realistic parameters

- **Particle:** a ≈ 1.5 µm in air, Kn ≈ 0.045, Re and Pe ≪ 1 (Sec. 2). The δ = 0.05 caveat is M3.
- **Permeability:** α = 10 means K ≈ 2 × 10⁻¹⁴ m², a nanofibre mat. α ≲ 1 covers glass-fibre filters. Brinkman is valid for ε ≳ 0.8 (Nield & Bejan).
- **Conductivity:** k_b* = 2 for a polymer or glass mat at solid fraction 0.1, inside the series/parallel bounds. k* = 10 is soot or an organic droplet with inclusions.
- **Stress jump:** fitted |β| = O(1) (Ochoa-Tapia & Whitaker; Valdés-Parada); the bound applies.
- **Creep coefficients:** C_s ≈ 1.17 (Talbot).
- **Conclusion:** no result is shown only in an unphysical range. β = −1 is marked as the limit of the admissible range.

## 4. Scoop check (2026-12-10)

- **Searches:** `rp.py search` with `--year-from 2026` (OpenAlex, arXiv) on four core queries:
  - thermophoresis toward a Brinkman interface;
  - thermophoresis between plane walls;
  - a sphere near a stress-jump Brinkman wall;
  - thermal-creep deposition.
- **Result:** no paper treats thermophoresis toward a porous interface in a channel, or 3D images at a Brinkman interface.
- **New and related:** Chen & Keh (2026, *Surfaces* 9, 15), thermophoresis of suspensions with thermal stress slip. Now cited.
- **The novelty claim stands.**

## 5. Number consistency

Every number in the abstract, text, tables, captions and conclusion is a `\val` macro recorded by a pipeline script. `rp.py build` reports REPRODUCED (Stage 7). There are no hand-typed result numbers.

## 6. Reproducibility

All 13 figures and both tables are regenerated by `pipeline.txt`:

- production, validation, accuracy, ℓ-sensitivity, image asymptote, flow fields, record;
- the figure scripts.

Nothing is left that cannot be regenerated.

## 7. Verdict after the revision: **minor revision → accept**

The re-run of items 1–6 after the fixes found no remaining fatal or major issue:

- the slip near a plane is confirmed independently;
- convergence is shown down to δ = 0.05;
- the conclusions are restated at a gap where the continuum model holds;
- the wrong mechanism is corrected.

Remaining minor points are lateral drift and the unknown C_s^b of fibrous surfaces. Both are stated limitations, and neither affects a conclusion.
