# Figure review

All curves are the co-author's (cut from the PDF as vector graphics, not recomputed). Each was checked against what
physics predicts and against the numbers in the text and tables.

| Fig. (paper) | PDF | Expected from physics | Seen | Verdict |
|---|---|---|---|---|
| 1 schematic | 1 | geometry, parameters, no BCs | TikZ, PDF notation | valid |
| 2 streamlines, equal | 2 | no-slip wall confines flow (eddy), free surface lets fluid run along it | ring vortex vs. none | valid |
| 3 streamlines, unequal | 9 | larger upper sphere displaces more fluid, vortex moves out | as expected | valid |
| 4 F vs a1/z0, wall slip | 3 | common value at a1/z0 = 0; F1 monotone up; stickier wall larger; ratio -> 4 near contact (one slipping surface) | 0.673 common; 3.80 at 0.995 | valid |
| 5 F vs a1/z0, size ratio | 11 | sphere-1 curves merge near wall (lubrication dominates) | within 0.2% at 0.995 | valid |
| 6 F vs βw, equal | 5 | monotone in stickiness (Chen & Keh 2025); bounded between free-surface and no-slip limits | monotone, transition at slip length ~ gap | valid |
| 7 F vs βw, unequal | 13 | monotone; larger upper sphere more sensitive | 34% vs 61% | valid |
| 8 approach to contact | 8 | slope -1 (no-slip wall), coefficient 1 and 1/(4f); logarithmic when both slip | matches Eqs. (19)-(20), Table 8 | valid |
| 9 F vs spacing, equal | 4 | unbounded F1 -> 0.645 (Lai & Keh contact); maximum of F2 with wall (Elasmi) | as expected | valid |
| 10 F vs spacing, unequal | 12 | widely separated: single-sphere values 2.125 and ~1.01 | as expected | valid |
| 11 F vs size ratio | 10 | unbounded panels mirror images under a2/a1 -> a1/a2 | 0.988/0.134 symmetric | valid |
| 12 particle slip | 6 | factor between Basset 3/2 and larger near wall (gap relief) | 1.55 -> 3.35; sphere 2 ~1.5 | valid |
| 13 slip of sphere 1 only | 15 | stickier sphere entrains more fluid, shields neighbour | F2 decreases | valid |
| 14 slip of sphere 2 only | 16 | same mechanism; saturation near contact | 0.99/0.999 coincide | valid |
| 15 velocity ratio, equal | 7 | linear in U2/U1 (slope H12, H22); spread narrows toward wall | -H12 1.050 -> 0.811 (Table 6) | valid |
| 16 velocity ratio, a2/a1 = 2 | 14 | as Fig. 15; reciprocity H12 a2 = H21 a1 | consistent with Table 9 | valid |

Figure quality: the panels are the co-author's; the legends sit inside the axes above the data, curves distinguishable.
The data files (`figures/data/*.csv`) and plotting scripts are not in this project; `rp.py curves` / `rp.py build`
cannot run until the authors add the solver output.
