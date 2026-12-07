# 2nd-draft report — open this first

**No existing results were rerun** (per the author). New checks read only saved data or closed forms:
`notes/checks/draft2_checks.py` → `draft2_checks.json`. Fig. 10 was replotted from saved data to add an overlay.
Snapshot of the 1st draft: `versions/v1/`; word diff: `notes/draft1_word_diff_v1.txt` (from `rp.py diff`).

## Referee verdict
Before: **major revision**. After: **minor revision**. Details and responses: `notes/referee_report.md`.
1. *Regime inconsistency (major, fixed).* The Brinkman continuum was in tension with "the particle passes between the fibres".
   - Assumption 3 is now based on the effective-medium derivation (Howells 1974; Durlofsky & Brady 1987: solid fraction < 0.05).
   - Realistic filters have α ≲ 1. α ≳ 3 means matrices finer than the particle (nanofibre, aerogel), and those results are the asymptotic trend.
2. *Magnitudes at realistic α (major, fixed).*
   - At α = 1, the χ = 0.6 / 1.6 particles move at 1.036 / 0.931 of the sphere.
   - The conducting (k* = 10) coefficient goes from −0.195 to −0.211 between α = 0 and 1.
   - These are now in the results, abstract and conclusion.
3. *Order of convergence (major, fixed).*
   - A two-term fit of the saved errors gives the same c3 = 1.635e-3 for oblate and prolate particles, with c4 of opposite sign. This proves O(|ε|³) and explains the fitted slopes 3.24 and 2.41 and the prolate dip.
4. *Sign of C_h (open, author check).* U* is exactly linear in C_h*, so a sign flip only mirrors Fig. 9; the defaults use C_h* = 0.
5. *Free-particle drag α²/9.* This is verified independently (sympy), but a published confirmation is still to be added.
6. *Scoop check (2026).* Nothing new; the novelty holds.

## The 5 strongest points (`notes/strongest_points.md`) and where they appear
| Point | Abstract | Conclusion | Body | Intro contributions | Title |
|---|---|---|---|---|---|
| 1 Screening breaks shape invariance; U* = 1 − α²M/R | KR1 | ✓ | Sec 3.3, 5.2 (finding) | ✓ | ✓ |
| 2 Closed-form U1 (min −0.419 at α = 9.239), O(ε³) proven, benchmarks | KR2 | ✓ | Sec 3.2, 5.1, 5.2 | ✓ | — |
| 3 Magnitude: ≤ 7 % in filters, ×3 prolate/oblate at α = 30, shape not size | KR3 | ✓ | Sec 5.2 | ✓ | — |
| 4 F = α²(UV_p + 4πD); free drag 6π(1+α+α²/9) | KR4 | ✓ | App A | ✓ | — |
| 5 Darcy exponent α⁻¹ → α⁻²; relative conductivity selectivity | KR5 | ✓ | Sec 3.3, 5.3 | ✓ | — |

## Title and keywords
- Old: *Thermophoresis of a slightly deformed aerosol spheroid embedded in a Brinkman medium*.
- New: **Brinkman screening breaks the shape invariance of the thermophoresis of aerosol spheroids** (12 words; it states point 1). Both are in the candidate block in main.tex.
- Keywords: aerosol particles; porous media; thermophoresis; slip flow; Brinkman equation; spheroidal particles; added mass.

## Changes of behaviour (`notes/behaviour_changes.md`)
- The minimum of U1 (creep only) is exact at α = 9.239, the root of α³ − 6α² − 27α − 27. The collocation grid gave 9.31. It marks the crossover from the −4α²/15 screening regime to the −72/(5α) Darcy decay. The minimum moves to α ≈ 4.8 at k* = 1 and 3.3 at k* = 10.
- U2 changes sign at α = 2.19 (creep only) and at α = 0.36 and 1.24 (k* = 0.1).
- The prolate error dip at |ε| ≈ 0.069 equals c3/|c4|.
- All of these are now stated consistently in the results, abstract and conclusion.

## Figures (`notes/figure_plan.md`)
- 12 figures. The skill's items are all present: streamlines in 4 panels, error analysis, regime map, and 6 parametric figures.
- **Added:** the asymptote −4α²/15 overlaid on Fig. 10(a).
- **Not done:** comparison with published data. This needs the Keh & Ou (2004) and Faltas & Ragab (2019) tables (\TODO in Sec 5.1).
- None removed.

## References
- Added: Howells 1974, Durlofsky & Brady 1987, Talbot et al. 1980, Spielman & Goren 1968. These close 2 Introduction TODOs and support the regime assumption.
- The bib now has 24 entries, all cited. The four "citation as subject" lint hits are author-named citations, which the house style allows.

## Mathematics to appendices
None moved. The body mathematics is short and in use, and the 1st-draft plan approved by the author deliberately moved App B into Sec 3.2. There is 1 appendix (geometry, force formula).

## Self-overlap
- Compared with 9 other projects in papers/; `inputs/prior/` is empty.
- One 12-word run, in the collocation least-squares sentence (shared with the "two aerosol spheres" paper), was rewritten. The result is now CLEAN.
- No reused figures.

## Checks
- `compile`: static only (no LaTeX here). 24 cites, 72 labels, 10 TODOs, no problems.
- `layout`: no overflow candidates.
- `lint`: house-style lists empty except the author-named citations; mean sentence 32.4 words.

## Update after the Faltas & Ragab (2019) paper
- **C_h sign resolved:** the paper now uses their convention, −Ch* with Ch* = C_mC_hℓ/(C_s b). The code, Fig. 9 data (exact linear transform) and numbers were updated; nothing was rerun. A conducting particle reverses at Ch* ≈ 0.24.
- **Sphere limit:** eq:U0 is identical to their eq. (36) (symbolic check). The results text now says so.
- **Drag:** they used the moving-body formula and the α²/9 drag, so there is no discrepancy.
- **Credited to them:** the force formula, the free drag and the Darcy scalings are no longer claimed as new.
- **New key results 4–5:** conducting-particle amplification and reversal; exact crossover at α = 9.239.

## For the authors to do
1. Add the clear-gas comparison with Keh & Ou (2004) at α = 0 (the sphere comparison with Faltas & Ragab is done).
2. Cite Lamb (Hydrodynamics) and check Mohan & Brenner on the invariance (2 TODOs).
3. Put earlier papers or theses in `inputs/prior/` and rerun `rp.py overlap`.
4. Compile on Overleaf and send main.log for the layout check.
5. When convenient, run `rp.py build`. It will regenerate Fig. 2 and Fig. 9 under the new C_h convention, which should reproduce the converted data. The `numbers` staleness warning is otherwise only the file-mtime artefact.
