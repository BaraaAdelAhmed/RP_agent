# 2nd draft report

Open this file first, then `main.pdf` (25 pages; compiles with no errors and no overfull boxes).

## Title and keywords
- Old: "Slow motion of coaxial slip spheres normal to a slip plane wall" (1st-draft title; the other candidates are kept in the comment block of `main.tex`).
- New: **"Wall screening and slip-controlled lubrication of coaxial slip spheres approaching a slip wall"**. It carries strongest points 1 and 2.
- Keywords: Stokes flow; hydrodynamic interactions; particle–wall interaction; Navier slip; lubrication theory; boundary collocation; hydrophobic particles.

## Referee review
The full report is `notes/referee_report.md`.
- Verdict on draft 1: **major revision**. The data could not be reproduced; the convergence rate, the near-contact resolution, chains longer than two spheres and realistic slip lengths were missing.
- Verdict on draft 2: **minor revision**.

Main responses:
- **Independent solver.** I wrote my own solver (`code/solver.py`). It reproduces every tabulated value of the co-author's code to the last printed digit. Every figure and table is now regenerated from it (`pipeline.txt`), and the paper says the results were confirmed by two independent codes.
- **Tests.** `tests/test_solver.py` checks the solver against:
  - Brenner's exact solution;
  - the free surface;
  - Lai & Keh's unbounded pair;
  - reciprocity.
  
  All 15 tests pass.
- **Convergence.** The convergence rate is now discussed in Sec. 5.1. The near-contact table changes by at most 6×10⁻⁶ between M = 270 and 290.
- **New result: three-sphere chain near the wall.** Adding a third sphere changes the drag on the sphere next to the wall by only 0.5 %; the middle sphere loses a third of its drag.
- **Realistic parameters (Sec. 2.3).**
  - Measured slip lengths are now related to the stickiness ranges.
  - A caveat was added: at nanometre gaps the continuum model may not hold.

## The 5 strongest points and where they appear
They are listed in `notes/strongest_points.md`. All five appear in the abstract, the introduction contribution bullets, the results and the conclusions:
1. Wall screening of the pair coupling: −H12 falls by 23 % for identical spheres and 35 % for a2/a1 = 2. These numbers are `\val` macros taken from the data.
2. Three near-contact regimes (1/δ, 1/(4δ), ln 1/δ). Shown in the new regime map, Fig. contact(c), and in Table nearcontact.
3. The extensional (1/3)ln(a/δ) term, which the Reynolds equation with slip omits.
4. The closed-form wall field, in which wall slip enters only through σ(k), validated by two codes.
5. Wall slip acts at slip length ≈ gap (now located exactly at 75–90 % of the gap). Near the wall, the outer sphere carries the sensitivity to its neighbour.

## Figures: 16 → 11; tables: 12 → 9; appendices: 6 → 2
Details are in `notes/figure_plan.md`.

**Figures**
- Merged:
  - the two streamline figures → one 4-panel figure, computed from the solution;
  - the two "slip of one sphere" figures → one cross-slip figure.
- Removed:
  - wall_unequal (repeats the size-ratio figure);
  - wallslip_unequal (repeats wallslip_equal);
  - velratio_unequal (its key number, 35 %, is kept in the text).
- Added to the contact figure: lubrication asymptotes (dashed) and a regime-map panel (c).

**Tables**
- Removed: the validation summary and the parameter ranges (both repeated other material).
- Joined:
  - the two H tables for identical spheres;
  - the two H tables for unequal spheres.
- Every table that shows a behaviour was kept.

**Appendices**
- Old A, B and C were merged into App. A (fields).
- Lubrication with slip stays as App. B.
- The point-force discussion moved into Sec. 4.1; the numerical details moved into Secs. 3.2 and 5.1.

## Changes of behaviour
Details are in `notes/behaviour_changes.md`. Each one was located by root finding on the solver and is stable under M + 20. Corrections to the text:
- Sphere-2 maxima are at spacing 0.244, 0.346 and 0.394 (the text had 0.23, 0.35 and 0.38).
- The minimum is at 0.608 (was 0.62).
- **New:** the maximum of sphere 2 survives up to a2/a1 = 1.25 and is gone by 1.5. The earlier claim "only when not larger" was corrected in the abstract, the results and the conclusions.
- The half-effect wall stickiness was recomputed exactly: βw a1/η = 1.77, 5.36, 10.7 and 20.9.

## References
- All 51 entries are cited.
- Added (with DOIs): Rothstein 2010 and Lee, Choi & Kim 2008, for slip lengths on superhydrophobic surfaces.
- Scoop check for 2025 onwards: no competing work found. Chou & Keh 2025 and Zhou, Vlahovska & Miksis 2025 are related but cover different geometries, so they were not cited.

## Self-overlap
- Against the other projects in `papers/`: clean (≤ 0.2 %).
- Against `inputs/coauthor_manuscript.pdf`: 36.7 % shared wording. This is expected, because the paper was built from that unpublished manuscript. **If that manuscript has been published or posted as a preprint, tell me and I will rewrite the shared passages.**
- You did not supply earlier published papers, so text recycling against them was not checked.

## Still for the authors
- `rp.py build` reports **NOT CLEAN**, for two reasons:
  1. About 150 results are still typed numbers rather than `\val` macros. They were checked by hand against the data.
  2. There are 325 `rp.py curves` visibility warnings, mainly curves that coincide physically (for example βa/η = 0 and 0.1, now said in the caption).
  
  The tests pass and every figure is regenerated by the pipeline.
- There are 6 `\TODO` items left from the 1st draft.
- The perfect-slip pair at 2a/d12 = 0.999 does not converge; this is stated as a limitation.
- For a highlighted diff, run `latexdiff --flatten versions/v1/main.tex main.tex > diff.tex` on a machine with LaTeX.
