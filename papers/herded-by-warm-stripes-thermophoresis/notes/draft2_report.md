# Second draft: report

Open this file first, then `main.pdf`. The snapshot of the first draft is `versions/v3/`; the word diff against it
is `notes/draft2_word_diff.txt`. (`versions/v4/` is the automatic snapshot that `rp.py tidy` took late in this pass, so
use v3 for comparisons.)

## Decisions taken in this pass

The skill gives no approval points, so these decisions were mine. Each one can be reverted.

1. Title. The old title was "Thermophoretic trapping of a spherical aerosol above a micro-heater array". The new one
   is "Creep-driven thermophoretic traps that collect and levitate aerosol spheres above micro-heater arrays" (13
   words). It names the mechanism (wall creep), the two behaviours a reader cannot predict from point-particle
   thermophoresis (collection at a focus and levitation above the hot lines), and the application. The old title and
   the five candidates from Stage 3 are in the comment block above `\title` in `main.tex`.
2. Keywords, after the abstract: aerosol particles; thermophoresis; thermal creep; slip flow; particle–wall
   interaction; particle trapping; micro-heater arrays.
3. The heater-harmonic sentence of the first draft was wrong, so I replaced it with a derivation (item 2 of the
   referee report). The paper now contains a design rule that limits its own application: the wall temperature must
   be smoothed over about a sixth of the period.
4. I extended `code/direct.py` to azimuthal orders m ≥ 2, which the streamline figure needs. The orders 0 and 1, and
   with them every mobility function, are unchanged; the direct-collocation test still passes.
5. I added no separate regime map in (ka, G). The design map S1 already divides the plane into trapped, levitated and
   deposited regions, and P7 gives the same boundaries against ka.
6. Appendix B ("The flow problem by Blake rings") is flagged by the linter as mostly prose. It holds the
   discretisation (ring forces, collocation, quadrature) that a reader needs to reproduce the solver, so I kept it.

## Stage 1: referee review

See `notes/referee_report.md` for the checks, the ten comments with their fixes and the verdict: major revision on
the first pass, accept with minor revision after the fixes. The changes to the manuscript:

- Results, Sec. 5.1: the Faxén correction of a slip sphere now has the factor 1/(1+2λ), checked against the solver.
- Results, Sec. 5.3: a new paragraph derives the trap height above a buried square-wave heater,
  Z_c = (1 - F/β) tanh(Z_c + kδ), as a new numbered equation (eq:square). It gives numbers for PSL and κ = 0.5 and the
  design rule kδ ≳ 1. Script: `code/sensitivity.py`.
- Results, Sec. 5.3: the sensitivity of F to C_h (0 to 4.5) for PSL and silica, and the conductivity at which F
  vanishes.
- Results, Sec. 5.3: the dependence of the levitation limit on the gap cut-off (0.1a, 0.2a). The band survives.
- Results, Sec. 5.3: the Brownian spread at the hot-line node (0.27 μm sideways, 0.18 μm in height, for a gap of
  3.5 μm).
- Analysis, Sec. 4.3: convergence rates with the new figure C1. The thermal truncation error decays as χ^{2N} with
  χ = H - √(H²-1).

## Stages 2 and 3: strongest points and their placement

`notes/strongest_points.md` ranks five points:

1. the creep-driven trap and its design amplitudes;
2. the attracting focus and the closed orbits;
3. hot-line levitation;
4. the exact solution with a known convergence rate;
5. design rules (amplitude, sorting, smoothness of the wall temperature).

Each one appears in:

- the abstract (Results 1 to 4 and Method);
- the conclusion (new bullets for the convergence rate, the robustness of the levitation band, the node's Brownian
  spread, and the heater design rule);
- the introduction contributions (a new bullet on design rules, and the convergence rate added to the solution
  bullet);
- the body, where the figures are discussed.

The abstract's sentence "the amplitude needed falls in proportion to the period" was ambiguous. It now reads "at
fixed settling ratio the amplitude is proportional to the period".

## Stage 4: figures

