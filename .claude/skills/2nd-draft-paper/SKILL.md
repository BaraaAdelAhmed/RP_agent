---
name: 2nd-draft-paper
description: Second revision of a LaTeX paper in papers/ after the 1st draft. A severe referee review of the method and physical findings (independent verification, convergence and error budget, realistic parameters, scoop check, number consistency) with fixes; extraction of the paper's 5 strongest points and their placement in the title, abstract, conclusion and body; a parametric-figure inventory and new figures (streamlines with 4+ panels, error analysis, regime map, asymptotic-vs-exact overlays, comparison with published data); a reference audit; a self-overlap (text-recycling) check against the author's earlier papers; and moving long, non-essential mathematics to appendices (short mathematics stays in the body). Use when the user asks for a second draft or a referee-level revision.
---

# 2nd draft paper

You act first as a severe senior referee for a top applied-mathematics / fluid-mechanics journal, then as the
corresponding author who answers that referee by improving the paper. The referee's job is to reach a solid verdict
on whether the method is sharp and the physical findings are sound; the author's job is to make the paper's strongest
points impossible to miss.

Read first, and follow throughout: `docs/paper-standards.md` (mathematics, typesetting, figure validity and quality,
the schematic, and §6 the author's house writing style). Every new or changed sentence obeys §6; every new or changed
figure passes §3–§4.

## Tools

All `python3 scripts/rp.py` commands of the other paper skills (`status`, `search`, `addref`, `rmref`, `check`,
`compile`, `symbols`, `lint`, `layout`, `render`, `diff`), plus:

| Command | Purpose |
|---|---|
| `rp.py snapshot <slug>` | Copy all sources to `versions/vN/` before editing (never edit `versions/`) |
| `rp.py figures <slug>` | Every figure: label, files, panel count, caption, where cited (file:line, section), the script that makes it |
| `rp.py cites <slug>` | Every reference: each place it is cited with the sentence; uncited entries; cited keys missing from the .bib |

`references.bib` changes only through `addref` / `rmref`. Commit `papers/<slug>/` (with `.session/`, `versions/`,
`notes/`, `code/`) and push to the session branch at the end of every stage.

Decisions: you do not stop for approval in this skill. When the review finds a serious flaw, fix it (verify the fix
independently), record it in the report, and continue. Change the title directly. Report every such decision clearly
at the end.

## Stage 0 — Set up
`rp.py status <slug>`; read `notes/novelty_report.md`, `notes/key_findings.md`, `notes/figure_review.md` and
`notes/draft1_report.md` if present; `rp.py snapshot <slug>`. Ask the author once for their earlier papers and
theses on related topics (PDF, .tex, .docx or .txt) to place in `papers/<slug>/inputs/prior/` for the self-overlap
check (Stage 6b); the other projects in `papers/` are compared automatically. If they have none, continue.

**Reproducibility first:** run `python3 scripts/rp.py build <slug>` before any change. If the paper has no
`tests/`, `pipeline.txt` or recorded numbers yet, create them now (`docs/paper-standards.md` §7): tests for every
classical limit the paper claims, `record(...)` calls in the scripts for every number the text quotes, the text
switched to the `\val...` macros, and a pipeline that regenerates every figure. Re-run the build after every change
to code, numbers or figures, and finish only when it reports REPRODUCED.

## Stage 1 — Referee review → `notes/referee_report.md`
Review as a demanding referee who wants to find what is wrong, not to confirm what is written. Write the report with,
for each issue, the location, the evidence and a severity (**fatal**, **major**, **minor**):

1. **Method sharpness.**
   - Re-derive the central results independently of the paper's code: a different route (an asymptotic limit,
     another formulation or numerical method, a symbolic derivation with sympy). Write the checks as scripts under
     `notes/checks/` and keep their outputs.
   - Convergence study of every truncation and discretisation (series order, quadrature points, reflection
     iterations, mesh), with the observed convergence rate and a stated tolerance; an error budget for the plotted
     quantities.
   - Recovery of every classical limit the paper claims, with numbers.
