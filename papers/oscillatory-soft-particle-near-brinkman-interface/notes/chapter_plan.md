# Chapter plan — Chapter 1 of the thesis (2026-11-28)

Source: the paper (second draft, `versions/v3` + 2nd-draft changes) and all notes; the independent FEM check
(`code/fem/`, three numbers: Wo_c = 3.04, Wo_c↑ = 3.16, γ̂_int(3) = 0.284). First chapter of the thesis, so nothing to
avoid repeating; it must introduce everything. Target ≈ 2–3× the paper (~60 pages).

## Outline and page budget
| Part | Content | From the paper | New material | Pages |
|---|---|---|---|---|
| Front | Declaration, overview + 6 learning outcomes, nomenclature | title, abstract | outcomes; full nomenclature (longtable) | 4 |
| 1 Introduction | 1.1 background; 1.2 literature evolution (Stokes/Basset → Faxén/Lorentz/Brenner → Darcy/Brinkman/Beavers–Joseph/Saffman/OTW → soft particles → unsteady near-wall → this chapter); 1.3 physical concepts (added mass, Basset memory, Stokes layer/δ_v, Darcy/Brinkman, stress jump, soft particle, crossover) with concept boxes; 1.4 models and methods overview; 1.5 contributions and outline | Intro guide points, strongest points | literature narrative with classical refs (Basset 1888, Faxén 1922, Saffman 1971, OTW II, Happel & Brenner, Ohshima, Weinbaum, Lai, Butt, Bruus) | 9 |
| 2 Mathematical Method | 2.1 idea + history of the hybrid method (method of images/reflections, Faxén, Lamb-type representations, Fourier/Hankel transforms); 2.2 ingredients: complex notation, unsteady Stokes/Brinkman, Helmholtz decomposition, spherical separation, modified spherical Bessel functions, 2-D Fourier transform + Weyl identity, method of reflections; 2.3 warm-ups: (a) Stokes' second problem (oscillating plate, δ_v), (b) sphere oscillating in unbounded fluid → F = −6πμbU(1+λb+λ²b²/9), Basset and added-mass terms; 2.4 implementation overview | Sec. III ideas | full derivations | 10 |
| 3 Formulation | 3.1 configuration (schematic); 3.2 coordinate systems (Cartesian at O, spherical at x₀, Fourier/horizontal), relations, figure; 3.3 governing equations from conservation laws + assumptions with validity; 3.4 BCs one by one with history; 3.5 Buckingham-Π, groups, typical-value table with sources; 3.6 complete dimensionless BVP | Sec. II | coordinate figure, Π walkthrough, typical values (AFM, acoustofluidics, mucus, glycocalyx) | 9 |
| 4 Analysis | 4.1 decomposition; 4.2 particle solution (fields, tractions, force, rigid closed forms); 4.3 Fourier reflection; 4.4 closure + Neumann series; 4.5 limits (inviscid, steady, transparent); 4.6 implementation: TikZ flowchart, algorithm, numerical parameters, convergence (Fig. 9), validation (Table III, Fig. 2, FEM check) | Secs. III–IV, App. B–D | flowchart; FEM description (3 numbers) | 10 |
| 5 Results and Discussion | systematic walk through Figs. 3–8 and Tables II–IV: spectra, flow fields, steady drag, regime map + transparency law, soft particles, sensitivity, acoustic contrast | Secs. V–VI | expanded explanations, length-scale regime figure | 10 |
| 6 Applications | AFM microrheology (worked example b = 10 µm, water), acoustofluidic sorting (worked example), mucus-penetrating carriers, glycocalyx (what the model can/cannot say) | Secs. V–VI applications | dimensional worked examples, comparison with literature | 4 |
| 7 Summary | takeaways mapped to outcomes, limitations | Conclusion | | 1.5 |
| 8 Future work | 5 open problems with approach | Conclusion | | 1 |
| Appendices | A mathematical background (vector identities, complex notation, modified spherical Bessel functions, Fourier/Weyl, Neumann series); B long derivations (rigid sphere closed forms, energy identity, asymptotic limits); C numerical details (interface system, quadrature, FEM) | App. A–D, code | background derivations | 8 |

## Figures
Paper: Figs. 1–9 reused. New: coordinate-system figure (`code/chapter/fig_coordinates.py`), TikZ flowchart (in
the text), length-scale regime figure δ_v/b and Brinkman length vs Wo with gap (`code/chapter/fig_lengthscales.py`).

## Notes
- FEM: use only the three verified numbers (author's request); the paper's FEM paragraph change is still pending the
  author's decision.
- Declaration: publication status unknown → `\TODO`.
