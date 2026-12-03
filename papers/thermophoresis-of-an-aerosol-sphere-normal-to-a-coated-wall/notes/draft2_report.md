# 2nd draft report

Snapshot of the 1st draft: `versions/v1/`. Word diff: `notes/draft1_word_diff_v1.txt`. Read this first, then the PDF.

## Author instructions applied
- Funding: "This research received no external funding." Acknowledgments: none (no section).
- Mathematica cross-check confirmed by the authors: the sentence in Sec. 3 is kept (agreement to 10⁻⁹ at N = 4).

## Referee verdict
- Before (1st draft): **major revision**.
- After: **minor revision**. Every issue and its response is in `notes/referee_report.md`. In short:
  - M1: independent check of the coated solution → one-reflection far-field solution (App. A, `fig:asymptotic`),
    agreement to O((a/b)^5).
  - M2: convergence → `fig:convergence`, rate 1.9(1−a/b)^½, error budget 3×10⁻⁸.
  - P1: the arrest rested on Ct* = 0.02 cases with wall coefficients ten times the particle's (bare wall stopped a
    particle, an artefact) → consistent Knudsen scaling, gaps in mean free paths, regime map `fig:regime`.
  - R1: kc* = 0.1 unrealistic for soot → reframed as idealised; soot-like deposit (kc* = 1.5, d/a = 10) added.
  - R3: gravity, Brownian motion and the quasisteady assumption quantified in Sec. 2.
  - P5: bare-wall maxima over k* and small-a/b crossings explained by the far-field series.

## Title
- Old: "Cold but repellent: thermal creep on a low-conductivity coating arrests the thermophoretic deposition of an
  aerosol sphere".
- New (15 words): "A low-conductivity coating arrests the thermophoretic deposition of conducting aerosol spheres on a
  cold wall".
- Why: the revision showed the arrest is for conducting particles only (k*(1−Ct*) > 1, regime map) and that the
  cold-wall context matters, while the 1st-draft title implied every particle; the colloquial "Cold but repellent"
  was dropped for the system–physics–effect structure. Both titles are in the candidate block of `main.tex`.

## Keywords
thermophoresis; aerosol deposition; wall effects; slip flow; thermal creep; heat exchanger fouling; boundary
collocation (general → specific; plain line after the abstract, as the article class has no keyword command).

## The 5 strongest points and where they now appear (`notes/strongest_points.md`)
| Point | Abstract | Introduction | Body | Captions | Conclusion |
|---|---|---|---|---|---|
| 1. Coated wall arrests conducting particles; bare wall never (consistent scaling) | Result 1 | Contribution 1 | Sec. 5.3 (arrest), Table `tab:equilibrium` | `fig:regime`, `fig:stream` | Arrest bullet |
| 2. Neutral conductivity k*(1−Ct*) = 1 | Result 2 | Contribution 2 | Sec. 4 (fig:kp), Eq. `eq:iso_R1` | `fig:regime` dashed line | Neutral bullet |
| 3. Closed-form reflection factor; thin = series resistance; saturation; O((a/b)^4) | Result 3 | Contribution 3 | Eqs. `eq:Phi`, `eq:Phi_thin`, `eq:refl_series` | `fig:map`, `fig:asymptotic` | Reflection-factor bullet |
| 4. Creep controls (61%), parameter reordering | Result 4 | Contribution 4 | `fig:separation`, Table `tab:ranges` | `fig:separation` | Creep bullet |
| 5. Verified solution | Method bullet | Contribution 5 | Sec. 3 | `fig:convergence`, `fig:asymptotic` | Verified-solution bullet |

## Changes of behaviour (`notes/behaviour_changes.md`)
- Sign changes of U (arrest): reference coating a/b = 0.958; thresholds in k*, Ct*, d, kc*, σ, Cmw* listed.
- Switch accelerate ↔ slow: exactly k*(1−Ct*) = 1 at all separations.
- Bare-wall maximum over k*: 1.73 (a/b = 0.5) → 0.71 (0.99), at the neutral value when a/b = 0.639.
- Small-a/b crossings in Figs. 2a, 4a: cubic thermal vs quartic creep terms; reproduced by the far-field solution.
- Near-contact minima: viscous gap resistance. Saturation in d at d ≈ a.
- Bare wall with Cmw* = 0 and Ctw* = 0.2 reverses at a/b = 0.981 (inconsistent coefficients); the text says so.

## Figures
- Added: `fig:convergence`, `fig:asymptotic`, `fig:regime`.
- Merged: the two streamline figures into one 2×2 `fig:stream` (bare k* = 10; coated k* = 10, 0.1, 100).
- Removed: U/U0 vs σ (linear, redundant with `fig:sigma_ab`; roots moved into the text).
- 21 figures in total; plan in `notes/figure_plan.md`, physics review in `notes/figure_review.md`.

## References
Added (via addref): Spagnolie & Lauga 2012, Torquato 2002, Faltas et al. 2026, Chen et al. 2025, Jansen et al. 2025,
Rohne et al. 2025, Goldman et al. 1967, Tsalikis et al. 2024. All 61 entries are cited; every one has a DOI except
three books (Friedlander 1977, Kennard 1938, Cercignani 2000), which have none. Citation wording fixed to the house
style in one place.

## Mathematics and appendices
The far-field derivation (short, ~4 displayed rows) was first written as its own appendix; to respect the
"few appendices" rule it is now a subsection of the single appendix ("Wall functions, collocation integrals and the
far-field approximation"); the body keeps the result `eq:refl_series` and its meaning. No other mathematics moved.

## Self-overlap
`rp.py overlap`: compared with the five other projects in `papers/` and one thesis chapter; no verbatim run of 12+
words; shared 8-word sequences ≤ 0.1% per source. `inputs/prior/` is empty, so the authors' published papers were not
compared (see below). No reused figures.

## Checks
- `rp.py compile`: no errors, no overfull boxes. `rp.py layout`: clean (nomenclature table flagged by the static
  estimate only; no overfull box in the log). `rp.py lint`: house-style lists empty except short paragraphs in the
  declarations (by nature), and 9 "main sections" because Funding, Author declarations and Data availability count
  as sections (6 scientific sections). The lint's acronym item flags "NOx", which is spelled out at first use.
- `rp.py build`: **REPRODUCED** (13 tests pass; every script, figure, table and number regenerated from scratch). Visibility warnings (39) are the intentional close curves of Figs. 2a, 6, 8, 10, 17a and the asymptotic overlay, plus the discrete N axis of the convergence data (31 values of N); justified in `notes/figure_plan.md`.

## For the authors to check
1. **Send your earlier papers and theses** on related topics (PDF, .tex, .docx or .txt) for `inputs/prior/`, so the
   self-overlap check can cover them (Faltas et al. 2026 in particular).
2. CRediT roles (three TODOs in the declarations).
3. Two references to add by hand: Waldmann & Schmitt (1966, in Davies, Aerosol Science) and Chen & Keh (2003,
   J. Chin. Inst. Chem. Eng. 34, 123).
4. The new title and the reframing of kc* = 0.1 as an idealised coating, with the soot-like deposit as the realistic
   case.
5. The deposit values (kc* = 1.5 from Lance et al. 2009; d/a = 10) and the creep coefficient σ = 1 of a deposit
   surface, which is not known.
