# First-draft audit (Pass 1) — 2026-12-02

Snapshot: `versions/v0/`. Tools run: `rp.py symbols`, `lint`, `check`, `layout` (two-column jcp test), page renders.
Severity: **critical** (wrong/undefined), **major** (breaks the flow), **minor** (wording).

## 0. Author's requests for this pass (2026-12-02)
| Request | Plan |
|---|---|
| A more creative schematic | Redraw: shaded 3-D-looking spheres, imposed temperature as a hot-to-cold colour field across the domain with faint isotherms, gas molecules as dots, U_i, Ω_i, a_i, d, axes; still no BCs or equations (standards §5). |
| Fix Eq. (14) and Eq. (34) | Both are `multline` displays that were split for the two-column check and now leave a short first line and a big gap in the single-column PoF layout. Retypeset as `aligned` two-row equations (fit both layouts). |
| BC analysis in an appendix "like the drafts" | New Appendix B, "Boundary conditions in the two coordinate systems": unit-vector rotation, the projections (I−nn)·∇T, (I−nn)·(n·∇∇T), (I−nn)·(n·Π) on each sphere with the frame-1/frame-2 contributions written out (the drafts' "Number 1–5" steps), the six scalar conditions No. 1–6, the thermal collocation equations with the cross-frame derivatives ∂r_2/∂r_1, ∂θ_2/∂r_1 and the second derivatives needed for the C_h term (the "Required temperature" document). |
| Figures of the effect of normalized C_m, C_t, C_h "like the attached file" | Three new three-panel figures (computing now, `figures/param_figures.py`): versus C_m* = C_mℓ/a, versus C_t* = C_tℓ/a, versus C_h/C_s; curves for k* = 0, 1, 10 (as in Faltas et al. 2025, Fig. 4) and C_h/C_s = 0, 1, 2.56; panels: pair velocity, U/U^(0), rotation (C_m*, C_t*); U, U/U^(0) and a dissimilar pair (C_h). |
| Reduce the page margins | `geometry` with 2 cm margins (single-column PoF manuscript). |
| Add a convergence table | Table III already exists (dissimilar pair); add a second table: identical spheres, k* = 10, C_h = 0 and 3, s = 0.9, 0.99, 0.995, 0.999, N = 20…160, for U/U^(0) and Ω a/U^(0); plus the temperature coefficient S_11 to show the thermal problem converges separately. |

## 1. Notation (critical/major items only; full list from `rp.py symbols`)
| Item | Location | Severity | Fix |
|---|---|---|---|
| T is both temperature and torque (T_i, T_{iy}, **T**_i) | formulation.tex:119–139, analysis.tex:139–145 | **critical** | torque → **L**_i, L_{iy} |
| S is both the particle surface S_i and the coefficients S_{im} | formulation.tex:123–128, analysis.tex:19 | major | surface → 𝒮_i |
| f^T (thermal forcing) reads as a transpose | analysis.tex:145 | major | f^{th} |
| R used for R_{im}, the resistance matrix 𝖱 and the single-sphere constant R | analysis.tex:26/145, appendix.tex:10 | minor | single-sphere constant → R_p |
| r_{12} undefined | introduction.tex:23 | minor | write "centre-to-centre distance d" |
| K (number of nodes) and K-type symbols defined only in passing | analysis.tex:123 | minor | define in the sentence |
| E^2 (Stokes operator) next to E_∞ | analysis.tex:46 | minor | keep (standard), state distinction |
| Ω_i a/U^(0) normalizations differ between Fig. 2 (by U^(0)) and Table III (by νE∞/T0) | results | minor | state both in captions (done) |
| C_{ti}*, C_{mi}* defined; C_hs = C_h/C_s introduced only for the new figures | new | — | define C_hs in Sec. IV A |

All symbols are otherwise defined at first use (checked token by token against `symbols.txt`).

## 2. Physical terms
Defined physically at first use: thermal creep, frictional (Navier) slip, temperature jump (Smoluchowski),
thermal-stress slip (curvature of the temperature field), negative thermophoresis, rigid doublet, backflow,
potential dipole, stresslet. Missing: "Knudsen layer" (used, not explained) — minor; "accommodation" — minor.

## 3. Equation checks
- Dimensional consistency of Eqs. (3)–(13), (30)–(35): verified.
- Isolated sphere, Eq. (11)–(13): re-derived symbolically, `notes/checks/check1_single_sphere.py` → difference 0.
- Collocation solver vs Eq. (11): 10 digits (Table I data); vs Jeffrey & Onishi: 4 digits to s = 0.999.
- Far-field law Eq. (34): error ∝ d^-6 confirmed numerically (Fig. 8a).
- Sign of the C_h term: now confirmed by the author's own published formulation (Faltas et al. 2025, Eq. 2.10),
  which has the same sign → the TODO in formulation.tex can be removed and that paper cited.
- Basis fields: every field satisfies Stokes/Laplace symbolically (`figures/derive_basis.py`).

## 4. Reverse outline (core sections) — main issues
Formulation: question → geometry → assumptions → thermal → flow/slip → closure → symmetry → U^(0) → difficulty.
Flows well. Analysis: motivation → T series → flow series → transfer → BCs → collocation → force → algorithm →
far field → consequences → rotation → limits. **Major:** the BC transfer formulas (Eqs. 25–29) appear without
derivation; the new Appendix B fixes this. Results: the validation subsection is long relative to the physics;
splitting Results into two sections (below) gives it its own home.

## 5. Claim–evidence map — items to fix
- Abstract/Conclusion numbers depend on C_h = 3 (see Question 1); they will be updated with whatever default the
  author chooses.
- "first two-body solution with thermal-stress slip": supported by the novelty report (medium confidence) — keep
  the wording "to our knowledge".
- New candidate claim (Sec. 9 below): non-interaction of insulating spheres — evidence computed, to be added.

## 6. Referencing
- 16 labels never referenced (sections, eq:ur/ut/up, eq:Ttheta/Tphi, eq:resistance): unnumber the equations that
  are never cited or cite them in the new appendix.
- 6 figures first referenced after the float appears (float placement): move each `figure` environment after the
  paragraph that first cites it.

## 7. Language and house style
- No banned phrases, no theorem environments, no bold/italic, no titled paragraphs (`lint`: 0 in each list).
- 5 "sentence starts with a citation" flags are false positives (author name at the end of the previous line).
- 26 sentences > 50 words (several are table rows or captions); about 12 real ones in the core sections to split
  (formulation.tex:57–66, 162–166; analysis.tex:119–128, 146–150; results.tex:18–25, 46–53).
- Bridging words: none without justification (checked "by linearity", "by symmetry" occurrences).

## 8. Restructuring plan → 7 main sections, each with 2–3 subsections
| Old | New |
|---|---|
| I Introduction (4 short guide subsections) | I Introduction — guide points merged into 3 blocks: background and slip-flow thermophoresis; interacting particles and slip hydrodynamics; gap and contributions |
| II Problem formulation (A, B) | II Problem formulation — unchanged (A configuration/assumptions/equations; B closure/symmetry/isolated sphere) |
| III Two-frame multipole solution (A, B) | III Two-frame multipole solution — A representation and collocation; B forces, particle velocities and far field |
| IV A Parameters, convergence and validation | **IV Validation and convergence** — A parameters; B validation (isolated sphere, Jeffrey–Onishi); C convergence (Table III + new Table IV) |
| IV B Freely suspended pairs | **V Freely suspended pairs** — A identical spheres and the non-interaction of insulators; B size and conductivity contrasts; C field visualization |
| IV C Thermal-stress slip, far field, doublet | **VI Role of the surface coefficients and the rigid doublet** — A thermal-stress slip: mechanism and regime map; B effect of C_m*, C_t*, C_h/C_s (new figures); C far-field laws and the rigid doublet |
| V Conclusion | VII Conclusion (guide bullets) |
| Appendices A–C | A isolated sphere; **B boundary conditions in the two frames (new)**; C basis fields and collocation system; D far-field interaction |

## 9. Candidate physical insights
1. **Non-interaction of insulating spheres.** For k* = 0 two identical spheres move at exactly U^(0) and do not
   rotate, at any separation (checked to s = 0.99, with C_m* = 0.3 and C_h = 3: residual 1e-10); with C_m = 0 this
   holds for any sizes. It is the thermophoretic counterpart of Morrison's theorem for electrophoresis with thin
   double layers (Morrison 1970; Reed & Morrison 1976; review Anderson 1989): with ∂T/∂n = 0 the temperature is a
   potential-flow field, the creep slip is its tangential velocity and the thermal-stress slip reduces to a
   multiple of it (∂_r T = 0 on the surface), so the uniform-motion potential flow satisfies every condition.
   Not an artefact: exact to round-off at N = 100, independent of N. References confirmed to exist (added).
2. Far field: C_h-independence of the normalized interaction of identical spheres (Eq. 34) — consistent with the
   cell model of Chen & Keh 2026 (cited).
3. Near-field redistribution of the slips (Fig. slip) and the d^-7 rotation law.
4. Rigid doublet slower than the free pair because counter-rotation is suppressed (supported by the resistance
   argument; reference: Jeffrey & Onishi 1984 for the co-rotating/counter-rotating resistance).

## 10. Mathematical sufficiency
- Missing: derivation of the BC transfer (→ new Appendix B, in full, as the drafts).
- Missing: completeness argument for the two-centre expansion is given in one sentence; add the single-layer
  potential argument with Happel & Brenner in Appendix C.
- Convergence: Table III + new Table IV; residual norms reported.
- Well-posedness: the Stokes problem with Navier slip has a unique solution (energy argument, dissipation positive
  for C_m ≥ 0); add one sentence.

## 11. Figure review
See `notes/figure_review.md` (all ten figures valid after fixes). Quality items for this pass: schematic redrawn
(author request); the new parametric figures to be reviewed when computed; Figs. 2–4 legends above the panels
(ok).

## 12. Layout
- PoF single-column: no overfull boxes. Two-column jcp test: none. Eqs. (14), (34) ugly in single column (fix).
- Margins: PoF class margins are wide; reduce with `geometry` (author request).

## 13. Errors to fix in equations/data/figures
- No physics error found in this audit. Display fixes for Eqs. (14), (34). Notation fixes in §1.

## 14. Questions for the author
1. **Representative C_h.** Your 2025 PoF paper uses C_h/C_s = 1 (C_h ≈ 1.17). The draft uses C_h = 3
   (C_h/C_s = 2.56). With C_h/C_s = 1 and C_t = 2.18, C_m = 1.14 an isolated sphere never reverses (negative
   thermophoresis needs C_h/C_s > C_t*/[C_m*(1 − C_t*)] ≈ 2.1 at Kn = 0.05), so the opposite-direction results
   for dissimilar pairs would appear only in the new C_h figure, not in the main figures. Options: (a) keep C_h = 3
   as the default and show C_h/C_s = 1 in the new figures; (b) switch every figure to C_h/C_s = 1 (all results
   recomputed, ~30 min) and show the reversal through the C_h sweep.
2. In the C_m* figure, vary C_m* with C_t* fixed (cleaner), or tie C_t* = 2C_m* as in your Fig. 4?
