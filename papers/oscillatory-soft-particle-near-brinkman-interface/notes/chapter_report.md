# Thesis chapter report

Chapter: `chapter/chapter.tex` (standalone wrapper `chapter/main_chapter.tex`), "Added-mass crossovers and
high-frequency transparency of a soft particle oscillating near a porous layer". Compiles cleanly: no LaTeX errors, no
undefined references, no overfull boxes; 48 pages (A4, 11 pt, 2.5 cm margins), against 28 for the paper.

## Outline and pages
| Part | Pages | Content |
|---|---|---|
| Declaration, overview, learning outcomes | 1–2 | 6 learning outcomes |
| Nomenclature | 2–4 | longtable: Latin, Greek, sub/superscripts, dimensionless groups, abbreviations; units and defining place |
| 1.1 Introduction | 4–8 | background; literature evolution (Stokes 1851, Basset 1888, Faxén 1922, Brenner 1961, Brinkman, Beavers–Joseph, Saffman, Ochoa-Tapia–Whitaker, soft particles, unsteady near-wall work, Zhang et al. 2023, Faltas et al.); concept boxes; models and methods; contributions and outline |
| 1.2 Mathematical method | 8–12 | idea and history; six ingredients; warm-ups: Stokes' second problem and the oscillating sphere (full derivation of B, C, tractions, $-6\pi(1+\lambda+\lambda^2/9)$); implementation |
| 1.3 Formulation | 12–17 | configuration; coordinate systems with new figure; governing equations with five stated assumptions; boundary conditions one by one with history; energy argument for $\beta\le0.5$; Buckingham-Π (14 quantities − 3 dimensions = 11 groups); typical-values table with sources; full dimensionless BVP; observables |
| 1.4 Analysis | 17–25 | decomposition; particle response; Fourier reflection; closure and Neumann series; limits (image added mass, steady limit, transparency law); TikZ flowchart; algorithm; parameters table; convergence and validation (Fig. 9, Table, Fig. 2, FEM) |
| 1.5 Results and discussion | 25–35 | new length-scale figure; every paper figure (3–8) and Table of sensitivity, each with what/behaviour/physics/mathematics/link |
| 1.6 Applications | 35–37 | AFM worked example incl. inverse use of the transparency law ($f_\downarrow=3.4$ MHz → $\alpha_p\approx19.8$, $\sqrt{k_p}\approx0.51\,\mu$m); acoustofluidics ($b=5\,\mu$m); mucus carriers; glycocalyx; scope stated for each |
| 1.7 Summary, 1.8 Future work | 37–38 | 6 takeaways + limitations; 5 open problems with approach |
| Appendices 1.A–1.C | 38–45 | background (vector identities, complex notation, Bessel kernels, Weyl identity by residues, Neumann series); derivations (energy identity, particle system, $Z_p$ and $Z_w$ derived, interface rows, high-frequency limits); numerics (quadrature, Richardson, FEM, codes) |

## New literature (added with `rp.py addref`, abstracts read)
basset1888iii, faxen1922der, saffman1971boundary, happel1983low, weinbaum2007structure, lai2009micro,
bruus2012acoustofluidics, butt2005force, ochoatapia1995momentuma (OTW II), ohshima2009theory, sugiharaseki2008flow.
These are shared with the paper's `references.bib`; the paper itself does not cite all of them.

## New figures (scripts in `code/chapter/`, physics review in `notes/figure_review.md`)
- `figs/fig_coordinates.pdf`: Cartesian and spherical systems, unit vectors, $\be=\cos\theta\be_r-\sin\theta\be_\theta$.
- `figs/fig_lengthscales.pdf`: $\delta_v/b=\sqrt2/\Wo$ against the gap and the Darcy lengths, with the crossovers.
- TikZ flowchart of the algorithm (in `sections/analysis.tex`).
The paper's figures 1–9 are reused unchanged (captions expanded slightly).

## Moved from the paper
Section II → 1.3 (expanded); Section III → 1.4.1–1.4.6; Section IV and Appendix A → 1.4.7 and 1.C; Sections V–VI → 1.5
and 1.6; Appendices B–D → 1.B (with the $Z_p$, $Z_w$ derivations written out, checked with sympy); conclusion guide
points → 1.7.

## FEM numbers
Per your instruction only the three verified FEM numbers are used in the chapter (1.4.7):
$\Wo_c=3.04$ (closure 2.92), $\Wo_c^{\uparrow}=3.16$ (closure 3.06), $\hat\gamma_{\rm int}(\Wo=3)=0.284$ (closure 0.281), from
`code/fem/sweep_low.json`. The paper's `sections/validation.tex` still carries your earlier text (3.15, 0.280 and
41.2 for the downward crossover); the replacement I proposed in chat is not applied there, awaiting your decision.

## What the author should check
1. Declaration (`sections/front.tex`): co-authors, journal, status and each person's contribution (two TODOs).
2. Thesis-level notation: $\Omega$ is the drag ratio here (not vorticity, which is written $\bm\Omega$ only in 1.2);
   $x$ denotes both a coordinate and $b/h$ (the nomenclature says so); $\hat{\ }$ marks complex amplitudes, Fourier
   transforms and dimensionless quantities by context. Check against other chapters.
3. The chapter uses lettered appendices inside the chapter (1.A–1.C) by redefining `\thesection` in `chapter.tex`
   rather than `\appendix`, so the thesis keeps its own appendix.
4. Length: about 1.7 times the paper's page count; tell me if you want the default target of about three times
   (most room: more worked examples in 1.6, a longer literature review, a derivation of the Brinkman equation by
   volume averaging).
5. Tool note: `rp.py layout` fails with `NameError: SOURCE_SUFFIXES is not defined` (scripts/rp.py line 282);
   overfull boxes were checked through `rp.py compile` instead (none).

## Compile and include
Standalone: `cd papers/<slug>/chapter && pdflatex main_chapter && bibtex main_chapter && pdflatex main_chapter &&
pdflatex main_chapter` (or `python3 scripts/rp.py compile <slug> --main chapter/main_chapter.tex`).
In the thesis: copy `macros.tex` and the packages of `main_chapter.tex` (amsmath, bm, booktabs, longtable, tcolorbox
with the `conceptbox` definition, tikz with arrows.meta/positioning, algorithm/algpseudocode, natbib, cleveref) into
the thesis preamble, put `chapter.tex`, `sections/` and `figs/` in the thesis folder together with the paper's
`figures/` (or adjust `\graphicspath`), and `\include{chapter}`.
