# Outline: structure of `structure_main.tex` filled with the co-author PDF

Rule used: the section order and headings of `structure_main.tex` are kept; every equation, table and figure of the
PDF is placed in it; the mathematics of `structure_main.tex` that disagrees with the PDF is replaced by the PDF's
(notation: viscosity η, slip coefficients 1/β_i and 1/β_w, stickiness parameters β_i a_i/η and β_w a_1/η,
stream function convention of PDF Eq. 1). At most three subsections per section (repository rule), so some
subsections of `structure_main.tex` are merged (marked "merged").

| main.tex section | Subsections (new) | Content from the PDF |
|---|---|---|
| Abstract | – | PDF abstract (prose) |
| 1 Introduction | 1.1 Background; 1.2 Related work and gap; 1.3 Contributions and organisation | Guide points from PDF §1, with citations |
| 2 Mathematical formulation | 2.1 Geometry and coordinate systems (TikZ schematic, Fig. 1, redrawn to the PDF's notation, panels (a) chain, (b) two spheres); 2.2 Governing equations and boundary conditions (merged 2.2+2.3); 2.3 Dimensionless parameters | PDF §2, Eqs. 1–4; Reynolds-number estimate of main.tex kept (air value corrected) |
| 3 General analytical solution for a chain of particles | 3.1 Spherical–cylindrical representation and closed-form wall spectral functions; 3.2 Interaction equations: collocation on the particle surfaces | PDF §3.1–3.3, Eqs. 5–12 (re-expansion / addition-theorem text of main.tex removed: the PDF evaluates the fields directly at the collocation points) |
| 4 Specialization to the two-particle configuration | 4.1 Force, resistance and mobility relations; 4.2 Far field: point-force theory (Table 1); 4.3 Near contact: lubrication with slip | PDF §3.4, §4, Eqs. 13–20, Table 1. The literature paragraph "Equal- and unequal-particle cases" moves to the Introduction points |
| 5 Limiting cases and validation | 5.1 Convergence and the single particle near a plane wall (Tables 2, 3); 5.2 Two particles in an unbounded fluid and near a free surface (Tables 4, 5); 5.3 Comparison with Elasmi et al. and internal checks (+ validation summary table, filled with the PDF's outcomes) | PDF §5 |
| 6 Results and discussion | parameter-range table (Table of main.tex, updated); 6.1 Flow structure and effect of the wall distance and wall slip (Figs. 2, 9, 3, 11, 5, 13, 8; Table 8); 6.2 Effect of the interparticle spacing and size ratio (Figs. 4, 12, 10); 6.3 Hydrodynamic interaction mechanism and resistance behaviour (Figs. 6, 15, 16, 7, 14; Tables 6, 7, 9, 10) | PDF §6–7 (main.tex's four subsections merged into three) |
| 7 Concluding remarks | guide points | PDF §8 |
| Declarations | – | PDF: interests, data availability |
| Appendices | A Fields of the singular solutions; B Hankel representation and wall conditions; C Wall field at a collocation point; D Point-force theory; E Lubrication with Navier slip; F Numerical implementation and convergence (PDF §3.5 + main.tex convergence text, adapted) | PDF App. A–E, §3.5 |

Figures: Fig. 1 TikZ; Figs. 2–16 of the PDF cut as vector PDFs (`figures/extract_figures.py`), not recomputed.
Tables: PDF Tables 1–10 transcribed; main.tex template tables replaced by real ones.
References: PDF reference list, fetched with `addref` (DOI / OpenAlex).
