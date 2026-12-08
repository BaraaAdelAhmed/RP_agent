# Key findings (1st draft, 2026-12-08)

The main points of Secs. 4–6, in the order the reader meets them. Findings marked "blue" are wrapped in
`\finding{}` (switch off with `\showfindingsfalse` in main.tex). All numbers are recorded macros; nothing was
recomputed in this pass (last REPRODUCED build: commit b237397).

## Main points
1. Validation (Sec. 4): the two solutions reproduce Brenner, the first-reflection limits and the unbounded slip-drop
   drag, agree to `\valMethodAgreeMax` for ε ≥ 0.1, reach a collocation-limited floor of `\valConvFloor` at ε = 0.03,
   and give corrected benchmarks for Faltas et al. (2021) (up to `\valFaltasMaxDev` % higher), confirmed by an
   independent stream-function solution.
2. Resistance (Sec. 5.1): permeability relieves the normal resistance far more than the tangential one; f_n levels off.
3. Stress jump (Sec. 5.2): acts mainly on the tangential motion and the rotation; admissible only for σ > −1/η.
4. Effective depth and budget (Sec. 5.3): bed = impermeable wall c_n/α deep (normal) or ≈ one slip length deep
   (tangential); the bed absorbs the squeeze flow.
5. Rotation (Sec. 6.1): enhanced rolling of a slip solid over a moderately permeable bed; reversal for drops at a wall.
6. Paths (Sec. 6.2): landing angle set by the bed, nearly independent of κ; drift almost unchanged.
7. Delay (Sec. 6.3): finite, cut-off-insensitive, separable into drop × bed factors, linear in κ/(1+κ).

## Blue findings

| # | Statement | Evidence | Not an artefact because | Support (why) |
|---|---|---|---|---|
| F1 | Near contact the bed acts as an impermeable wall about c_n = `\valCNormal` screening lengths below its surface (Sec. 5.1, stated quantitatively in 5.3; collapse within `\valCollapseErr` %) | Fig. effective_gap(a); c_n range `\valCNormalMin`–`\valCNormalMax` | holds for drops and slip solids, α = 1–30, ε = 0.03–0.3; coefficients converged to ≤ 1e-4 | Goren (1979) and Ramon et al. (2013): permeation gives a finite contact force (classical counterpart of the levelling off) |
| F2 | The reflected shear flow is bounded for every wavenumber only if σ > −1/η | Eq. (toroidal) at τ = 0; Eq. (slip_length) positive under the same bound | analytic; re-derived with sympy (notes/checks) | Ochoa-Tapia and Whitaker (1995): the model whose coefficient is bounded |
| F3 | A moderately permeable bed makes a slip particle roll faster than an impermeable wall | Fig. rolling(b): χ(α=10) = `\valChiSolidTen` vs `\valChiSolidWall` | both solutions; reciprocity f_tr = 4/3 g_rt holds to the same accuracy | Goldman, Cox and Brenner (1967): classical rolling at a wall, which this extends |
| F4 | Drop rotation reversal needs a mobile interface and an arresting plane | Fig. rolling(a), maps (c–e) | two solutions agree to `\valChiDropWallAgree` at ε = 0.1; persists without slip | Lee and Leal (1980): rotation reversal near a fluid–fluid interface controlled by boundary mobility (added in this pass) |
| F5 | The delay separates into drop and bed factors (within `\valSepErr` %) | Fig. map, Fig. contact_time(b) | PCHIP leave-one-out < `\valPchipLoo` %; linear in κ/(1+κ) within `\valLinErr` % | Hadamard–Rybczynski (Happel and Brenner 1983): internal circulation ∝ 1/(1+κ) |
| F6 | The squeeze flow is diverted into the bed, so f_n levels off | Fig. dissipation(a,c): bed share `\valBedShareN` % normal vs `\valBedShareT` % tangential | balance closes; every term positive; drag agrees with sweep to `\valBudgetConsistency` | Goren (1979): relief of lubrication pressure by permeation |

No result contradicts established physics. No new references were needed; Lee and Leal (1980) was already in
references.bib and is now cited at F4.
