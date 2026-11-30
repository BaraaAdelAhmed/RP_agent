# Second-draft report — two-soft-particles-in-brinkman-medium

Start: `versions/v1/` (first draft). Word diff: `notes/draft1_word_diff_v1.txt` (from `rp.py diff`; for a highlighted PDF run
`latexdiff --flatten versions/v1/main.tex main.tex > diff.tex` on a machine with LaTeX).
By agreement with the author, the independent verification scripts of the first draft were **not re-run**; their outputs
in `notes/checks/` serve as the evidence for the method review.

## 1. Referee verdict
- Before: **major revision** — no mapping to real systems; unrealistic porosities from the Kozeny–Carman constant;
  near-contact values outside the continuum validity; streamline figures not reproducible.
- After: **minor revision** — all fatal/major items fixed (details in `notes/referee_report.md`, column "Response").
  Remaining minor: uniqueness for jumps opposite to the contrast; shell homogeneity at α_k ≈ 1 (both stated in the
  limitations); Abramowitz & Stegun reference to add by hand.

## 2. Issues and responses (major)
| Issue | Response |
|---|---|
| No physical parameter mapping | New Sec. 2.5 "Physical parameter ranges": hydrogel permeabilities (White & Deen 2002; Mattern et al. 2008) → α₃ ~ 30–100 for 1 µm colloids; polyelectrolyte layers (Ohshima 2009) → dense shells; continuum and inertia criteria |
| Kozeny–Carman γ = 0.05 unrealistic | sensitivity check: γ = 0.005 or φ ≡ 1 changes W by ≤ 1.5% (`notes/checks/check_kc_sensitivity_output.txt`); stated in Sec. 2.4 |
| Near-contact continuum validity | criterion gap > 3√K₃ stated; shaded band in the δ figure (δ > 0.85) |
| Streamlines not reproducible | replaced by a four-panel streamline/speed figure computed from the paper's solution (`figures/make_streamlines.py`) |

## 3. The 5 strongest points (`notes/strongest_points.md`) and where they appear
| Point | Abstract | Captions | Body | Conclusion | Intro contributions |
|---|---|---|---|---|---|
| 1. Permeable shells switch off long-range coupling; solid particles stay coupled via the Darcy dipole | yes (numbers) | Figs. regime, Darcy asymptote, streamlines, α₃ | Sec. 6.2, 6.5 | yes | C1 |
| 2. Jump acts with the sign of the contrast, drops out for matched media (≤ 27%) | yes | Figs. ξ, α₃ | Sec. 6.3 | yes | C2 |
| 3. Exact Brinkman drag theorem for a pair | yes | — | Sec. 4.1 | yes | C3 |
| 4. Validated solution with moving matrix and pressure constants | yes | Table 4, error fig. | Secs. 3.3, 5 | yes | C4 |
| 5. Core slip hidden when α₁(b₁−a₁) ≳ 1 | yes | Fig. δ | Sec. 6.1 | yes | C5 |

## 4. Title
- Old: *Creeping motion of two coaxial soft particles with hydrophobic cores in an unbounded Brinkman medium with a
  porous–porous interfacial stress jump* (22 words).
- New: **Two soft particles in a Brinkman medium: permeable shells suppress long-range hydrodynamic coupling** (13 words).
- Reason: states the system and the main finding (point 1); the hydrophobic cores and the stress jump remain in the
  abstract. Both titles are in the comment block of `main.tex`.

## 5. Figures
- Added: regime map (`Fig_Regime_Map.pdf`), Darcy-dipole asymptote overlay (`Fig_Darcy_Asymptote.pdf`), four-panel
  streamlines (`Fig_Streamlines_4panel.pdf`); shaded validity band in the δ figure.
- Removed: two streamline figures and the speed-contour figure from the authors' earlier code (not reproducible; moved
  to `inputs/original_figures/`); the Darcy table (superseded by the asymptote figure).
- Kept: the seven parametric figures, error figure, convergence table, validation tables.
- Physics review of the new figures: `notes/figure_review.md` (all valid).

## 6. References
Added: White & Deen (2002) and Mattern et al. (2008) — hydrogel permeabilities; Ohshima (2009) — soft-layer screening
lengths. Scoop check: no new competing work (2026 searches). All 34 entries cited; every entry has a DOI.

## 7. Mathematics moved to appendices
The four stress-field expressions (shell τ_rr, τ_rθ; exterior τ_rr, τ_rθ) moved from Sec. 3.2 to Appendix A.2 (now
"Identities and stress fields"); the body keeps the statement and the physical meaning of the new terms (matrix drag,
pressure constant).

## 8. For the authors to check
1. The new title and the framing around point 1.
2. The physical ranges in Sec. 2.5 (literature orders of magnitude; refine with your target system).
3. Whether to keep γ_KC = 0.05 (results insensitive) or switch to a value representative of your gels.
4. Add Abramowitz & Stegun to `references.bib` by hand.
5. The Introduction prose (guide points updated to the five contributions).
