# Paper standards: mathematics, figures and layout

Shared by the `research-paper` and `1st-draft-paper` skills. Read this file before writing or revising the Analysis,
the Results, any figure or the LaTeX layout.

## 1. Mathematical analysis (applied mathematics standard)

The paper is judged as applied mathematics: the analysis must be complete and checkable by a referee.

- **Problem statement:** the governing equations, boundary and interface conditions, conditions at infinity and
  regularity conditions are all stated; the non-dimensionalisation and every dimensionless group are defined; the
  assumptions and their range of validity (in terms of the dimensionless groups) are explicit.
- **Solution method:** every step that a referee needs to reproduce the result is present. State which
  representation is used and why (e.g. the eigenfunction expansion, transform, singularity or reflection method),
  how the unknown coefficients are determined, and the final closed form or linear system.
- **Rigour where it matters:** existence and uniqueness, or well-posedness, are at least argued; truncation of
  series or expansions is justified by a convergence argument or by a convergence study with a stated tolerance;
  asymptotic results state the order of the neglected terms.
- **Checks:** the solution recovers the classical limits (name them and cite the classical results), satisfies the
  symmetries and reciprocity of the problem, and gives physically admissible quantities (for example dissipation
  cannot be negative).
- **Main text vs appendix:** the Analysis section keeps the logic, the key intermediate results and the final results
  (stated in the text with numbered equations, never as propositions; see §6). Any derivation longer than about half a column, routine
  algebra, coefficient lists, matrix entries and convergence studies go to an appendix, **in full detail with every
  step**, and the main text points to it ("the coefficients are given in \cref{app:coeffs}"). An appendix is not a
  dumping ground: it has its own short introduction and the same notation.
- **Never delete necessary mathematical working.** Expansions, series and asymptotic expansions, intermediate
  steps, coefficient formulas and recurrence relations that a reader needs to reproduce a result (for example the
  expansions behind the spheroid thermophoresis coefficients) are kept in full. Consolidating, restructuring or
  moving mathematics means moving and merging it, never cutting it. A derivation may be shortened only where the
  removed steps are trivial (one line of routine algebra) or are given in a cited reference, and the shortening is
  listed in the draft report for the author.
- **Few appendices, mathematics only:** appendices hold long mathematics and nothing else.
  - Discussion, physical interpretation, validation narrative, limitations and parameter choices belong in the body,
    next to the results they explain.
  - Short mathematics stays in the body: a derivation of a few lines or up to about five or six displayed equations
    is kept where it is used, not moved to an appendix.
  - Related material goes into one appendix (for example all coefficients and matrix entries together, all
    convergence and accuracy material together) rather than one appendix per item.
  - Aim for no more than two or three appendices, each with a clear single topic; never create a new appendix for a
    short item when it can stay in the body or join an existing appendix.
  `rp.py lint` lists the appendices with their size and flags those that are mostly prose (discussion to move back)
  or hold only a few displayed equations (to move back or merge).

## 2. Equations: typesetting

- Every display fits within its column (two-column layouts: about 8.6 cm). Break long equations at a relation or a
  binary operator with `multline`, `split` or `aligned`, keeping the operator at the start of the continued line; or
  introduce an auxiliary symbol (defined in the text) for a recurring group. Do not shrink fonts.
- One equation environment holds one idea. Use `subequations` only for a set that forms one system read together (a
  boundary-value problem, an optimisation problem, a set of matching conditions). Split a block of unrelated or loosely
  related equations into separate `equation` environments, each introduced by its own sentence, so that each can be
  referenced and explained on its own. As a rule, more than three or four rows in one block need a reason.
- Number only what is referenced; use `\nonumber`/`equation*` for the rest. Punctuate displays as part of the sentence.
- Wide tables: in two-column layouts a table must fit its column; if it cannot be made to fit by abbreviating headers,
  moving units to the header, or transposing, use `table*` (full width at the top or bottom of a page). Never let a
  table cross the gap between columns or the page margin, and never use `\resizebox` to shrink a table's text below
  the caption size.

**Checking:** `python3 scripts/rp.py layout <slug>` reads the LaTeX log (overfull boxes, oversized floats, by file) and
adds a static estimate for each display row and table. Fix every overfull box above 1 pt. Then look at the pages with
`python3 scripts/rp.py render <slug> --pages a-b` and the Read tool. If LaTeX cannot run in this session, say so and
ask the author to compile on Overleaf and add `main.log` to the project (Overleaf: Logs and output files → Other logs),
then run `layout --log main.log`. A PDF compiled with a different document class than `main.tex` declares does not
show the real layout.