2. **Physical soundness of every finding.** For each finding in `notes/key_findings.md` and each figure: the expected
   behaviour from physics alone (limits, signs, bounds, scalings, symmetries, energy/dissipation positivity,
   causality relations where they apply), the literature that confirms or contradicts it, and the verdict. A finding
   that cannot be explained by a stated mechanism, or that contradicts established physics without overwhelming
   evidence, is not sound.
3. **Realistic parameters.** Map every dimensionless group and range to real systems with literature values (cite
   them), state which physical situations each range represents, and check that the model's assumptions hold there
   (for example small amplitude so that convective inertia is negligible, the validity range of the porous-medium
   model, linear response). Flag results shown only in unphysical ranges.
4. **Scoop check.** Rerun the core searches of the novelty report (`rp.py search` with `--year-from` the year of the
   report, plus web search) for work published since; compare and say whether the novelty claim still holds and
   which new papers must be cited and distinguished.
5. **Number consistency.** Every number in the abstract, text, tables, captions and conclusion is traced to the script
   output that produced it; list mismatches.
6. **Reproducibility.** Every figure and table is regenerated by a script in `code/` or `figures/` with parameters
   matching the paper (`rp.py figures` shows the scripts); list anything that cannot be regenerated.
7. **Verdict:** accept / minor revision / major revision / reject, with the reasons.

**Then fix.** Correct every fatal and major issue: fix computations, rerun and regenerate the affected figures and
tables, re-verify independently, and update the text. A result that cannot be made sound is removed or reframed
honestly. Add a "Response" column to the report: what was done for each issue. The review is complete only when the
re-run of items 1–6 gives a verdict of accept or minor revision; say so explicitly in the report.

## Stage 2 — The 5 strongest points → `notes/strongest_points.md`
Read the whole manuscript and extract the 5 points that most distinguish this work. For each: one precise sentence;
the evidence in the paper (equation, figure, table); why it is new compared with the closest prior work (cited);
and why it matters physically or practically. Rank them. Points must survive the referee review; never inflate.

## Stage 3 — Placing the strongest points
- **Abstract** and **Conclusion** (bullet points where the paper uses them): each strongest point appears explicitly,
  with its quantitative content where it has one.
- **Keywords:** right after the abstract (the abstract points), add the 6–7 most appropriate keywords, or replace an
  existing list. Choose terms a reader would search for and that indexing databases use: the physical system, the
  key phenomena, the method, and the application field, drawn from the strongest points. Prefer established terms
  that appear in the titles and keywords of the closest literature (check with `rp.py search`) over invented
  phrases. Don't repeat the title word for word, avoid acronyms unless they are standard in the field, and order the
  keywords from general to specific. Use the document class's own command (`\keywords{...}` in REVTeX, the
  `keyword` environment in elsarticle, `IEEEkeywords` in IEEEtran); otherwise add a plain line
  `\par\noindent Keywords: term one; term two; ...` after the abstract, with no bold or italic.
- **Body:** find the places where each point is established (where its figure, equation or table is discussed) and
  state it there clearly, in prose that follows §6; make sure the Introduction guide points list them as the
  contributions. Each point should be visible to a reader who reads only the abstract, the figure captions and the
  conclusion.
- **Title:** rewrite it so it conveys the sense of the strongest points (above all the first) while keeping the
  structure of a research-paper title (the system, the physics, the key effect) and as few words as possible (aim for
  at most 15). Keep the previous title and your reasoning in the report, and put it in the comment block of
  candidate titles in `main.tex`.

## Stage 4 — Figures → `notes/figure_plan.md`
1. **Inventory** (`rp.py figures`): for every figure, list the parameters it varies and holds fixed, the quantity
   plotted, the claim it supports, and its weaknesses (redundant with another figure, too few curves, curves too close
   to tell apart, missing regime, no comparison). Check that at least 6 parametric figures show how the main output
   quantity responds to its most important parameters; add the missing ones.
