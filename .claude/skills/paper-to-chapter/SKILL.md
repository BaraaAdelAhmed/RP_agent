---
name: paper-to-chapter
description: Expand a finished paper in papers/<slug>/ (for example after the 2nd-draft skill) into a thesis chapter written so that an undergraduate can follow it - an overview with learning outcomes, nomenclature, an Introduction with physical-concepts, methods and literature-evolution subsections, a step-by-step Mathematical Method section with a worked warm-up problem, a detailed Formulation (coordinates, boundary conditions, dimensional analysis, realistic parameter values), Analysis with algorithm and validation, systematic Results and Discussion, Applications, summary, future work, appendices and references. Use when the user wants to turn a paper into a thesis chapter.
---

# Paper to thesis chapter

You turn a finished journal paper into a thesis chapter. The paper is written for referees; the chapter is written
for a reader who is learning the field: a thesis examiner should find it complete and rigorous, and a final-year
undergraduate should be able to follow every step with pen and paper. The science does not change, and no mathematical working of the paper is dropped: every result,
number and conclusion of the chapter is the paper's, explained more fully. New material is explanation, background,
derivation detail, worked examples and conceptual figures.

## Style for the chapter

Follow `docs/paper-standards.md` §1–§5 (mathematics, typesetting, figure validity and quality, schematic) and these
parts of §6: every symbol defined at its first appearance in the chapter (the reader may start here); acronyms
spelled out at first use in the chapter; author-named citations ("as shown by Faltas et al. [12]"), one citation and
cross-reference style; no step carried by a word ("by symmetry", "can be expressed as" …) without its justification;
no bold or italic in the running text; no remark/lemma/proposition/definition environments.

Relaxed for teaching:
- An explanatory, step-by-step tone is expected in the Mathematical Method section and welcome in derivations:
  motivate each step, show intermediate results, say what each term means. Still no padding or filler phrases.
- Short `conceptbox` boxes (defined in the wrapper: `\begin{conceptbox}{Title} … \end{conceptbox}`) may hold the key
  definitions or a one-paragraph physical picture of a concept. Use them sparingly (a few per chapter), never for
  results.
- The end of the chapter Introduction may give the chapter outline; other sections still open with their purpose,
  not a list of their contents.
- Paragraphs may be longer and more numerous than in the paper, but each still carries one line of argument; no
  titled paragraphs.

## Tools

All `python3 scripts/rp.py` commands. For the chapter, add `--main chapter/main_chapter.tex` to `check`, `compile`,
`symbols`, `lint`, `layout`, `render`, `figures` and `cites`. New:

