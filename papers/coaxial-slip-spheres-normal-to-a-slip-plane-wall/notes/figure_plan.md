# Figure, table and appendix plan (2nd draft)

All curves are now recomputed by an independent implementation of the collocation method (`code/solver.py`), which
reproduces the co-author's tabulated values to all printed digits (see `notes/referee_report.md`). Data in
`figures/data/`, scripts `code/compute_curves.py`, `code/make_figures.py`, `code/streamlines.py`.

## Figures: 16 -> 11

| Old | Parameters varied / fixed | Claim | Decision |
|---|---|---|---|
| 1 geometry | – | schematic | keep |
| 2 stream_equal | wall: no-slip vs free surface | confinement, ring vortex | **merge** with 3 into one 4-panel streamline figure |
| 3 stream_unequal | a2/a1 = 0.5, 2 | size effect on flow | merged into the 4-panel figure |
| 4 wall_equal | a1/z0; βw a1/η | wall resistance, factor ~4 near contact | keep |
| 5 wall_unequal | a1/z0; a2/a1 | sphere 2 sensitivity to size | **remove**: same (a1/z0, a2/a1) plane as Fig. 11 (size ratio), which covers a wider range (0.1–10); key numbers kept in the text |
| 6 wallslip_equal | βw a1/η; a1/z0 | slip acts when slip length ~ gap | keep |
| 7 wallslip_unequal | βw a1/η; a2/a1 | monotonic rise with stickiness | **remove**: repeats the behaviour of Fig. 6; the size dependence is stated in the text |
| 8 contact | gap; βa/η; two walls | three near-contact regimes | keep, **add** the lubrication asymptotes (dashed) and a regime-map panel (c) |
| 9 spacing_equal | spacing; a1/z0 | outer-sphere maximum, weak effect near wall | keep |
| 10 spacing_unequal | spacing; a2/a1 | maximum only when sphere 2 not larger | keep |
| 11 sizeratio | a2/a1; a1/z0 | shielding vs wall | keep |
| 12 particleslip | βa/η (both); a1/z0 | self effect of particle slip | keep |
| 13 slip1 | β1a1/η; a1/z0 | panel (a) repeats Fig. 12(a); panel (b) cross effect | **merge** with 14: one figure with the two cross effects |
| 14 slip2 | β2a2/η; spacing | panel (b) self effect repeats Fig. 12; panel (a) cross effect | merged |
| 15 velratio_equal | U2/U1; a1/z0 | wall screening of H12 | keep |
| 16 velratio_unequal | U2/U1; a1/z0, a2/a1 = 2 | same linear behaviour as Fig. 15 | **remove**; the 35 % screening is read from the merged unequal-sphere table |

New content without a new figure: 4-panel streamlines (merged 2+3); asymptotic-vs-exact overlays and the regime map
in the near-contact figure; the far-field asymptotics stay in Table 1.

## Tables: 12 -> 9

| Old | Decision |
|---|---|
| 1 point force | keep (far-field behaviour, O(ε²) error) |
| 2 convergence | keep (shows slower convergence as the gap closes) |
| 3 Brenner | keep |
| 4 Lai & Keh, unbounded | keep |
| 5 free surface | keep (tests the wall-slip condition) |
| 6 validation summary | **remove**: repeats Tables 2–5 and the text |
| 7 parameter ranges | **remove**: the meaning of each limit is given in Sec. 2.3 |
| 8 near contact | keep (shows the three regimes) |
| 9 + 10 H, identical spheres (no slip / slip) | **join** into one table, side-by-side columns |
| 11 + 12 H, a2/a1 = 2 and 0.5 | **join** into one table |

## Appendices: 6 -> 2

| Old | Decision |
|---|---|
| A fields of singular solutions | merged into new App. A "Fields of the singular solutions and of the wall" |
| B Hankel representation and wall conditions | merged into App. A |
| C wall field at a collocation point | merged into App. A |
| D point-force theory | discussion moved to the body (Sec. 4.1) |
| E lubrication with Navier slip | kept as App. B (full derivation) |
| F numerical implementation and convergence | discussion moved to the body (Secs. 3.2 and 5.1) |
