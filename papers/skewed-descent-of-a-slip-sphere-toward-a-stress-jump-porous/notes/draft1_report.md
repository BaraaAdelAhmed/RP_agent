# First-draft report (2026-12-08)

Plan approved by the author ("i approve the plan"); audit in `notes/draft_audit.md`. On the author's instruction no
results were re-run: no code, data, numbers or figure files changed. The last full build (commit b237397) reported
REPRODUCED, and every number in the text is still a recorded `\val` macro. Sources before this pass:
`versions/v1/`; word diff: `notes/draft1_word_diff_v1.txt`.

## What changed, by section

- **Structure (5 → 7 sections, 3 → 2 appendices).** `sections/results.tex` was split into
  `validation.tex` (Sec. 4), `resistance.tex` (Sec. 5) and `descent.tex` (Sec. 6). The old effective-depth and
  dissipation subsection now sits in Sec. 5.3, next to the resistance it explains, and "Range of validity" is the
  closing paragraph of Sec. 6.3. Every table and figure block was carried over verbatim (programmatically), so all
  `\val` macros are unchanged; figure numbers changed automatically (old Figs. 13–14 are now Figs. 8–9).
- **Sec. 2 (Problem formulation).** Title shortened. Fig. 1 caption no longer mentions θ (not drawn). The capillary
  condition is now explained as conservative (Ca ≪ ε³ with the drop radius as lateral scale; Ca ≪ ε² with the
  lubrication scale). Units of the slip coefficient β added; the rolling sense of χ defined; Re named; unused
  sub-equation labels removed.
- **Sec. 3 (Method of solution).** Opening states the stake (accuracy near contact). Renames: Brinkman wavenumber
  ξ → λ; interior harmonics χ_n → X_n; ρ → r_c; series coefficients a_k, b_k, c_k → s_k, d_k, r_k; complex step
  h_s → Δ_cs (with the order of the neglected term); Hankel variable k → τ; μ_b → ϖ. Poloidal/toroidal modes glossed
  physically; "aliases" replaced by a description. The m = 0 Laguerre derivation in the body was shortened to a
  pointer, because the full derivation is already in Appendix A.2 (nothing lost).
- **Sec. 4 (Validation and accuracy).** Three subsections: exact limits (Tables rigid, drops), comparison with Faltas
  et al. (Table, Fig. 2, stream-function check), convergence (Table, Fig. 3). First-reflection estimates written
  out (no generic c); table columns R_n, R_t → f_n^(1), f_t^(1).
- **Sec. 5 (Resistance).** Three subsections (permeability/viscosity/slip; stress jump and its bound; effective depth
  and budget). The shear-vs-squeeze mechanism now points to the dissipation budget as evidence. Slip-length
  derivation names γ̇ and the bed flow. Slip integral I → I_s; "exact use" corrected to "exact to first order".
- **Sec. 6 (Oblique descent).** Three subsections (rotation; paths and landing angle; delay and separability). Delay
  factors g(κ)h(α) → Λ_d(κ)Λ_b(α), now defined. The unrecorded "about twice" for g_rt softened to "larger". "Sensitive
  indicator" → "could serve as an indicator". Lee and Leal (1980) cited for the rotation reversal. Sensitivity symbols
  S_p, Q → 𝒮_p, Y. The validity paragraph no longer claims Table 1 supports it (Table 1 is empty; a \TODO marks it).
- **Appendices.** A = old A + old C (Fourier reflection; Laguerre–Hankel identity; stream-function check), with
  incident subscript i → s, bed amplitude D → C_b, S_j → Γ, generating variable s → ζ, Stimson–Jeffery coefficients
  A_n, B_n → 𝒜_n, ℬ_n. B = reciprocity, plus two new derivations that the body relied on without proof: the power
  balance (Eq. app_power) behind the dissipation budget, and the exact reciprocal relation
  f(β*) = f(∞) − J/(6πβ*) behind the first-order slip estimate. Appendix B is flagged by lint as "mostly prose": it
  is a proof, i.e. mathematics, so it stays.
