# First-draft audit (Pass 1, 2026-12-08) — no edits made

Scope: Problem Formulation, Analysis, Results (core); Abstract and Conclusion aligned; Introduction stays guide points.
Author's constraint: no re-running of results. The last full `rp.py build` (commit b237397) reported REPRODUCED;
this pass changes text, labels and captions only. No code, data or figure changes are needed.

Severity: **critical** = wrong or undefined; **major** = breaks the reader's flow; **minor** = wording.

## 1. Notation (clashes and gaps found by `rp.py symbols` and reading)

| Symbol | Meaning(s) now | Where | Severity | Proposed fix |
|---|---|---|---|---|
| ξ | (i) Brinkman wavenumber √(τ²+α²); (ii) bipolar coordinate | analysis.tex:33,38–40 vs 65–70; appendix A, C | **critical** (two meanings) | Brinkman wavenumber → λ = (τ²+α²)^{1/2}; keep ξ for the bipolar coordinate |
| χ | (i) rolling ratio Ω_y/U_x; (ii) Lamb interior harmonics χ_n | problem_formulation.tex:104; analysis.tex:26–29 | **critical** | interior harmonics → X_n (χ stays the rolling ratio, as in Figs. 6, 8) |
| ρ | (i) liquid density in Re; (ii) ρ = \|x − x_c\| | problem_formulation.tex:18; analysis.tex:24–29 | **major** | position about the centre → **r**_c, r_c |
| h | (i) centre height; (ii) bed factor h(α) of the delay; (iii) complex step h_s | results.tex:210; analysis.tex:45 | **major** | delay factors → Λ_d(κ), Λ_b(α); complex step → Δ_cs |
| c | (i) focal distance; (ii) rotlet coefficients c_k; (iii) effective depths c_n, c_t; (iv) first-reflection constant c; (v) Stimson–Jeffery a_n…d_n | analysis, results, appendix C | **major** | series coefficients a_k, b_k, c_k → s_k, d_k, r_k (matching **S**, **D**, **R**); drop the generic c in the first-reflection formula (write 9/8, 9/16); Stimson–Jeffery force stated without the a_n…d_n names. c (focus) and c_n, c_t (depths; on Fig. 13 axes) stay |
| a, b | radius a vs generic a, b in J_ν(τ(a+ib)) | analysis.tex:45 | minor | write J_ν(τ(ϱ + iΔ_cs)) |
| k | (i) family index; (ii) Hankel variable in Eq. (laguerre) and App. C, while τ is the wavenumber elsewhere | analysis.tex:67–70 | **major** (two symbols for one quantity) | Hankel variable → τ everywhere |
| s | generating-function variable (App. C) vs new s_k | appendix C | minor | generating variable → ζ |
| subscript i | interior (u_i, p_i, μ_i, **T**_i) vs incident (W_i, P_i, B_i, C_i, App. A) | appendix.tex:29–67 | **major** | incident amplitudes → subscript s (they are the singular members) |
| μ_b | cos η_b vs viscosity μ | analysis.tex:67–70, App. C | minor | → ϖ = cos η_b |
| D, Q, S_j | bed toroidal amplitude D vs dissipation D_ext…; bed amplitude Q vs sensitivity output Q; S_j vs surface S and families **S** | App. A; results.tex:219 | minor | D → C_b; sensitivity output Q → Y; S_p → 𝒮_p; S_j → Γ = σα/η |
| R_n, R_t | first-reflection table columns vs rotlets **R**_k | results.tex:84 | minor | → f_n^{(1)}, f_t^{(1)} |
| A_n, B_n | Stimson–Jeffery coefficients vs A = W'/τ, B_r | appendix C | minor | → 𝒜_n, ℬ_n |
| I | identity tensor vs slip integral I | results.tex:256 | minor | slip integral → I_s |
| φ / ϕ | azimuthal angle ϕ vs approach angle φ (\varphi) | formulation, Figs. 9, 11 | minor | kept (different glyphs, figure axes use φ); flagged to author |
| β | dimensional slip coefficient: no units, no dimensional form | problem_formulation.tex:35 | minor | add "(units Pa s m⁻¹)" |
| γ̇ | shear rate in the slip-length derivation, undefined | results.tex:240 | minor | define |
| g(κ), h(α) | used without definition | results.tex:210 | **major** | define Λ_d, Λ_b in the sentence |
| θ | caption of Fig. 1 mentions θ, which the schematic does not draw | problem_formulation.tex:14 | minor | caption: refer to the force in words, or say θ is defined in Sec. 2.3 |