| Command | Purpose |
|---|---|
| `rp.py chapter-init <slug>` | Create `chapter/` with `main_chapter.tex` (standalone `report` wrapper: compiles alone, bibliography from `../references.bib`), `macros.tex` (the paper's notation macros), `sections/`, `figs/` |

Files: `chapter/chapter.tex` holds `\chapter{…}` and the `\input{sections/…}` list; one file per section in
`chapter/sections/`; new figures in `chapter/figs/` (scripts under `code/chapter/`); the paper's figures are reused as
`figures/…` (the wrapper's `\graphicspath` finds them). New references only through `rp.py addref` (they go into the
shared `references.bib`). Commit `papers/<slug>/` and push at the end of each stage.

## Stage 0 — Set up and plan
1. `rp.py status <slug>`; read the whole paper and `notes/` (strongest points, key findings, figure review, referee
   and draft reports, novelty report).
2. Ask the author only what you cannot know: the publication details for the declaration (authors, journal, status),
   the thesis context (what the earlier chapters cover, so nothing is repeated or contradicted), and any length
   target. Default length: about three times the paper.
3. `rp.py chapter-init <slug>`.
4. Write `notes/chapter_plan.md`: the outline below with the planned subsections, where each part of the paper goes,
   the new material for each section (literature to search, the warm-up problem, conceptual figures, appendices),
   and a page budget per section. Show the outline in chat, then continue.

## Chapter structure

**Front matter of the chapter** (unnumbered, before Section 1):
- Declaration: "This chapter is based on …" with the publication details and the candidate's contribution.
- Chapter overview: the question the chapter answers and why it matters, in one paragraph, followed by 4–6 learning
  outcomes ("After this chapter the reader can …").
- Nomenclature (`sections/nomenclature.tex`, a `longtable`), grouped as Latin symbols, Greek symbols, subscripts and
  superscripts, dimensionless groups, abbreviations. Each entry: symbol, meaning, SI units (or "–"), and the equation
  or section where it is defined. Build it last, from `rp.py symbols --main …`, so that every symbol of the chapter
  is listed.

**1. Introduction**
- Background and motivation: the physical problem and why it matters, in prose.
- Literature background: a smooth, step-by-step evolution from the classical foundations (who established what,
  when) through the key developments and recent work to the open question this chapter answers. Each step says what
  was achieved and what remained open, so the gap and the contribution follow naturally. Search the literature
  (`rp.py search`, web search) well beyond the paper's references; read each abstract before citing.
- Physical concepts and key insights: a reference subsection the reader can return to when the physics gets hard.
  Explain each main physical term in plain words with its physical picture and typical magnitude (for example
  added mass, Basset memory force, oscillatory boundary layer and penetration depth, Darcy and Brinkman flow in
  porous media, stress-jump interface condition), then state the chapter's physical insights in a form a student
  can remember, each pointing to the section that establishes it.
- Mathematical methods and models: an overview of the models (governing equations, porous-medium and interface
  models) and of the solution method, with why each was chosen over the alternatives.
- Contributions of the chapter (from the strongest points) and the chapter outline.

**2. Mathematical Method** (teaching level)
- The idea of the method in plain words, then its history (who introduced it, for which problem, cited) and its
  development through recent literature (variants, extensions, typical applications, known limitations).
- The mathematical ingredients, each explained from first principles as for an undergraduate class (for example
  complex notation for time-harmonic motion, the unsteady Stokes and Brinkman equations, separation of variables in
  spherical coordinates, the special functions that appear and their key properties, integral transforms, the method
  of reflections), with the identities needed; longer background goes to the Mathematical Background appendix.
- A **warm-up problem** solved completely, step by step: a classical simpler case that uses the same tools (for
  example Stokes' second problem of an oscillating plate, or a sphere oscillating in an unbounded fluid), ending with
  the known classical result and its physical meaning, cited. The reader then meets each tool once in its easiest
  setting before the full problem.
- How the method is implemented (analytical steps, then the numerical evaluation), introducing what Section 4 uses.

**3. Formulation**
- The physical configuration in full: geometry, regions, materials and the motion, with the schematic figure.
- Coordinate systems: which are used and why (the symmetry each exploits), where the origin is placed and why, the
  unit vectors, and every relation between the systems (transformation formulas, relations between unit vectors,
  any metric factors needed), shown in a coordinate-system figure.
- Governing equations from the conservation laws, with each assumption stated and justified (and its range of
  validity).
- Boundary and interface conditions, one by one: the condition, its physical meaning, where it comes from and its
  history (who proposed it, cited), and the parameter it introduces.
- Dimensional analysis: a Buckingham-Π walkthrough that derives the dimensionless groups from the dimensional
  parameters; then, for each group, its definition, physical meaning (the ratio of which effects), history and name
  origin, and a table of typical values in real systems (biological layers, AFM, acoustofluidics, …) with sources,
  the range used in the chapter, and the regimes it separates (an order-of-magnitude table).
- The complete dimensionless boundary-value problem, collected in one place.

**4. Analysis**
- The method applied to the formulated problem, step by step, to the analytical or semi-analytical solution (or the
  numerical formulation, when no analytical form exists): each step motivated, intermediate results shown, long
  algebra in an appendix written in full.
- The final formulas for the physical quantities, with their meaning and their classical limits.
- Implementation: a flowchart of the solution algorithm (TikZ figure) and pseudo-code (`algorithm` environment),
  the numerical parameters, the convergence study and the validation against known results (from the paper,
  explained more fully).

**5. Results and Discussion**
Go through every figure and table of the paper (and any chapter figure that shows results) in a systematic way. For
each: what is plotted and for which parameters; the behaviour, with the ranges where each trend holds and the limiting
values; the physical explanation (mechanism, which effect dominates where); the mathematical explanation (which term
or asymptotic regime of Section 4 produces it); and how it advances the chapter's story, leading to the next figure.
Prose throughout; no bullet lists. Numbers must match the paper exactly.

**6. Applications**
For each field where the problem matters (for example biophysics of cells near the glycocalyx, mucus and drug
carriers, AFM-based microrheology, acoustofluidic manipulation, …): how the results apply, a worked quantitative
example with realistic dimensional values, comparison of the chapter's results with results reported in that
literature (cited), and the significance. Do not overstate: say what the model can and cannot capture there.

**7. Summary and key takeaways**: the answers to the overview's question and the learning outcomes, in a short list
of takeaways followed by a paragraph on the limitations and assumptions of the chapter.

**8. Future work** (short): concrete open problems that follow from the chapter, each with why it matters and the
approach you would take.

**Appendices**: Mathematical Background (vector identities, complex notation, the special functions and transforms
with the properties used, each derived or cited); the long derivations moved from the main text, in full; algorithm
and numerical details. **References** at the end (the wrapper prints them).

## Figures
- Reuse the paper's figures; do not alter their data. Captions may be expanded for the student reader.
- Add conceptual figures: a coordinate-system figure (both systems, origin, unit vectors), a method flowchart, and
  intuition sketches (for example the oscillatory boundary-layer thickness compared with the gap and particle size,
  or the flow regions). Sketches that show computed quantities are computed from the chapter's formulas and pass the
  physics review of `docs/paper-standards.md` §3 (record it in `notes/figure_review.md`).
- All figures follow §4–§5; render and look at each one.

## Verify and hand over
0. Follow the `human-writing` skill (`.claude/skills/human-writing/SKILL.md`); `rp.py aisigns <slug> --main chapter/main_chapter.tex --all` shows no unjustified sign.
1. With `--main chapter/main_chapter.tex`: `compile` (or `check`), `layout`, `lint` (the relaxed items above may
   remain; everything else empty or justified), `symbols`, `figures`, `cites`.
2. Every symbol in `symbols` appears in the nomenclature with its units and defining equation; every acronym is in
   the abbreviations list.
3. Every computed number in Results, Applications and the summary is the paper's `\val...` macro (copied into `chapter/macros.tex`
   and kept current by `rp.py numbers`), never retyped; run `rp.py numbers <slug> --main chapter/main_chapter.tex`.
4. Write `notes/chapter_report.md`: the outline with page counts, the new literature added, the warm-up problem, new
   figures, what was moved where from the paper, and what the author should check (in particular the declaration
   and any thesis-level notation conflicts). Commit and push, and tell the author how to compile the chapter on its
   own and how to include it in the thesis (copy `macros.tex` and the wrapper's packages into the thesis preamble,
   `\include{chapter}`).
