# 1st draft report

Snapshot before the pass: `versions/v0/`. Word diff: `notes/draft1_word_diff_v0.txt`. The audit and the plan (approved
by the author: "Approve the plan", gap symbol χ(r)) are in `notes/draft_audit.md`.

## 1. What changed, by section

**Structure:** 7 numbered sections (Introduction through Conclusions) + appendices A–F. The `\section*` declarations
are counted by `rp.py lint` but are not numbered sections.

| Old | New |
|---|---|
| 2 Mathematical formulation | 2 Problem formulation: 2.1 Geometry and coordinate systems; 2.2 Governing equations and boundary conditions (Reynolds-number paragraph moved here, slip-length meaning, uniqueness sentence); 2.3 Dimensionless parameters (a, β defined for identical spheres) |
| 3 General analytical solution | 3 Method of solution for a chain of spheres: 3.1 Representation and closed-form wall spectral functions (linearity, completeness, why the growing exponentials are dropped, why the wall conditions hold for each k, the physical meaning of σ(k)); 3.2 Collocation (why direct evaluation instead of re-expansion; offset θ0); 3.3 Forces, resistance and mobility (moved from 4.1; why only the Stokeslet carries force; why reciprocity survives Navier slip) |
| 4 Specialization to two particles | 4 Asymptotic limits: far field and near contact: 4.1 Point-force theory (Stokeslet strength 𝓕j, Faxén law, wall image defined); 4.2 Lubrication with slip (gap χ(ρ), range of validity, closing paragraph on where each limit holds) |
| 5 Limiting cases and validation | 5 Convergence and validation (unchanged content; case labels C1–C4 pointed to the caption) |
| 6 Results and discussion (3 subs) | 6 Results for two spheres: 6.1 Flow structure and wall confinement (Figs. 2–7); 6.2 Near-contact resistance (Fig. 8, Table 8); 6.3 Pair interaction and wall screening (Figs. 9–16, Tables 9–12). Each subsection opens with its question and closes with what it established |
| 7 Concluding remarks | 7 Conclusions (bullets kept; aligned with results) |

**Notation:** gap h(r) → χ(ρ); Hankel profile g(k,z) → ψ̂(k,z); wall profile h(k,w) → ψ̂_w(k,w); wall profiles
b, d, d′ → 𝓑, 𝓓, 𝓓′; App. E u → v_ρ, r → ρ, ζ → w, P → Π, σ_rr, σ_θθ → τ_ρρ, τ_φφ, cut-off H → L; collocation offset
ε → θ0; ΔM removed; exponential set upright (\e); μ = cos θ defined; shielding (particle–particle) kept distinct from
screening (by the wall). The convergence criterion is now stated in words (old Eq. app_convergence removed).

**Cross-references:** all `\ref`/`\eqref`/"Fig."/"Sec." converted to cleveref; every numbered equation is referenced
except eq:app_own_tangential (end of a \crefrange) and eq:app_legendre (introduced in its own sentence).

**Abstract and Conclusions (Pass 5):** the 23 % claim now states identical spheres at (a1+a2)/d12 = 0.8; the
maximum claim is hedged to a1/z0 = 0.5; "and the slip of its neighbour" dropped (not supported near the wall for slip on
sphere 2, Fig. 14); "Correction of an earlier estimate" → "Comparison with earlier results" with the 0.35 % vs 1.3 %
sensitivity. Introduction organisation bullet updated to the new structure.

## 2. Corrections to equations, data or figures

None to equations or data. Table 8 caption: the "Theory" and "Reynolds with slip" columns are the asymptotic limits
δ → 0 (verified in `tests/test_limits.py::test_table8_theory_columns`); the caption now says so. The Reynolds-number
value for air (Re ≈ 7×10⁻⁶) was already corrected in the earlier pass. Sign check of App. C: ψ̂_w″ + k²ψ̂_w = −2kψ̂_w′
(verified by hand and in `notes/checks/check_derivations.py`).

## 3. Findings in blue

Five `\finding{}` blocks, all cited; see `notes/key_findings.md`. One reference added: Davis, Schonberg & Rallison
(1989), Phys. Fluids A 1, 77 (`davis1989lubrication`). Switch blue off with `\showfindingsfalse` in `main.tex`.

## 4. Checks

- `rp.py compile`: no errors, no undefined references, no overfull boxes. `rp.py layout`: no overflow.
- `rp.py test`: 9/9 pass. `notes/checks/check_derivations.py`: 53/53 sympy checks.
- `rp.py lint`: 7 numbered sections; 0 banned phrases; 0 figure-order problems. Remaining flags are false positives:
  "long sentences" that run through display equations, tables or bullet lists; "short paragraphs" that are the text
  between consecutive displays; "citation as subject" for author-named citations ("Vinogradova [n] found"), which is
  the house style; "XY" (an equation label) and "et al.\" read as a subsection end.
- `rp.py build`: **NOT CLEAN.** Tests pass and the numbers check is clean, but the 15 result figures are vector clips
  from the co-author's PDF (`figures/extract_figures.py`), not recomputed: the collocation solver and its data are not
  in the repository, so the figures and the tabulated values cannot be regenerated here.

## 5. Remaining \TODO items (6)

Stokes (1851), Lorentz (1907, ×2), Chen & Keh (1992), Wakiya (1960), Ladyzhenskaya (1969): old or regional sources with
no database record; add by hand.

## 6. Simulated referee report

1. **Reproducibility.** The solver is not available and the figures cannot be regenerated. *Fix:* deposit the
   collocation code and the curve data (CSV) with the paper; add the solver to `code/` and its scripts to
   `pipeline.txt` so the build reports REPRODUCED.
2. **Perfectly slipping pair near contact.** No convergence at 2a/d12 = 0.999 with 300 terms. *Fix:* explain the cause
   (logarithmic, not algebraic, near-contact singularity of the stress) and give the bispherical or lubrication
   estimate for this case, or restrict the stated range.
3. **Extensional term (Eq. 28).** The O(1) constant and the cut-off L are left undetermined. *Fix:* fit the O(1) term
   from the collocation data for two or three slip-length pairs, and state the matching condition between the plug-flow
   region and the outer flow.
4. **Comparison with Elasmi et al.** The disagreement on the maximum at δ = 0.01a1 rests on their Stokeslet-number
   sensitivity. *Fix:* add a convergence table for this case (M = 60–160) and, if possible, the boundary-integral result
   at higher resolution.
5. **Parameter realism.** The slip lengths that matter (ℓ ~ gap ~ 0.1a1) should be related to measured values (tens of
   nm to μm). *Fix:* add one sentence in 2.3 converting β a/η to physical slip lengths for a 1–10 μm particle.
6. **Mobility results.** Eq. (21) is given but no mobility (force-prescribed) result is shown. *Fix:* add one figure of
   the settling velocities of a pair of equal-density spheres approaching a slip wall, or remove the claim from the
   Conclusions' "Use" bullet.
7. **Chains longer than two.** The method is formulated for N spheres but results are for N = 2 (and the unbounded
   three-sphere check). *Fix:* add one result for N = 3 near the wall or state the restriction in the title/abstract.
8. **Novelty search.** The stage-2 literature search was partial (Semantic Scholar rate-limited). *Fix:* complete the
   search before submission (the 2nd-draft skill does this).