## 3. Figures: physical validity first

A figure that shows wrong physics destroys the credibility of the whole article. Never write a discussion that
justifies a curve before you have established that the curve is right.

For every figure, before discussing it, write down in `notes/figure_review.md`:
1. **Expected behaviour from physics alone**, without looking at the plot: limits (small and large values of each
   parameter), monotonicity, sign, asymptotic slopes and scalings, symmetries, bounds (positivity of dissipation or
   drag, energy bounds, causality / Kramers–Kronig type relations between in-phase and out-of-phase parts where they
   apply), and known values from the literature (with references).
2. **What the figure shows**, checked against each item.
3. **Every disagreement investigated**, not explained away: check the code (units, signs, branch cuts of square roots,
   truncation, resolution, conditioning), rerun at higher resolution, compare against an independent limit or a
   published result. A feature survives only if it persists under refinement **and** has a physical mechanism you can
   state. Record the outcome; if the physics in the figure is wrong, fix the computation, not the text.
4. **Verdict:** valid / valid after fix (what changed) / unresolved (tell the author; do not discuss it as a result).

## 4. Figures: quality

- **Smooth curves:** sample densely enough that no curve shows kinks or polygon edges: at least 200 points per curve,
  logarithmic spacing on log axes, and extra refinement where the curve changes quickly (peaks, sign changes,
  crossovers, near-singular limits). Markers only for discrete data, validation points or sparse reference values.
- **Size and fonts:** produce the figure at its printed width (one column ≈ 8.6 cm / 3.4 in, full width ≈ 17.8 cm /
  7 in) so that fonts print at 8–9 pt, close to the caption size; vector PDF; no titles inside panels; panel labels
  (a), (b), … consistently placed.
- **Axes:** every axis labelled with the symbol and units (or "dimensionless"), the same symbols as the text; sensible
  limits with no wasted space; log axes where the data span decades.
- **Lines and colours:** a colour-blind-safe palette, also distinguishable in greyscale (vary line style or markers
  too); the same parameter value keeps the same colour and style in every figure.
- **Legends:** never covering data. With more than about four entries, or whenever space is tight, place the legend
  outside the axes (to the right or above), use a shared legend for multi-panel figures, or label curves directly.
- **Every curve visible (choosing parameter values):** pick the values of the varied parameter so that each curve is
  clearly separated from its neighbours over the plotted range. If two values give curves that lie on top of each
  other, or nearly so, replace one with a value further away (for example spread the values logarithmically across
  the physical range, and include values on both sides of a regime change), rather than keeping values that look
  evenly spaced but print as one line. Use at most about five or six curves per panel; when one curve must be compared
  closely with another, add an inset or a zoomed panel. Check with `rp.py curves` (below) and by looking at the
  rendered figure.
- **Save the plotted data:** every figure script also writes the data of each panel to
  `figure_src/data/<figure-file-stem>__<panel>.csv` (first line `# xscale=log yscale=linear`, then a header with the x
  column and one column per curve named by its legend label). `python3 scripts/rp.py curves <slug>` reads these files
  and reports curves too close to tell apart, curves with too few points, and every behaviour change along the
  curves (extrema, sign changes, crossings between curves, inflections), so figures can be checked and changes of
  behaviour located exactly.
- **Captions:** self-contained: what is plotted, the fixed parameter values, and what the reader should notice.
- After regenerating, render the figure (`rp.py render <slug> --figures`) and look at it at print size.

## 5. The main schematic figure

The schematic shows the physical configuration, not the mathematics:
- **Include:** geometry and length scales, the coordinate system and origin, each region with its name and material
  parameters (only those that define the region), the forcing or motion (direction and amplitude symbol), and the
  key dimensionless distance(s).
- **Do not include:** boundary or interface conditions (no "no slip", "stress jump", "slip", continuity labels, BC
  equations), governing equations, solution-method elements, or result values. Those belong in the text.
- Symbols identical to those in the text; minimal words; same fonts and colours as the other figures; scaled so that
  labels are legible at column width.