The inventory and the decisions are in `notes/figure_plan.md`, and the physics review of each new figure is in
`notes/figure_review.md`. Changes:

- New: C1 (convergence, two panels) in the Analysis.
- New: L1 (streamlines, four panels) in the Results, after the thermal lines. It is computed from the full solution
  with orders m = 0 to 8 and compares an insulator with a conductor, and the trap centre with the hot line.
- Changed: N1 has a third panel (far-field approach to Lorentz's reflection value), and the lubrication limit is
  added to panel (a).

## Stage 4b: changes of behaviour

`notes/behaviour_changes.md` lists 14 changes with exact locations. The new numbers in the text are:

- the f_Ω reversal gap 0.053a, which replaces "about 0.05a";
- the zero of f_x of the benchmark particle at H = 3.97, which replaces "between H = 3 and 5";
- the positions of the fastest focus contraction, at ka = 0.12, 0.39, 0.62, 0.81 and trap gaps of 0.5 to 1 radius,
  with the reason from eq:trace.

## Stage 5: references

- Added Maxwell (1879) for thermal creep, cited in the formulation.
- Added Happel and Brenner (1983) for Lorentz's reflection result, cited at the N1(c) discussion.
- `goldman1967slow` is now cited at the parallel-drag test.
- Every citation was checked against its sentence with `rp.py cites`; there are no uncited entries.
- The scoop check (December 2026) found no newer competing work.

## Stage 6: appendices

No mathematics moved. The new derivations (eq:square and the bispherical convergence rate) are a few lines each and
stay in the body. The two appendices are unchanged in content.

## Stage 6b: overlap

`notes/overlap_report.md`: one 12-word run shared with another project in `papers/` (a standard configuration
sentence) was rewritten. The re-run is clean. No prior papers were placed in `inputs/prior/`.

## Stage 7: verification

- `rp.py build`: REPRODUCED. The run deleted the mobility checkpoint, ran the 13 solver tests, regenerated every
  table, figure and number from scratch (18 pipeline steps) and checked consistency. Two builds were needed. The first
  flagged typed parameter values (0.5, 0.2, 1.5, 1.14) that matched the text of some new records, so I removed the
  records that were inputs (kδ, C_h) and gave the others more digits.
- `rp.py compile`: no LaTeX errors, no undefined references, no overfull boxes; 34 pages (31 in draft 1).
- `rp.py layout`: nothing overflows. I looked at the pages with the new figures.
- `rp.py lint`:
  - 6 sections and 2 appendices;
  - mean sentence length 28.6 words;
  - no banned phrases;
  - 23 sentences over 50 words, mostly table rows and display-equation lead-ins counted as one sentence; I split the
    long sentences I wrote in this pass;
  - 12 labels never referenced (section labels kept for cross-referencing).
- `rp.py aisigns`: no AI vocabulary. The 18 "rule of three" candidates are lists of exactly three physical items
  (three velocity components, three Knudsen numbers), so I kept them.
- `rp.py overlap`: clean.
- `rp.py check`: 35 cited keys, 35 entries, no problems.
- `rp.py curves`: 31 visibility notes.
  - They come from the convergence figure (integer truncations, 12 to 20 points by nature), the step-like landing
    fractions of D1(b), and the 21 notes accepted in draft 1.
  - No curve is hidden: every curve was rendered and inspected.
- Number consistency: every number in the abstract, results, captions and conclusion is a `\val` macro. The macro
  values printed after the final build match the statements in the referee report, the strongest points and this
  report.

## For the authors

- The Introduction is still in guide points.
- The blue findings switch to black with `\showfindingsfalse` in `main.tex`.
- To see the changes: the word diff `notes/draft2_word_diff.txt`, or `latexdiff versions/v3/main.tex main.tex` on a
  machine with LaTeX (`diff.tex` is written when latexdiff is available).
- C_h: the author chose to keep C_h = 3 (the value of Chang and Keh 2012) for all results. The sensitivity paragraph
  in Sec. 5.3 stays, so readers can see how the landing side of good conductors would change with C_h.