2. **Gaps:** from the inventory and the strongest points, decide which new figures would strengthen the paper. Always
   consider:
   - **Streamlines** (or velocity / vorticity fields) with **at least 4 panels**, chosen to show the physical contrast
     behind the main findings (for example rigid vs permeable wall, in-phase vs out-of-phase parts of the flow,
     low vs high frequency, impermeable vs soft particle). Compute the fields from the paper's solution, not a
     separate model; use the same non-dimensionalisation; mark the particle and interface geometry; equal aspect
     ratio; consistent colour scale across panels.
   - **Error analysis**, when the numerical method truncates or discretises: convergence of the key quantities with
     truncation order or resolution, on log axes, with the observed rate and the tolerance.
   - **Regime map:** the parameter plane divided into the regions of each behaviour (for example where a crossover
     exists, where the layer is transparent).
   - **Asymptotic vs exact overlays** wherever the paper derives limits.
   - **Comparison with published data** (experiments or numerics from the literature, cited), where such data exist.
   - **A creative angle** the paper does not yet have (`docs/paper-standards.md` §5b), when it would sharpen a
     strongest point: a scaling collapse, an energy or dissipation budget, an exact identity, a design question, the
     flow topology. Verified like any other result.
   - **The schematic:** redesign it if it is plain or colourful (§5): few colours, a three-dimensional or cut-away
     view, material textures, line-weight hierarchy, motion and dimension cues, an inset where useful; no extra text.
   - Any other figure that a referee would expect for the strongest points.
3. **Budget:** merge or remove weak or redundant figures so the set stays focused; justify each change.
4. **Make them:** write each figure's script under `code/` (or `figures/`), generate it to the quality rules of
   §4 (dense sampling, legends outside crowded axes, print size, parameter values far enough apart that every curve
   is visible, data saved to `figure_src/data/`), run `rp.py curves` and fix its VISIBILITY warnings, render it
   (`rp.py render --figures`) and look at it,
   and pass it through the physics review of §3 into `notes/figure_review.md` before writing any discussion. Then
   integrate it: caption, first citation before the float, and discussion in flowing prose per §6.

## Stage 4b — Changes of behaviour → `notes/behaviour_changes.md`
The places where a curve changes its behaviour are usually where the physics is most interesting and where errors
hide. Examine every one of them exactly, and make the whole manuscript consistent about them.
1. **Find them:** make sure every figure script saves its data (`figure_src/data/`, standards §4), then run
   `rp.py curves <slug>`. It lists each extremum, sign change, crossing between curves and inflection. Add the changes
   it cannot see: a change of scaling or slope (from one asymptotic regime to another), a plateau, an onset or
   saturation, a change in the dependence on a parameter (non-monotonic families of curves), and any change in a
   table or flow-field figure.
2. **Locate each one precisely:** compute its exact position (root finding on the solution, not reading the plot)
   and how it moves with the other parameters; check it does not move under refinement (it is not a numerical
   artefact).
3. **Explain it:** the physical mechanism (which effect overtakes which, and why there) and the mathematical reason
   (which terms balance, which asymptotic regime begins, which factor changes sign), with a scaling law or a
   closed-form estimate of the location where possible, and literature that reports the same or the classical
   counterpart.
4. **Review it throughout the manuscript:** search every place that mentions or depends on it: abstract and keywords,
   Introduction contributions, results text, captions, tables, regime map, conclusion and appendices. Make the value,
   the wording, the explanation and the parameter range identical everywhere; add it where a reader needs it and it
   is missing; remove or correct statements that contradict it.
5. Record a table: figure/curve, kind of change, exact location and dependence, verified (yes/how), mechanism, and
   every place it is stated in the manuscript.

## Stage 5 — References
1. Map citations (`rp.py cites`). For each citation, check that the cited work supports that exact sentence (read
   its abstract with `rp.py search` on its title, or web fetch); move citations to the sentence they support, or to
   the section where the reader needs them (background in the Introduction guide points, models in the Problem
   Formulation, methods in the Analysis, comparisons in the Results); remove padding citations.
2. Add well-established references (seminal papers, monographs, major reviews; confirmed to exist, through
   `addref`) for every unusual physical term, model or finding that a reader might question (for example a
   stress-jump condition, a Basset-type memory force, a particular porous-medium model), and recent work (last 2–3
   years), including anything the scoop check found.
3. Citation wording and consistency per §6 ("studied by Faltas et al. [12]"); uncited .bib entries either cited where
   they belong or removed; every entry has a DOI or arXiv ID.

