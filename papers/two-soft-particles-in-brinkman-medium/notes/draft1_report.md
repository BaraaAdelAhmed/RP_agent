# First-draft report — two-soft-particles-in-brinkman-medium

Snapshot of the starting point: `versions/v0/`. Word diff: `notes/draft1_word_diff_v0.txt`.
Audit: `notes/draft_audit.md`. Figure review: `notes/figure_review.md`. Findings: `notes/key_findings.md`.

## 1. What changed, by section

- **Structure (5 → 7 main sections):** Introduction · Physical Model and Problem Formulation · Semi-Analytical Solution by
  Boundary Collocation · Exact Drag Theorems and Limiting Cases · Validation and Convergence · Hydrodynamic Interaction:
  Results and Discussion · Conclusions · Appendices A–D.
- **Formulation:** the corrected shell equation (Darcy term on u − U_k e_z) is now the model, with its physical
  justification; azimuth renamed φ→varphi (clash with porosity); transition-layer thickness δ_k→ε_k (clash with δ);
  single length scale b₁ (ℓ removed); screening length defined; uniqueness/admissible-ξ argument added; Kozeny–Carman
  constant interpreted physically (TODO for the author); new schematic.
- **Solution:** shell pressure constants c_k added (Eqs. pk, tau_krr, B.12/B.13); collocation rewritten as it is now
  implemented (M=N+1 angles, least squares, row/column scaling, mode normalisation, log-space Bessel ratios, adaptive N);
  the clear-vs-Brinkman comparison table removed at the author's request (one summary sentence kept).
- **Drag section (new):** opening paragraph; Method 1/Method 2 kept; exact Stokes exterior (modes r^{1-n}, r^{3-n},
  pressure Eq. p3_stokes) for the clear-fluid limit; homogeneous-limit statement corrected.
- **Validation (new section):** Stimson–Jeffery and El-Sapa tables recomputed; Neale check; boundary residuals on whole
  surfaces; regenerated convergence table and error figure; new table of the Darcy-dipole limit for solid spheres.
- **Results:** rewritten around seven regenerated figures, organised in five subsections by mechanism; findings in blue.
- **Abstract/Conclusion:** aligned with the new numbers; Introduction contribution bullets and organisation updated.
- **Appendix:** rotation of the neighbour field stated as required; pressure constants in the normal-stress conditions.

## 2. Corrections to equations, data and figures (with verification)

| Correction | Verification |
|---|---|
| Shell Darcy term acts on u − U_k e_z | Neale et al. porous sphere reproduced (0.1%); stationary form wrong by 3–5 orders; Method 1 = Method 2 |
| Shell pressure constants c_k | without them the normal-stress residual between collocation points is O(stress) and W near contact is off by up to 2.4%; with them residuals < 1e-8 everywhere |
| Neighbour field rotated into the local frame | without rotation W is wrong even in the sign of the interaction; with it Stimson–Jeffery to all digits |
| Eq. (2.1) signs | follow from Eq. (2.2); consistent with schematic and solver |
| Homogeneous-limit statement | drag differs from bare core by the Darcy load on the shell matrix; ξ-independence is the correct check (holds to round-off) |
| Clear-fluid limit solved exactly (α₃=0) | α₃=10⁻⁴ makes the system near-singular; exact Stokes branch reproduces Stimson–Jeffery and Neale |
| All parametric figures, Table 4, error figure regenerated | the authors' α₃, ξ and η₁ figures violated matched-media invariance; new figures satisfy it exactly |
| Author's Table 4 vs new values | agree to 0.06% at δ = 0.4; differ by up to 2.4% near contact (missing c_k is the likely cause) |

## 3. Findings (blue, `\finding{}`)
See `notes/key_findings.md`: (1) dense matrix decouples soft but not solid particles (Darcy dipole, Durlofsky & Brady);
(2) stress-jump effect reverses with the permeability contrast and vanishes for matched media (Ahmadi et al.);
(3) core hydrophobicity hidden by dense shells (Brinkman; Nield & Bejan); (4) Brinkman drag theorem for a pair.
Switch the blue off with `\showfindingsfalse` in `main.tex`.

## 4. Remaining TODOs
- Add Abramowitz & Stegun to references.bib by hand (no DOI accepted by addref).
- Confirm or change γ_KC = 0.05 (corresponds to grains ≈ 0.7 b₁ for c_K = 5).
- Streamline and speed-contour figures are still from the authors' earlier code: regenerate with the new solver.

## 5. Simulated referee report

1. **Novelty relative to Aamer et al. (2025).** The extension to a Brinkman exterior may look incremental. *Fix:* lead with
   the Darcy-dipole finding and the sign reversal of the jump; quantify where clear-fluid results fail (Table `tab:darcy`).
2. **Physical value of ξ and γ_KC.** Both are free parameters. *Fix:* give literature ranges (Ahmadi et al.; experiments on
   gels) and a sensitivity check of W to γ_KC.
3. **Translating shell matrix and pressure constants.** A referee will ask whether these were in the earlier clear-fluid
   paper. *Fix:* state explicitly how the formulation differs and show the Neale and residual tests (already in Sec. 5).
4. **Uniqueness for negative jumps.** The energy argument covers only one sign. *Fix:* report the smallest singular value
   of the collocation matrix across the ξ range, or restrict ξ to the dissipative sign.
5. **Continuum validity near contact.** Brinkman needs pores ≪ gap. *Fix:* state the minimum gap/pore ratio for each
   figure, or stop curves at δ where the gap equals a few √K.
6. **Flow fields.** Streamlines come from a different code. *Fix:* regenerate with the validated solver (2nd draft).
7. **Experimental relevance.** *Fix:* add a dimensional example (e.g. 1 µm microgel particles in a 1–10 nm-pore hydrogel)
   mapping to α₃ and δ.
8. **Comparison with other two-particle Brinkman work.** *Fix:* overlay El-Sapa et al. (2018) solid-sphere curves in the
   Darcy table or a figure.
