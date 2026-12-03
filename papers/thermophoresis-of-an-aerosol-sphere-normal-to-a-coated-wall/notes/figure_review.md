# Figure review

The solver code is not available to us, so Figs. 2-20 are the co-author's figures, cut from
`inputs/coauthor_manuscript.pdf` as vector clips by `figures/extract_figures.py` (no curve recomputed, no data file).
Fig. 1 is redrawn by `figures/schematic.py`. Each figure was checked against the physics and against the numbers
the text and tables quote.

| Fig. | Expected from physics alone | What it shows | Verdict |
|---|---|---|---|
| 1 | geometry, regions, forcing only (no BCs) | redrawn; region parameters only, no overlapping labels | valid after fix (labels) |
| 2 | U/U0 -> 1 as a/b -> 0 (App. C); bare wall: weak k* dependence (Chen & Keh 1995) | yes; values match Tables 3, 6 | valid |
| 3 | bare wall weak in k*; coated: monotone fall with k* (warmer coating under conducting particle) | yes; sign changes consistent with Table 6 | valid |
| 4 | smaller C_t* -> stronger wall effect; lubrication slows near contact | yes; minimum near a/b=0.95 | valid |
| 5 | monotone rise with C_t* | yes; a/b=0.99 shallow minimum consistent with Fig. 4 and Table 6 | valid |
| 6 | d -> 0 recovers uncoated curve; saturation once d >> particle-scale wavelengths | yes; saturation at d/a ~ 1 (text corrected: change at d/a=10 is up to 0.011, not < 0.01) | valid; text fixed |
| 7 | flat for d/a -> 0 and d/a -> inf (limits i, iii) | yes | valid |
| 8 | kc -> inf isothermal, kc -> 0 insulated; creep amplifies the effect | yes; -25% vs -79% | valid |
| 9 | kc -> inf recovers uncoated value 0.617 | yes (0.618 at kc=100) | valid |
| 10 | thin-coating law: contours follow d/kc = const (Eq. 14) | yes (-26.5, -26.5, -26.4%) | valid |
| 11-12 | linear in sigma (creep enters linearly via gamma_m) | straight lines | valid |
| 13-14 | wall slip lowers viscous retardation -> U rises | yes | valid |
| 15 | thin coating = jump raised by d*/kc* (Eq. 14) | curves shifted by 0.1 in C_tw* | valid |
| 16 | thick coating: d*/kc*=10 >> C_tw*, jump irrelevant | flat lines | valid |
| 17 | sigma=0 isolates thermal effect | consistent sums (0.151 + 0.241 = 0.392) | valid |
| 18 | coating gradient = k/kc = 10 x gas gradient; isotherms distorted | yes; caption fixed ("Hatching" -> thick line, panel (a) has none) | valid; caption fixed |
| 19-20 | creep toward hot side; conducting particle warms surface below | stagnation point / no dividing streamline as described | valid |

Captions of Figs. 5, 12, 14, 16: the phrase "Dotted line, U/U0 = 1" removed (no such line in these panels).