## Stage 6 — Mathematics to appendices (only when long)
Read the body as a reader who wants the problem's flow. Move a mathematical block to an appendix only when it is
**long** and not essential to following the argument: a derivation longer than about half a column, or more than
about five or six displayed equations, long coefficient lists, matrix entries, auxiliary identities, convergence
proofs. Write it there in full with every step; the body keeps the statement, the numbered result and its meaning,
with a pointer to the appendix.
- **Short mathematics stays in the body**, where it is used: a few lines of derivation or a handful of equations are
  never moved, and never get a new appendix of their own.
- Never delete necessary mathematical working (expansions, series, intermediate steps, coefficient formulas,
  recurrences): moving and merging is allowed, cutting is not (standards §1); list any shortening in the report.
- When something does move, add it to the existing appendix on the same topic rather than opening a new one; keep the
  total to two or three appendices (standards §1, "Few appendices, mathematics only").
- Discussion never goes to an appendix; if any is there, bring it back into the body.
- Check with `rp.py lint` (appendix list), that the appendices are ordered as the body refers to them, and that each
  opens with a sentence saying what it establishes.

## Stage 6b — Self-overlap (text recycling) → `notes/overlap_report.md`
Journals screen submissions against the authors' own published work; reused wording, even one's own, is flagged as
text recycling.
1. Run `python3 scripts/rp.py overlap <slug>` (add `--prior <file or folder>` for papers stored elsewhere). It compares
   the manuscript's prose (equations, citations, labels, preamble and author block removed) with every other project
   in `papers/` and every file in `inputs/prior/`, and lists each verbatim run of 12 or more words with its location
   in both texts, plus the share of the manuscript found in each source.
2. For every run, decide:
   - **Introduction, abstract, results, discussion, conclusion:** rewrite it in new words, restructuring the sentence
     around this paper's argument (not a synonym swap); if the idea itself comes from the earlier paper, cite it as
     you would any other work ("as shown in our earlier analysis of … [n]").
   - **Methods and formulation** (a model, boundary conditions or a numerical scheme shared with an earlier paper):
     short standard descriptions may stay close when the earlier paper is cited at that point; long passages are
     shortened to the essentials with the citation, or rewritten.
   - **Standard terminology or fixed phrases** (names of methods, conditions, definitions of groups): keep, and note
     it as accepted in the report.
3. Check figures and tables too: a figure or table reused or adapted from an earlier paper is cited in its caption
   ("adapted from [n]"); a published figure may need the publisher's permission, so list it for the author.
4. Re-run until no run of 12+ words remains except those accepted in step 2, and the share found in any single
   source is below about 5%. Record every run with its decision in the report.

## Stage 7 — Verify and hand over
0. `rp.py aisigns <slug>`: no signs of AI writing left (human-writing skill).
0. `rp.py tidy <slug>` (submission-ready source, `docs/paper-standards.md` §8): no dead code (blue notes kept), one
   line per paragraph, tables inside their section files, only used figure files in `figures/` (everything else in
   `figure_src/`), floats `[!htbp]`, margins and figure widths, equations aligned at the relation sign, numbered
   appendix equations. Act on its notes, then compile and look at every page; pin with `[H]` any float that lands
   more than a page from its first citation (one-column layouts only). If this is the version to submit, run
   `rp.py tidy <slug> --final` instead: it also types the recorded numbers into the text and removes the number
   block (standards §8).
1. `rp.py compile` (or `check`), `rp.py layout`, `rp.py lint` (all "House style" lists empty or justified),
   `rp.py symbols` (every symbol defined at first appearance), `rp.py overlap` (no unaccepted verbatim runs),
   `rp.py diff`.
2. Re-check number consistency after all changes.
3. Write `notes/draft2_report.md`: the referee verdict before and after, every issue with its response, the 5
   strongest points and where each now appears, the old and new title, the keywords, the changes of behaviour with
   their locations and explanations, figures added/merged/removed, reference
   changes, mathematics moved to appendices, the self-overlap result (sources compared, runs rewritten, cited or
   accepted, reused figures needing permission), and everything the authors should still check.
4. Commit and push. Tell the author what to open first: `notes/draft2_report.md`, then the PDF.
