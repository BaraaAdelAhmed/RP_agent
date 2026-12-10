# 1st draft report

- **Baseline:** `versions/v1` (snapshot taken at draft start). `versions/v2` is the automatic snapshot that `rp.py tidy` took before tidying, near the end of the draft.
- **Word diff:** `notes/draft1_word_diff_v1.txt` (761 deletions, 868 insertions).
- **Highlighted PDF:** run this on a machine with LaTeX, inside the paper folder:
  `latexdiff --flatten versions/v1/main.tex main.tex > diff.tex`
- **Audit:** `notes/draft_audit.md`. **Findings:** `notes/key_findings.md`.

## Structure (approved: split Results)

The paper now has 6 main sections and 1 appendix:

1. Introduction (guide points kept, per your choice).
2. Formulation.
3. Exact bed images and the hybrid solution, with 3 subsections: images, collocation, reciprocal identity.
4. Deposition velocity above the bed in a channel, with 3 subsections: validation, bed effects, channel effects.
5. **New:** thermal creep and the arrest of deposition, with 3 subsections: bed creep, wall creep and the background flow, arrest map and limitations.
6. Conclusion (bullets kept, per your choice).

Appendix A (Fourier reflection) is now the only appendix. The old App. B (reciprocal derivation) moved into Sec. 3.3, since it is short and is used for validation.

## Changes by section

- **Abstract and conclusion:**
  - Added "bed creep slows deposition but cannot arrest it".
  - The β bound is now stated with its sign convention.
  - Added a validation bullet.
  - Numbers are aligned with the text.
- **Introduction:**
  - Related work now cites Goren 1979, Ochoa-Tapia & Whitaker 1995b, Valdés-Parada 2007, Sharipov 1999, Sone 2007 and Fairweather 1998.
  - The contribution and organisation bullets are updated.
- **Sec. 2:**
  - The opening sentence now motivates the problem, and the "why it is hard" text moved to Sec. 3.
  - The six assumptions are listed, each with its range.
  - The sign convention of β is explained: β > 0 resists slip, as in Faltas et al.
  - The factor (1+2C_mKn) is justified.
  - The torque is now written L_y.
  - The ℓ claim now points to data.
- **Sec. 3:**
  - Notation renames: Q_k (heat sources), superscripts ref/tr, m′, c₀/c₁, 𝒦_ab, r_s, c_G, 𝒜 (dipole).
  - Completeness is argued for the generators and for both representations.
  - The s^a z^b kernel structure is explained.
  - The algorithm box now uses the new symbols.
- **Sec. 4:**
  - Opening paragraph rewritten.
  - Tables 1 and 2 updated (C_s^w and ℓ ranges, δ values in the rows).
  - The Faltas mismatch is hedged.
  - A 4th convergence check (ℓ) was added.
  - The C1 contradiction about β ≥ 0 is fixed.
- **Sec. 5:** assembled from the old Sec. 4 creep material, plus the limitations paragraph.
- **Figures:**
  - Fig. 2: y-label is now U*, and the "walls only" label no longer overlaps the curves.
  - Fig. 4: panel labels (a)/(b) added, and the x-label is now k_p/k_g.
  - Fig. 4 is at full width again after tidy shrank it.
- **Language:**
  - The mean sentence is now 25.4 words, down from 36.7. 40 sentences were over 50 words; 6 flags remain, and all are artefacts of how the lint counts (display equations, a table row, a paragraph next to a float).
  - Citation wording follows the house style.
  - Unreferenced equation labels were removed or are now cited.

## Corrections and how they were verified

1. **No equation errors were found.** Independent sympy and numerical checks are in `notes/checks/`:
   - Brock U₀ and the dipole coefficient;
   - the full image spectra: Hankel synthesis against the direct generators, with max error 2.5e-13;
   - the poloidal and toroidal systems, derived again;
   - the Hobson thermal formula;
   - R = (1−k)/(1+k);
   - the image-gradient factor 𝒜R/(4h³);
   - regularity of the 4×4 determinant for β > −√γ;
   - the O(κ) argument for the 2D mirror subtraction.
2. **Unsupported claim: "results insensitive to ℓ".** The code had no data for it. The new pipeline script `code/ell_sensitivity.py` shows that U_w* changes by 3.6 % at δ = 0.2, 0.8 % at δ = 1 and 0.01 % at δ = 3 for ℓ = 0.05–0.2. The text now says "a few per cent at most" and gives the number.
3. **C1:** the claim "weak effect for β ≥ 0" contradicted the paper's own numbers (0.577 against 0.765). It now reads "moderate and monotone".
4. **C3 (β = −1 is the marginal value):** refining the quadrature to 3648 nodes leaves U* unchanged to 16 digits, and U* is continuous from β = −0.9, −0.99 and −0.999. The value is kept and described as the continuous limit.
5. **Removed unsupported wording:** "five per cent of U*" and "comparable to the wall effect itself".

## Findings

There are 9 `\finding{}` blocks, each with a citation in its paragraph and an artefact check. See `notes/key_findings.md`.

To hide the highlighting, put `\showfindingsfalse` in `main.tex`.

## TODOs for the author

- Affiliation and e-mail (`main.tex`, `\TODO`).
- Optional: give the actual Faltas et al. table entry used in Table 2, to replace "most likely lies in the truncation of the tabulated reference".
- Lateral drift of a free particle is listed as future work. If you want this paper to address it, it needs F_x = 0 with U_x free; the solver already returns the full resistance matrix.

## Simulated referee report

1. **Wall temperature.** The walls are held at T_∞, so the gradient along them is exactly the far-field one. Real walls of finite conductivity would carry their own disturbance. Can the authors bound the effect, for example with one run at an insulated wall?
2. **Range of β.** The admissibility bound is a useful result. However, the β = −1 curve sits at the edge of that range. The reader would benefit from one curve at a realistic fitted β for a specific fibrous medium, with its source.
3. **Patch truncation.** At δ ≥ 5 the errors from patch truncation are comparable to the differences between curves. The authors say these are not interpreted. Could the figures grey out that range?
4. **Lateral drift.** Off-axis particles are held on vertical paths. The arrest map near the walls of W = 6 depends on this restriction. Please quantify F_x at the arrest positions, so that a reader can judge whether a free particle would leave the rising layer.
5. **Bed creep coefficient.** C_s^b = 1.17 is taken from gas–solid kinetic theory. Is this appropriate for a fibrous surface whose solid fraction is 0.1? A sentence on the effective coefficient of a porous surface is needed.
6. **Knudsen layers at δ = 0.05.** The smallest gap is comparable to ℓ_g for the smallest particles. The near-contact values carry the most physics, so a short sensitivity check (for example δ_min = 0.1) or a caveat in the captions would help.
7. **Cost and reproducibility.** The solver takes 1–2 min per solve and the kernel tables about 8 min. A statement on code availability would strengthen the paper.