Everything else in the `symbols` list (234 tokens) is defined at or before first use in the core sections. The
`\val` macros are numbers, not symbols.

## 2. Physical terms
Defined physically at first use: Brinkman screening length, stress jump, permeability parameter, Navier slip,
rolling ratio, wall-correction factor, effective clearance, slip length. Needing a physical gloss: "toroidal" and
"poloidal" modes (analysis.tex:33, add one clause: horizontal shearing flow without vertical velocity vs flow with
vertical velocity); "complex-step differentiation" (fine); "aliases" (analysis.tex:72, say "the coefficients
become oscillatory and inaccurate away from the points").

## 3. Equation checks (independent, `notes/checks/check_draft1.py`, all pass)
- Eq. (finf): re-derived with a sympy stream-function solution of the unbounded slip drop; identical; HR and
  slip-solid limits recovered.
- Eq. (slip_length) and the bound σ > −1/η: re-derived; t_C → −1 (rigid wall) and t_C = 0 (α = 0, η = 1) confirmed.
- Eq. (mean_rotation): factor 3/(8π) confirmed (rigid rotation returns Ω).
- Eq. (laguerre): checked for m = 0 and m = 1 by mpmath quadrature on both sides of the plane: relative error ≤ 6e-16.
- Stimson–Jeffery force sum = 2ℬ_n, so F_z = (4√2π/c)Σℬ_n: confirmed.
- f_tr = (4/3) g_rt from 6π f_tr = 8π g_rt: confirmed.
- Dimensional consistency: all numbered equations are dimensionless in the scaling of Sec. 2.1; the stress-jump
  coefficient μσ/√K made dimensionless by μ/a gives σa/√K = σα/η, since a/√K = α/η (checked by hand).
- Capillary estimate (problem_formulation.tex:35): the gap-pressure argument with the drop radius as lateral scale
  gives Ca ≪ ε³; the local lubrication estimate (lateral scale (2ε)^{1/2}) gives the weaker Ca ≪ ε². Not wrong
  (conservative), but the text should say it is conservative. Minor.

## 4. Reverse outline (core sections)
Formulation: (1) why oblique descent needs both modes → (2) geometry → (3) scaling + Stokes → (4) Brinkman →
(5) assumptions → (6) seven groups + Table 1 → (7) drop conditions → (8) limits κ, β* → (9) plane conditions →
(10) σ meaning, far-field → (11) linearity/modes/symmetry → (12) resistance + f_∞ + reciprocity →
(13) torque-free drop, rotation → (14) descent equations → (15) contact time → (16) three difficulties.
Analysis: (1) strategy → (2) singular series, completeness → (3) interior Lamb → (4) unbounded drop check →
(5) Brinkman Fourier modes → (6) per-wavenumber reflection, t_C → (7) quadrature → (8) collocation, complex step →
(9) loads from coefficients → (10) bipolar harmonics, Laguerre identity → (11) second solution details.
Results: opening + reference state → validation ×4 paragraphs → resistance (α, κ, σ, β*/η) → rotation → paths →
delay → landing angle → map/separability → sensitivity → effective depth → dissipation → slip identity → validity.

Jumps: (a) paragraph 4 of the Analysis (unbounded drop) uses Eq. (loads) before it is introduced (forward reference,
acceptable but move the sentence after Sec. 3.3 or keep the forward pointer). (b) Results: the effective-depth
finding is announced in Sec. 4.2 and explained only in Sec. 4.4, after the whole descent section; the restructuring
below puts it in the same section as the resistance. (c) "Range of validity" refers back to everything; it becomes
the closing paragraph of the descent section. (d) Sec. 4.2 promises "the map of Sec. 4.3 shows how they combine";
fine.

## 5. Claim–evidence map (flags only; all other claims are tied to a figure, table or equation)
| Claim | Where | Issue | Fix |
|---|---|---|---|
| "Validation: … Faxén's far-field law" | abstract.tex:6 | **major**: the paper uses first-reflection (method-of-reflections) estimates, not Faxén's law | "first-reflection estimates" |
| "both conditions are met in the applications of Table 1" | results.tex:268 | **major**: Table 1 is still empty (\TODO) | make conditional: "… once the values of Table 1 are filled; they hold for micrometre drops over beds thicker than a few screening lengths" (or keep a \TODO) |
| g_rt "about twice as large for α = 10" | results.tex:184 | minor: number not recorded or shown | soften to "larger than for either…" |
| "The slip term gives a second, exact use of the budget" vs "first-order" | results.tex:256 | minor: inconsistent | "a second use of the budget, exact to first order in 1/β*" |
| "The sign of the rotation … is a sensitive indicator of σ" | results.tex:184, abstract | minor: suggestive | "could serve as an indicator" |
| "the bed relieves a shear much less than a pressure" | results.tex:135 | minor: mechanism stated without evidence at that point | point to the dissipation budget (bed share 37 % normal, 9 % tangential) |

## 6. Referencing
- Unreferenced labels (23): sub-labels of systems (eq:bc_kin_in, eq:bc_plane_u, eq:bc_plane_n, eq:res_n,
  eq:res_fx, eq:families0/1, eq:app_s1–s4), appendix equations and section labels. Plan: remove the unused sub-labels
  of coupled systems (the system label is referenced), reference eq:stokes_in where the interior problem is used, and
  keep appendix equations numbered (submission rule) with unused labels removed.
- Figure order: all figures cited before they appear, in order (lint: 0). After restructuring, Figs. 13–14 move
  ahead of the descent figures and become Figs. 8–9 (automatic).
- Captions are self-contained; axes carry variables (checked in `figure_review.md`).

## 7. Language and house style (`rp.py lint`)
- Sentence length: mean 35.0 words, 35 % over 40 words, 45 sentences over 50 words (two over 100:
  results.tex:4 spline sentence, 128 words; results.tex:43 Faltas paragraph, 117 words). Target 20–30 mean: split
  all > 45, merge the few short chains.
- Banned: "very" ×2 (results.tex:201, 268). Bridging: "naturally" (results.tex:245) — rephrase ("a length that is
  positive precisely when…"). Also "without restricting generality" (problem_formulation.tex:9) is justified in the
  same sentence (rotation invariance) ✓; "by the divergence theorem" (analysis.tex:58) justified ✓.
- No bold/italic, no \paragraph, no theorem environments, author-named citations throughout ✓. One citation and one
  cross-reference style ✓.
- Section openings: good (questions first). The Analysis opening could state the stake more sharply (accuracy near
  contact is what the descent needs).
- "Organisation of the paper (one sentence)" remains a guide point in the Introduction (allowed there).

## 8. Restructuring plan (5 → 7 main sections; ≤ 3 subsections each)

| Old | New |
|---|---|
| 1 Introduction (3 guide-point subsections) | 1 Introduction (unchanged guide points; organisation bullet updated) |
| 2 Slip droplet near a stress-jump Brinkman half-space (2.1–2.3) | 2 Problem formulation — same three subsections |
| 3 Solution by singularity series… (3.1–3.3) | 3 Method of solution — same three subsections |
| 4 Results: opening paragraph + Table (parameters) + 4.1 Validation | 4 Validation and accuracy: 4.1 Limiting cases with exact solutions (rigid wall, drops/bubbles, Tables 3, 5); 4.2 Comparison with the earlier stress-jump results (Table 4, Fig. 2); 4.3 Convergence and agreement of the two solutions (Table 6, Fig. 3) |
| 4.2 Resistance + 4.4 Effective depth and dissipation | 5 Resistance near the porous bed: 5.1 Permeability, drop viscosity and slip (Figs. 4, 5, 7); 5.2 The stress jump and its admissible range (Fig. 6); 5.3 Effective depth of the bed and the dissipation budget (Figs. 13→8, 14→9) |
| 4.3 Descent + 4.5 Range of validity | 6 Oblique descent: 6.1 Induced rotation (Fig. 8→10); 6.2 Paths and landing angle (Figs. 9→11, 11→12); 6.3 Delay before contact and its separable structure (Figs. 10→13, 12→14, Table 7), closing with the range-of-validity paragraph |
| 5 Conclusion | 7 Conclusion (bullets kept, reordered to the new structure) |

The parameter table (reference state) and the paragraph defining the sweep move to the opening of Sec. 4, where the
first computed numbers appear.

Appendices (3 → 2, mathematics only):
- A "Fourier-space reflection and bipolar harmonics" = old A + old C (both are the mathematics of the two
  representations; C's stream-function check stays as A.3). Nothing cut.
- B "Reciprocity and the energy identity" = old B, extended with the three-line derivation of the power balance used
  in Sec. 5.3 (now only asserted in the body), so the dissipation budget has its derivation.
- No theorem-like environments exist, so none to relocate.

## 9. Candidate physical insights (existing \finding blocks, all with citations)
1. Effective depth c_n/α (collapse 6.4 %) — evidence Fig. 13; check: c_n constant over ε 0.03–0.3 and α 1–30;
   support: Goren (1979), Beavers and Joseph (1967). Keep.
2. Well-posedness σ > −1/η — analytic (verified above); support Ochoa-Tapia and Whitaker (1995). Keep.
3. Faster rolling over a moderately permeable bed — Fig. 8b; check: both solutions, converged; support Goldman et
   al. (1967) as the classical counterpart. Keep.
4. Rotation reversal of drops near a wall — two solutions agree to 1e-6 at ε = 0.1, persists without slip; add
   Lee and Leal (1980), who found rotation reversal near a fluid–fluid interface (already in the bib), as the closest
   classical counterpart. Keep.
5. Separable delay — Fig. 12, 6 %; support: Hadamard–Rybczynski (Happel and Brenner) for the 1/(1+κ) mobility. Keep.
6. Dissipation diverted into the bed — Fig. 14; support Goren (1979). Keep.
7. (Not yet a finding) first-order reciprocal slip estimate — standard reciprocal theorem; stays as text.

## 10. Mathematical sufficiency (standards §1)
- Present: governing equations, all conditions, scaling, groups, assumptions with ranges, representation with
  completeness argument (Lamb families), per-wavenumber system (App. A), loads, convergence study, classical limits,
  reciprocity proof.
- Missing or thin (to add in Pass 2): (i) dimensional form of the Navier slip coefficient; (ii) a sentence that the
  poloidal 4×4 system is non-singular wherever it was solved (only checked implicitly by the solver; I will state
  what was checked, not more); (iii) derivation of the power balance (to App. B); (iv) the order of the neglected
  term in the slip estimate is O(β*^{-2}) — stated ✓; (v) the conservative nature of the Ca estimate.
- No derivation is cut; merging App. C into A only moves text.

## 11. Figure review
`notes/figure_review.md` has a verdict for every figure (Figs. 1–14, all valid). No physics issues. Quality items
from §4 were handled in Stage 4. Schematic (§5): no boundary-condition or equation elements ✓. Only change: Fig. 1
caption (θ). No figure is regenerated (author's constraint).

## 12. Layout
`rp.py layout`: no overfull boxes or oversized floats. Two `subequations` blocks with four rows
(problem_formulation.tex:58 drop conditions; appendix.tex:46 plane conditions in Fourier space): each is one coupled
system read together, so kept (§2 allows this).

## 13. Errors to fix in equations, data or figures
None in equations or data. Text errors: abstract "Faxén" (→ first reflection); validity sentence relying on the empty
Table 1; Fig. 1 caption.

## 14. Questions for the author
1. Approve the symbol renames in item 1 (they touch only the text; Fig. 13 keeps c_n, c_t; figure axes unchanged)?
2. Approve the 7-section structure and the 2-appendix plan?
3. Abstract and Conclusion stay as guide bullets (skill default) — or do you want prose now?