- **A distinguished design: fewer colours, more visual elements.** Make the schematic look designed, not merely
  drawn, without adding any text:
  - a restrained palette: one or two accent hues plus greys (an accent for the moving or active element, greys and
    black for everything else); no rainbow of fills;
  - depth and form instead of colour: a three-dimensional or perspective view, or a cut-away or cross-section that
    shows the inside (for example a core–shell particle cut open); light shading or a soft gradient for curvature;
    a subtle shadow or ground line;
  - texture for materials: hatching or stippling for porous or solid media, fine dots for a permeable layer, a light
    wave line for a free surface;
  - a hierarchy of line weights: heavy outlines for bodies, medium for interfaces, thin for guides and dimension
    lines;
  - visual cues of the physics: arrows for the motion or forcing (a double-headed arrow for oscillation), dimension
    arrows for the key lengths, a small coordinate triad at the origin, and a faint hint of the flow (a few thin
    streamlines or a velocity profile) when it helps the reader picture the problem;
  - an inset or magnified view of the region that matters most (for example the thin shell or the gap), when it adds
    understanding.
  Labels stay limited to the symbols the text defines. Draw it as vector graphics (matplotlib patches, TikZ or
  similar), check it at print size, and keep it consistent with the house style of the other figures.

## 5b. Creative analysis within rigour

Conventional sweeps of the output against each parameter are necessary but are not what makes a paper memorable.
Within the physics and mathematics the problem supports, look deliberately for less conventional angles that reveal
something the standard treatment would miss, for example:
- a scaling collapse or master curve that puts many parameter combinations on one curve, or a similarity variable;
- an energy, dissipation or momentum budget that explains where the force comes from;
- an exact identity, reciprocal-theorem or symmetry argument that gives a result without the full solution;
- asymptotic regimes matched into a uniformly valid approximation, or a simple closed-form estimate checked against
  the full solution;
- an inverse or design question (which parameters give a maximum, a minimum, a zero or a sign change, and why);
- the time domain reconstructed from frequency results (or the reverse), or the flow topology (stagnation points,
  eddies, separation) and how it changes;
- an analogy with another field or system that explains the mechanism.
Every such step meets the same standards as the rest (§1, §3, §7): verified, reproducible and physically
interpreted. Creativity never replaces rigour, and an unconventional result that cannot be verified is not reported.

## 6. House writing style (the author's rules — apply everywhere except the Introduction guide points)

No text may carry the signs of AI writing listed in the `human-writing` skill (`.claude/skills/human-writing/SKILL.md`); check with `python3 scripts/rp.py aisigns <slug>`.

- **Section openings:** open each section with a strong paragraph that states the scientific question the section
  answers, why it matters at this point of the argument, and what is at stake physically. Never list or announce the
  section's contents ("In this section we first …, then …", "This section is organised as …", "The rest of …").
  Also, the paper has no "organisation of the paper" paragraph outside the Introduction guide points.
- **Every symbol defined at its first appearance**: all symbols, including familiar ones (p for pressure, t for time,
  ρ, μ, the imaginary unit i, Re/Im, ∇, the differential d), in the sentence where the symbol first appears, with its
  meaning (and units if dimensional). A notation table supplements this; it does not replace it.