- **Abstract / Conclusion / Introduction.** Abstract: "Faxén's far-field law" → "first-reflection estimates" (what
  the paper actually tests). Conclusion bullets reordered to the new structure; Ca condition aligned; "bubble
  anti-rolls" qualified with ε = 0.05. Introduction: organisation bullet filled with the new sections.
- **Language.** Mean sentence length 35.0 → 27.9 words; sentences over 40 words 35 % → 15 %; banned phrases 2 → 0;
  unjustified bridging words 1 → 0.

## Equation, data and figure corrections
None needed. Independent checks (`notes/checks/check_draft1.py`, sympy/mpmath): f_∞, slip length and the σ bound,
t_C limits, mean-rotation factor, Laguerre–Hankel identity (m = 0, 1; ≤ 6e-16), Stimson–Jeffery force, 4/3
reciprocity factor — all pass.

## Findings
Six blue findings, listed with evidence, artefact checks and supporting references in `notes/key_findings.md`.

## Remaining \TODO items (31)
- Table 1 (application values, 29 cells) and the validity sentence that depends on it.
- Introduction: application citations; prose (by design, guide points).
- Author list and affiliations.

## Checks at hand-over
`rp.py compile`: no errors, no overfull boxes, no problems. `rp.py lint`: 7 sections, 2 appendices, 0 banned
phrases, 0 house-style violations except two false positives ("citation used as subject" for figure references at
the start of a sentence). `rp.py layout`: no overflow; two 4-row `subequations` kept because each is one coupled
system. `rp.py tidy`: clean. The full `rp.py build` was not re-run (author's instruction); run it before submission
(~20 min with cached coefficients).

## Simulated referee report (likely comments and suggested fixes)
1. **Continuum validity near contact.** "Many near-contact results (ε_c = 0.03) lie below the Brinkman validity bound
   ε ≫ η/α = 0.1 for the reference bed." Fix: show the key outputs (landing angle, delay, χ) with ε_c = 0.1 as well,
   or state the conclusions that survive a cut-off at η/α (the delay barely depends on ε_c; the landing angle does).
2. **Comparison with Faltas et al. (2021).** "Why should the reader trust the new values over the published ones?"
   Fix: already supported by an independent stream-function solution at α = ∞; add the convergence of the present
   values with N at δ = 0.9 to Table 4's caption, and offer the data as supplementary material.
3. **Well-posedness for σ < 0.** "Is the poloidal 4×4 system non-singular for −1/η < σ < 0, and is dissipation
   positive?" Fix: report the minimum determinant over τ for the σ family and the sign of D_bed at σ = −0.9 (data
   exist from the sweep; a short check, no new physics runs).
4. **Least-squares floor.** "A 1e-4 floor from collocation is unusual for a bipolar-type method." Fix: discuss
   (or try) Galerkin projection or clustering of collocation points as future improvement; the present floor is
   adequate for all conclusions, which involve changes of 1 % or more.
5. **Physical realism of parameters.** "Which (α, σ, η) correspond to real membranes and biofilms?" Fix: fill
   Table 1 with literature values (author action) and place the reference state within it.
6. **Drop deformation.** "Ca ≪ ε² may fail for low-tension emulsions at ε = 0.03." Fix: give the smallest ε for
   which the results hold for a typical Ca, or add a first-order deformation estimate as future work.
7. **Separable delay.** "Is the separability a coincidence of the chosen ranges?" Fix: state the ranges explicitly
   (done: α = 0.3–100, all κ) and note the physical reason (mobility and permeability act on different parts of the
   gap flow).
8. **Rotation measurement claim.** "Can χ really indicate σ experimentally?" Fix: estimate the angular velocity of a
   10 μm drop for typical settling speeds, or keep the claim as a suggestion (current wording).
