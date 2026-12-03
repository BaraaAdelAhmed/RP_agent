# First-draft report: thermophoresis of an aerosol sphere normal to a coated wall (2026-12-03)

Starting point: the co-author's LaTeX rebuild (`versions/v0`). Output: `main.pdf` (33 pages), word diff in
`notes/draft1_word_diff_v0.txt`. `rp.py build` reports REPRODUCED: every table, figure and quoted number is regenerated
by the scripts in `pipeline.txt` from an independent solver (`code/solver.py`, 12 tests passing).

## 1. What changed, by section

- Abstract, Introduction, Conclusion: written as guide points (authors' request), summarized from the co-author's prose
  (kept as comments in abstract.tex and conclusion.tex). New points are marked [new] in the Introduction: the deposit
  conductivity of EGR soot, Contribution 4 (the thermally neutral particle) and the slip-flow validity of the arrest.
- Structure: 5 to 6 main sections. Sec. 4 shows how the coating changes the role of each parameter (particle, coating,
  wall surface). Sec. 5 explains the mechanism (creep vs thermal force), ranks the parameters and locates the arrest.
- Sec. 2 (Formulation): the Stokes operator was renamed from E² to 𝓔² so it no longer clashes with the gradient E, and
  the shear stress was renamed to Π_rθ so it no longer clashes with the temperature T. Added: the T0 definition, the
  Knudsen layer and the quasisteady justification. The nomenclature table moved here as Table 2. Eq. (6) is split over
  two lines.
- Sec. 3 (Method): the derivation of Φ, the isolated particle (Eqs. iso_R1, iso_U) and the coating temperature
  (Eq. Tc) moved from the appendices into the body. The appendices are reduced to one ("Wall functions and collocation
  integrals"), in line with the new rule of at most 2–3 appendices holding long mathematics only.
- Secs. 4–5: every quoted number is now a `\val…` macro recorded by the pipeline. Tables 3–9 are generated files.
  Table 9 (stable positions) gains the gap in mean free paths (gap/ℓ = [(b − a)/a]·Ct/Ct*) and is ordered by it.
- Figures 2–20: redrawn from the regenerated data. Families use an ordered palette with line styles and a shared legend.
  Fig. 10 uses a diverging map. Figs. 18–20 use solid Ψ contours with a dashed Ψ = 0, and direction arrows.
- Language: long sentences split. House style applied: no bold or italic, author-named citations, and "linearity"
  statements now say why the problem is linear.
- References added (Crossref-confirmed): Batchelor & O'Brien 1977, Swartz & Pohl 1989, Uspal et al. 2015, and
  S. H. Chen 1999 (the earlier work on the bare-wall problem).

## 2. Corrections and differences from the co-author's manuscript (all verified)

| Item | Manuscript | This draft | Verification |
|---|---|---|---|
| Root in k* where coated = uncoated, a/b = 0.95 | 11.9 | 11.3 | N = 140 and halved quadrature change nothing |
| Same, a/b = 0.99 | 6.4 | 6.2 | as above |
| Axial stagnation point above coating (k* = 10) | 0.15a | 0.17a | field check: surface streamline, wall Ψ = 0, v_z → U |
| Fig. 20 isotherm labels | – | differ by about 0.01 | same field code |
| k_c* = 10⁶ vs uncoated wall | "all digits" | 3×10⁻⁷ | `checks.py` (KcInfDiff) |
| Thin coating = added jump | "within 10⁻⁷" | 1.3×10⁻⁷ | `checks.py` (ThinDiff) |
| Effect of d/a = 10 vs 1 | "< 0.01" | 0.011 | `quoted.py` (DSat) |
| Table 9 gap for k* = 100, Ct* = 0.02 | 1.060 | 1.060 (my audit's "1.06" note was wrong) | `arrest.py` |

Tables 3–8 (convergence, validation against Chen & Keh and Keh & Chang, and the coated-wall values) match the
manuscript to every printed digit. Convergence: N = 100 vs 140 differ by at most 1.6×10⁻⁹ at a/b = 0.99. Quadrature
refinement changes U/U0 by 4×10⁻¹³.

Formatting fixes from `notes/corrections.md` were applied: Table 1 dashes; the "dotted line" phrase in captions where
the figure has no such line; the Fig. 18 caption; the schematic redrawn; plural author declarations.

## 3. Findings (shown in blue; `\showfindingsfalse` in main.tex hides the colour)

- F1, thermally neutral particle (Sec. 4.1, new): at k*(1 − Ct*) = 1, R1 = 0 and the particle leaves the uniform
  gradient undisturbed. Coated and uncoated walls then give the same U/U0 at every separation (agreement 10⁻¹⁴). Below
  this value the coating accelerates the particle; above it, the coating slows it. Computed crossover 1.250; analytic
  value 1/(1 − 0.2) = 1.25. Covered by `test_thermally_neutral_particle`. Reference: Batchelor & O'Brien (1977).
- F2, thin coating as a Kapitza-type series resistance (Sec. 4.3). Reference: Swartz & Pohl (1989).
- F3, saturation of the coating effect at d ≈ a (Sec. 4.2). No supporting reference found yet (TODO).
- F4, the arrest as hovering on the wall's own phoretic counter-flow (Sec. 5.3), with a stagnation point 0.17a and
  0.25a above the coating. Reference: Uspal et al. (2015).
- Slip-flow validity of the arrest (Table 9): the reference case stops 0.47ℓ from the coating, which is inside the
  Knudsen layer, so the result there is only qualitative. For Ct* = 0.02 the stop is 30ℓ away, and for k* = 100 it is
  115ℓ away. These cases are inside the slip-flow range, so the abstract and conclusion lead with them.

## 4. Remaining TODOs in the text (10)

1. Waldmann & Schmitt (1966), the book chapter: add to references.bib by hand (no DOI) and cite as the first reference.
2. P. Y. Chen & H. J. Keh, J. Chin. Inst. Chem. Eng. 34, 123 (2003): add to references.bib by hand.
3. Deposit conductivity of EGR soot: confirm the range against Lance et al. (2009).
4. Mean free path of air at 25 °C: 67 nm or 68 nm?
5. Mathematica cross-check (agreement 10⁻⁹ for N = 4): keep only if M. El Sayed confirms.
6. F3 needs a supporting reference.
7. Funding and acknowledgments (declarations.tex).
8–10. CRediT roles of the three authors (declarations.tex).

The co-author's 0.005 vs 0.004 question about the wall jump is settled: the regenerated value is printed by macro.

## 5. Lint items accepted with reason

- Back-matter sections (declarations, data availability) are flagged as "short sections". This is required journal
  format.
- "NOx" flagged as an undefined acronym: it is defined on first use as nitrogen oxides (NO_x).
- The Uspal et al. citation is flagged as off-topic (active colloids): it is cited deliberately as the analogue for F4.
- Eight curve pairs flagged as hard to tell apart (Figs. 2a, 6, 8, 17a): the curves genuinely lie close together, and
  the closeness is the result.

## 6. Simulated referee report

1. Validity of the slip-flow model at the arrest. In the reference case (Ct* = 0.2) the particle stops 0.47ℓ from the
   coating, inside the Knudsen layer, where the jump/slip/creep conditions do not hold.
   Fix: say this explicitly in Sec. 5.3. Base the arrest claim on the small-Knudsen cases (30–115ℓ), as the draft now
   does. Note that the reference-case value is qualitative.
2. Interaction of the particle's and the wall's Knudsen layers. At gaps of a few ℓ the two layers overlap.
   Fix: give a criterion, such as gap/ℓ > 5, and mark points of Figs. 2–17 below it (for example with lighter lines).
3. Quasisteady assumption and the coating's thermal response. The coating is assumed to adjust instantly.
   Fix: compare the conduction time d²/α_c with the particle transit time a/U. For soot deposits this ratio is small;
   one sentence with numbers would close the point.
4. Physical relevance of k_c* = 0.1. The claimed EGR application depends on the deposit conductivity (TODO 3).
   Fix: cite measured values and show a figure or table for k_c* in the measured range.
5. Comparison with experiment. There is none.
   Fix: compare the deposition-rate reduction implied by Fig. 17 with fouling-rate data for coated or aged coolers.
   If no such data exist, state it and propose the experiment.
6. Wall creep coefficient σ. Results depend strongly on σ = Csw/Cs for the coating material, which is not known for
   soot.
   Fix: discuss the plausible range from kinetic theory, and state which conclusions survive σ → 0 (F1 does, the
   arrest does not).
7. Novelty of F1. A referee may object that R1 = 0 at k*(1 − Ct*) = 1 is already known for the isolated particle.
   Fix: make clear that the new statement is the independence from the wall at every separation, and cite the
   isolated-particle result.
8. Code availability. "Available from the authors" is no longer accepted by many journals.
   Fix: deposit `code/` and the pipeline in a public archive with a DOI and cite it in the data-availability statement.

## 7. How to see the changes

- Word diff: `notes/draft1_word_diff_v0.txt` ([-removed-] {+added+}).
- Highlighted PDF, on a machine with LaTeX, run inside the paper folder:
  `latexdiff --flatten versions/v0/main.tex main.tex > diff.tex`
- Blue findings: set `\showfindingsfalse` in main.tex before submission.
