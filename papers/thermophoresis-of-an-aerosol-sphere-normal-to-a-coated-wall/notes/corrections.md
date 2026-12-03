# Audit of the co-author manuscript: what is wrong or mistakenly formed

All equations (1)-(52) were re-derived by hand: Eqs. (5), (11)-(19), (21), (24)-(25), (29), (32)-(42), (44)-(52)
are correct, and the limits (i)-(v) of Phi are correct. Numbers quoted in the text were cross-checked against
Tables 3-8 and with each other (e.g. 0.392 = 0.151 + 0.241, 60/40 split; 134 = 36 + 56 + 42; U0/Us = -0.0555 and
-0.3125; every gap (b-a)/a of Table 8 from (a/b)_e). Only the items below need a change.

## Content errors
1. Sec. 4.2, Fig. 6 text: "a coating ten times thicker (d/a = 10) changed U/U0 by less than 0.01 at every
   separation". For k* = 0.1 at a/b = 0.99 the manuscript's own values give 0.729 (d/a = 10, Fig. 7) vs 0.7183
   (d/a = 1, Table 6), a change of 0.011. Fix: "by about 0.01 at most".
2. Missing prior work: S. H. Chen, Aerosol Sci. Technol. 31 (1999), "Thermophoretic deposition of a sphere normal to
   a plane surface" (method of reflections, wall or free surface) is the earliest analysis of exactly this bare-wall
   problem and is not cited. Fix: one sentence in the Introduction literature paragraph.
3. Author declarations are written for a single author ("The author has no conflicts", CRediT for one person).
   Fix: plural, three authors; CRediT roles left as \TODO for the authors.
4. Sec. 4.5 / Table 7: wall temperature jump change written as 0.005 while the text of Fig. 16 gives 0.168 -> 0.164
   (0.004). Kept as "0.005" only if unrounded values support it; otherwise harmonise to 0.004 (\TODO for authors,
   values not available to us).

## Formatting errors
5. Table 1, Range column: broken dashes "0.02-–0.99", "0–-0.5", "0–-0.25", "0–-2", "0–-10" -> proper en dashes.
6. Captions of Figs. 5, 12, 14 and 16 say "Dotted line, U/U0 = 1" but these panels have no such line (the y-axis
   ends at 1). Remove the phrase.
7. Fig. 18 caption: "Hatching, uncoated wall" - panel (a) shows no hatching. Replace by "Thick line, wall surface".
8. Fig. 1(a): the label "coating (k_c)" is drawn over the edge of the slab; Fig. 1(b): "T = T_s" is hidden by the
   hatching. The schematic is redrawn.
9. Sec. 4.5 sentence "U0 itself is small [Eq. (9) gives ...], while" - bracket used as a parenthesis; turned into
   a parenthesis.
10. Reference list: any discrepancy with official metadata is listed in notes/reference_map.md.

## To confirm with the authors (not changed)
- Sec. 3.3 software versions (Python 3.12, NumPy 2.5, SciPy 1.18) and the Mathematica cross-check.
- Mean free path of air at 25 C quoted as 67 nm (68 nm is the more common value at 25 C, 66 nm at 20 C).

## Applied in the LaTeX rebuild (2026-12-03)
- Items 1, 2, 3, 5, 6, 7, 8, 9 applied. Item 4 and the two "to confirm" items are \TODO in the text.
- Ref. 40 author order fixed by the official record (Ganatos, Weinbaum, Pfeffer); refs 43-47 now have full pages.
- Refs 1 (Waldmann & Schmitt 1966) and 42 (Chen & Keh 2003, J. Chin. Inst. Chem. Eng.) could not be imported by
  `rp.py addref`; \TODO markers sit where they are cited.
- Subsections merged at the authors' request: 2.3+2.4; 3.3+3.4+3.5; 4.2+4.3; 4.4+4.5+4.6+4.7.
- One sentence reworded for house style: "By the linearity of the problem" now states why (equations and all
  boundary conditions linear in the disturbance; reversing E reverses both).
- Repository rule not met: no solver code, so no tests/pipeline/numbers macros and `rp.py build` cannot report
  REPRODUCED; all quoted numbers are the co-author's.