- **Acronyms:** spell out every acronym at its first use in the main text, with the acronym in parentheses ("atomic
  force microscopy (AFM)"), even if the abstract already did; afterwards use only the acronym. Avoid acronyms that are
  used only once or twice.
- **Citing literature as a writer, not as a catalogue:** never write "Ref. [12]", "Refs. [3,4]", "in [12]", "see [12]",
  and never use a citation as the subject of a sentence ("[12] showed"). Name the authors: "as shown by Faltas et
  al. [12]", "studied by Ochoa-Tapia and Whitaker [7]", "following the formulation of Brinkman [3]", "consistent with
  the measurements of Smith et al. [9]". Use "et al." for three or more authors, both names for two. For general
  support, place the citation at the end of the claim ("… decays as Ω² [4,5]."). Take author names from
  references.bib, never from memory. Write "et al." in roman type.
- **One citation and cross-reference style throughout:** one citation command (for example `\cite` in REVTeX; not a
  mix with `\onlinecite`), one cross-reference command for figures, equations, sections and tables (for example
  `\cref` everywhere, or `\eqref` for every equation — not both), and the same printed forms ("Fig."/"Figs.",
  "Eq."/"Eqs.", "Sec.", "Table") everywhere.
- **No titled paragraphs, no paragraph-by-paragraph fragmentation:** no `\paragraph{…}` headings, no bold or italic
  lead-in phrases, no one-idea micro-paragraphs. Plan how to carry the reader through the information and write one
  or two substantial paragraphs per subsection topic, each with a clear progression (the observation, its evidence,
  the mechanism, the consequence), linked by transitions rather than by headings.
- **No bold or italic in the running text** (including "et al." and emphasis of key words); emphasis comes from
  sentence construction. Upright and italic type in mathematics follow mathematical convention as usual. The blue
  `\finding{}` highlight is the only exception, and it is removed for submission.
- **No remark, lemma, proposition, theorem, corollary, definition or assumption environments, and no such labels in
  the text.** Say what is needed directly:
  - a definition becomes a sentence that introduces the quantity where it is first needed;
  - assumptions become a short sequence of sentences (or one paragraph) stating each assumption and why it holds;
  - a result that the flow needs is stated in the text with its numbered equation and its physical meaning, and its
    derivation or proof goes to an appendix, referred to from the text ("the derivation is given in Appendix B");
  - a side result, special case or technical point that interrupts the flow (heavy mathematics, new symbols used
    nowhere else) moves to an appendix, with a one-sentence statement of the consequence in the body; content that
    serves the discussion (a physical interpretation, a limit, an implication) is woven into the body text.
  Remove the theorem-environment definitions from the preamble once nothing uses them.
- **No unjustified bridging words.** A mathematical or physical step is never carried by a word alone. Phrases such
  as "by symmetry", "by linearity", "by superposition", "by reciprocity", "it follows that", "can be expressed as",
  "can be written as", "takes the form", "it can be shown", "one can show", "it is easy to see", "clearly",
  "obviously", "trivially", "straightforward", "readily", "naturally", "without loss of generality", "similarly" or
  "in general" may appear only together with the justification, in the same or the next sentence (or with a pointer
  to the appendix that gives it):
  - symmetry: name the symmetry (axisymmetry about the z axis, reflection in a plane, time-reversal, …) and the
    property of the governing equations and boundary conditions that preserves it;
  - linearity / superposition: state that the governing equations and every boundary and interface condition are
    linear (and homogeneous where required) in the unknowns, so that solutions add, and say which problems are added;
  - a representation ("the velocity can be expressed as …", "the general solution takes the form …"): say why it
    is valid and complete (which equation it solves identically, which theorem or classical result guarantees
    generality, e.g. Lamb's general solution, a Fourier/Hankel transform with its decay conditions), with a citation
    or a derivation in an appendix;
  - "it follows that" / "it can be shown": show the step, or give the two or three operations that produce it and
    put the full derivation in an appendix;
  - reciprocity, energy or uniqueness arguments: name the theorem and its conditions and confirm the problem meets
    them.
  If a justification cannot be given, the statement is an assumption: state it as such, with its range of validity.

`python3 scripts/rp.py lint <slug>` reports violations of these rules ("House style" sections); the symbol rule is
checked against `rp.py symbols`, one symbol at a time.

## 7. Reproducibility: tests, recorded numbers, one-command rebuild

Every result in the paper must be regenerable from scratch by one command, and every quoted number must come from
the computation, not from typing.

- **Solver tests** (`papers/<slug>/tests/test_*.py`): plain functions named `test_*` that check the solver against
  results it must reproduce: every classical limit the paper claims (for example the Stokes drag, the Brenner and
  Faxén wall corrections, the unbounded oscillatory drag with its Basset term), symmetries and reciprocity, and
  admissibility (dissipation not negative). Import the solver from `code/` and compare with
  `from rp_agent.numbers import close` (`close(value, expected, rtol=..., what="...")`), with tolerances that
  reflect the stated accuracy. Keep each test fast (seconds). `python3 scripts/rp.py test <slug>` runs them. Run them
  after every change to the solver; a failing test means the code is wrong, so fix the code, never loosen the test
  to make it pass without a stated reason.
- **Recorded numbers:** every number the text quotes from a computation (crossover frequencies, peak values, ratios,
  scaling exponents, errors, percentages) is recorded by the script that computes it,
  `record("WocLow", value, fmt="{:.3f}", desc="...")` from `rp_agent.numbers` (names: letters only), and appears in
  the LaTeX only as its macro `\valWocLow`. `python3 scripts/rp.py numbers <slug>` writes the macro definitions into a
  marked block in the preamble of `main.tex` (between `% rp-numbers:start` and `% rp-numbers:end`; there is no
  separate `numbers.tex` file, and the block is never edited by hand) and reports macros used but never recorded, typed copies of recorded
  numbers, other typed decimals in the abstract, results, conclusion and captions, and numbers older than the code
  that produced them. Parameter values chosen by the authors (for example α_p = 10) may stay typed.
- **Pipeline** (`papers/<slug>/pipeline.txt`): every script that produces results, numbers, tables or figures, one
  per line, in run order (data first, figures last). Run scripts with `python3 scripts/rp.py run <slug> <script>`
  (it runs them in their folder with the toolkit importable). Scripts read only files that earlier pipeline scripts
  or the author's inputs produce.
- **Rebuild:** `python3 scripts/rp.py build <slug>` runs the tests, then the pipeline, then checks that every figure
  in the paper was regenerated, regenerates and checks the numbers, checks the figure data and the LaTeX, and writes
  `notes/build_report.md` ending in "REPRODUCED" or "NOT CLEAN". A paper is finished only when the build reports
  REPRODUCED.

## 8. Submission-ready source

What is submitted is `main.tex`, `sections/`, `references.bib` and the `figures/` folder, so the source must be
clean. Write it this way from the start, and run `python3 scripts/rp.py tidy <slug>` as the last
step of every draft (it takes a snapshot first and writes `notes/tidy_report.md`):
- **No dead code:** no commented-out text or code, no unused macros, theorem environments, counters or packages.
  The blue-note switch (`\finding`, `\ifshowfindings`) and the `\val…` number macros stay.
- **One line per paragraph:** never hard-wrap prose; each paragraph is one source line, and each equation row is one
  line ending in `\\`. Blank lines separate paragraphs.
- **Tables inside the text:** write each table directly in the section file where it appears; no `table_*.tex`
  files and no `\input` of tables. Numbers in tables come from `\val…` macros (§7), not from generated table files.
- **`figures/` holds only the figure files the paper uses.** Figure scripts, data, logs, previews and unused images
  live in `figure_src/` (figure data for `rp.py curves` in `figure_src/data/`); scripts write the final figure files
  into `../figures`.
- **Floats float:** `\begin{figure}[!htbp]` and `\begin{table}[!htbp]` (full-width `figure*`/`table*`: `[!tp]`), not
  `[t]`. Place each float right after the paragraph that first cites it. If, in the compiled PDF, a float lands more
  than a page away from its first citation or out of order, pin it with `[H]` (`\usepackage{float}`; one-column
  layouts only, never for `figure*`).
- **Margins:** with a standard class (article, report), `\usepackage[margin=2cm]{geometry}`; journal classes (REVTeX,
  elsarticle, IEEEtran) keep their own layout.
- **Figure widths:** `width=r\linewidth` with r = (the figure's natural width) / (the available width), rounded to
  0.05 and at most 1, so fonts print at their designed size (§4). A figure made wider than the space it goes into is
  regenerated at the right width (or made full width), not shrunk.
- **Aligned equations:** multi-line displays use `align`/`aligned` with every row aligned at its relation sign
  (`&=`, `&\le`, …); `gather` is not used.
- **Numbers in the submitted version are typed in the text:** for the version that goes to the journal, run
  `rp.py tidy <slug> --final`. It replaces every `\val…` macro by its value where it is used and removes the number
  block, so the submitted source has plain numbers and no extra file. The values are remembered, so a later
  `rp.py numbers` reports any value that has changed since, with the line to update.
- **Appendix equations are all numbered** (no starred environments, `\nonumber` or `\[ \]` after `\appendix`).
- **Appendices are called "Appendix A", "Appendix B", …** in every reference, never "Sec. A": refer to them with
  `\cref{app:...}` and set the names once in the preamble (`\crefname{appendix}{Appendix}{Appendices}` and the same for
  `subappendix`), with `\crefalias{section}{appendix}\crefalias{subsection}{subappendix}` right after `\appendix`, so
  every document class prints "Appendix A". Never type "Sec. A" or "Section A" by hand.
