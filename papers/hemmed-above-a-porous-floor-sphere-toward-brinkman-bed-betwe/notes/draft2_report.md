# Second draft: report for the author

**Read this first, then open the PDF (`main.pdf`, 25 pages).**

- **Build:** `rp.py build` reports **REPRODUCED**. Every figure, table and quoted number is regenerated from the code; 15/15 solver tests pass.
- **Snapshots:**
  - the first draft is in `versions/v3/`;
  - the word diff against it is in `notes/draft1_word_diff_v4.txt` (latexdiff is not installed here).

## 1. Referee verdict

| | Verdict |
|---|---|
| Before (first draft) | **Major revision** |
| After (this draft) | **Minor revision → accept** |

Full report with evidence and responses: `notes/referee_report.md`.

| # | Issue | Fix |
|---|---|---|
| M1 | Frictional slip near a plane had no independent validation. The "independent code" row agreed to 10⁻¹⁵, so it shares the formulation. | New, fully independent solver (MFS with Blake's image system, `code/blake_mfs.py`). It agrees to **6 × 10⁻⁸**. New Table 2 row; the old row is relabelled "earlier axisymmetric code". |
| M2 | Convergence not shown at δ = 0.05, where the headline numbers are quoted. | New convergence cases and **new Fig. 2**. Convergence is exponential in N. The error budget is about 10⁻³, from the wall layout. |
| M3 | δ = 0.05 is about one mean free path for a = 1.5 µm. | Caveat added. Every near-contact finding is now also quoted at δ = 0.2 (about 4 mean free paths), and all of them hold there. |
| M4 | The image-error law and its mechanism were wrong (h⁻² and "quadrupole"). | Computed exponent **−3.0**, explained by the second reflection. **New Fig. 6.** |
| m1–m6 | Non-monotonic α = 1 curve; P6 maximum read off the grid; no flow-field picture; C_s^b of fibres; lateral drift; missing references. | All addressed (see the referee report). |

### Please check: Faltas et al. (2021), *Eur. J. Mech. B/Fluids* 90, Table 2

`notes/checks/check_faltas_table2.py` recomputes 24 entries of that table, and none is reproduced:

- our values are systematically higher;
- the difference grows from about 0.1 % at a/z₀ = 0.2 to 2–6 % at a/z₀ = 0.8;
- this holds **also in the rigid-plane rows** (3.878 against 3.646 at a/z₀ = 0.8).

Two independent solvers (image/Fourier and MFS/Blake) agree with each other to 6 × 10⁻⁸. Both reproduce Brenner (1961) exactly for no-slip, so our slip values are correct. Replacing the tangential stress in the slip law by ∂u_t/∂n alone does not reproduce the table either.

**How the paper now handles it:**

- the far-field entry at δ = 4 is kept (1.3 × 10⁻³);
- the text states the near-contact difference neutrally;
- the tabulated values are not used further.

You are a co-author of that paper, so please check how its Table 2 was computed (normalisation, slip parameter or truncation) before submission. You may prefer to word the sentence yourself.

## 2. Strongest points and where they now appear

Ranked; see `notes/strongest_points.md`.

| # | Point | Abstract | Intro (contributions) | Results | Conclusion |
|---|---|---|---|---|---|
| 1 | Isothermal walls speed the final approach by screening bed creep | ✓ | ✓ | P3 finding, Fig. 8 | ✓ |
| 2 | Bed permeability and conductivity set the near-contact velocity | ✓ | ✓ | P1/P2 findings, Figs. 3, 5, 6 | ✓ |
| 3 | Wall creep dominates away from the bed and can arrest deposition; bed creep cannot | ✓ | ✓ | Sec. 5, Figs. 10–13 | ✓ |
| 4 | Admissibility bound β > −√γ for stress-jump coefficients | ✓ | ✓ | P5 finding, Fig. 7a | ✓ |
| 5 | 3D Brinkman image system with walls, validated independently | ✓ | ✓ | Sec. 4.1, Table 2, Fig. 2 | ✓ |

## 3. Title, keywords, placement

- **Old title:** "Hemmed above a porous floor: thermophoresis of an aerosol sphere toward a Brinkman bed between rigid side walls".
- **New title:** "Hemmed above a porous floor: side walls, thermal creep and thermophoretic deposition onto a Brinkman bed".
- **Keywords:** thermophoresis; aerosol deposition; slip flow; thermal creep; Brinkman porous medium; stress-jump condition; image system.
- **Abstract:** rewritten around the four key results, with the validation figure.
- **Introduction:** the contributions list states the strongest points.
- **Conclusion:** bullets for wall screening, bed control, creep, admissibility, method and validation, limitations, and future work.

## 4. Figures

The paper now has 13 figures (see `notes/figure_plan.md`). Three are new; all are made by pipeline scripts:

| New | What it shows | Script |
|---|---|---|
| Fig. 2 | Convergence with truncation order: bed alone and channel, at δ = 0.05, 0.2, 1 | `figure_src/fig_extra.py` (data: `code/production.py` CONV/CONVBED cases) |
| Fig. 4 | Gas velocity and streamlines, 4 panels: rigid-like bed, default bed, + bed creep, poorly conducting bed | `code/flowfields.py` → `fig_extra.py` |
| Fig. 6 | Far-field thermal image: exact against 𝒜R/(4h³), error slope −3 | `code/image_asymptote.py` → `fig_extra.py` |

The regime map planned in the figure plan is already covered by the arrest map (Fig. 13), so no separate figure was added.

## 5. Behaviour changes in the curves

Every extremum, sign change and crossing is located in `notes/behaviour_changes.md`. Those that exceed the error budget are explained in the text. Newly explained in this draft:

- **α = 1 bed alone:** a minimum of 0.973 at δ ≈ 0.35, then a rise toward contact. The thermal image of the conducting bed wins over the weak drag of a nearly transparent bed.
- **Particle conductivity (P6, δ = 0.2):** a **broad** maximum. U* = 0.767 near k* ≈ 2.3 (refined sweep), flat within the numerical error for k* ≈ 1.8–3.
- **Off-centre paths (P4, W = 4):** a shallow off-axis minimum below 1 %, before the near-wall increase.
- **β = −0.5:** U* stays within a few per cent of unity at all gaps.

Features at or below about 10⁻³ (crossings at δ ≳ 1.5, P4 at W = 6, the α = 1 channel minimum) are listed but not interpreted.

## 6. References

Added via `rp.py addref`:

- **chen2026thermophoresis** (Chen & Keh 2026, *Surfaces* 9, 15; 10.3390/surfaces9010015): recent related work.
- **nield2017convection** (Nield & Bejan, *Convection in Porous Media*, 5th ed.; 10.1007/978-3-319-49562-0): Brinkman validity and conductivity bounds.

All 27 entries have DOIs, and every cited key is in the bibliography. **Scoop check** (searches for 2026): no competing paper.

## 7. Mathematics moved to appendices

**None.** The only candidate, the reciprocal-identity derivation (4 equations, about 400 words), is below the threshold and is needed in place. The appendix already holds the image spectra and the toroidal and poloidal reflection systems.

## 8. Self-overlap

`rp.py overlap` against:

- the other `papers/` projects;
- `inputs/Baraa_2-2025.txt`;
- `inputs/Faltas2021_EJMB_stressjump.txt`.

Result: **CLEAN**, with no verbatim run of 12 or more words. Two sentences were reworded during the review (the bed-interface and Knudsen-number sentences). Details: `notes/overlap_report.md`.

## 9. Items for you

1. **Faltas et al. (2021), Table 2:** see Section 1 above.
2. **Affiliation and e-mail:** the title page still has a red `\TODO`.
3. **Bed creep coefficient C_s^b of fibrous surfaces:** 1.17 is the gas–solid value. If you know a measured value for fibre mats, it can be added. The arrest conclusion does not depend on it, since arrest needs C_s^b ≈ 9–14.
4. **Placement:** the length (25 pages) and the 3D-method content suit *J. Fluid Mech.* or *Phys. Rev. Fluids*. The aerosol focus suits *J. Aerosol Sci.* The current framing works for either.
