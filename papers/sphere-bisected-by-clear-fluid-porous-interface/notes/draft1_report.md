# First draft report

Snapshot before this pass: `versions/v1/`. Audit and approved plan: `notes/draft_audit.md`. Findings: `notes/key_findings.md`. Figure review: `notes/figure_review.md`.

## What changed, by section

**Structure.** The paper went from 5 to 7 main sections with 2 appendices, as approved:

1. Introduction (guide points);
2. Problem formulation;
3. Analysis (Green's function and collocation);
4. Accuracy of the computed resistance (new);
5. Resistance coefficients;
6. Coupling, mobility and flow structure (new);
7. Conclusions.

Appendix A (modal construction) and Appendix B (corner flow) remain. No section has more than 3 subsections.

**§2 Problem formulation**
- Fixed critical item C1: the clear half is resisted by viscous stresses alone.
- Defined the seepage velocity and the Darcy friction at first use.
- Every equation is now referenced. The text says what the impermeability and slip conditions state, and how the resistance blocks are organised.
- §2.3 is now "Resistance matrix, symmetries and dissipation". It adds:
  - the dissipation identity (eq:dissipation);
  - from it, uniqueness and positive definiteness for βs ≥ 0.
- The "why the problem is hard" paragraph moved to the opening of §3.

**§3 Analysis**
- Symbols renamed so that each has one meaning (full list in draft_audit.md):
  - modal generating function ψ;
  - Bessel harmonic 𝒮;
  - traction amplitudes Σ;
  - force amplitudes F̂;
  - Hankel amplitudes χ;
  - complex step η;
  - ring strengths q_i;
  - N_s, γ, N_f.
- The old validation subsection moved to §4. Every appendix equation used is now referenced from here.

**§4 Accuracy (new)**
- §4.1: exact limits and error indicators, including:
  - the Brinkman-sphere traction (eq:brinkman_sphere), which was checked independently;
  - the viscosity duality (eq:duality);
  - the large-α scaling.
- §4.2: setup, convergence and validation, with the three tables moved from the old Results.
- Corrected a claim about convergence. Cases A and D are converged at N_r = 12. Cases B and C drift in the 4th–5th digit because of the corner singularity. Case F converges slowest.

**§5 Resistance coefficients**
- §5.1: translation, permeability, viscosity ratio and slip.
- §5.2: stress jump and rotation. The admissibility of βs < 0 is now argued from the computed positive-definite block, and eq:dissipation is cited for βs ≥ 0.
- §5.3: interaction across the interface (half-sum).

**§6 Coupling, mobility and flow (new)**
- §6.1: rolling and anisotropic diffusion.
- §6.2: load sharing, exchange flow and dissipation. Here the reversal radius is ρ_*, and the dissipation budget is tied to eq:dissipation.
- §6.3: range of validity.

**Appendices**
- Rewritten in the renamed symbols.
- Added:
  - the free-space jump system (eq:app_free_system);
  - the state vectors (eq:app_state);
  - the eight corner conditions as equations (eq:app_corner_wall, eq:app_corner_if);
  - the determinant Δ(ν; λ) (eq:app_corner_det).
- The toroidal tractions are written uniformly.
- The corner discussion moved to the body (§2, §4).
- Narrowed a claim about the shear-free wall. The sign-change search cannot detect roots of even multiplicity, so the text now says only that no non-integer exponent of odd multiplicity lies below 2.5.
- No mathematical working was removed. The m = 1 Hankel amplitudes are written with F̂_± in place of ĝ, ĥ, Q̂, R̂; this is the same algebra.

**Introduction:** the organisation bullet now describes the 7-section structure. The contribution bullets are unchanged.

**Abstract and Conclusions:** still bullets. They are aligned with §5–6:
- slip is most effective at α ≈ 3;
- the exchange eddy;
- the anisotropy reverses for βs = 1;
- the wall analogy;
- every number comes from `\val` macros.

## Corrections to equations, data and figures

Each correction was verified by rerunning the producing script.

| Issue | Fix |
|---|---|
| Dissipation budget did not close at α = 0.1 (13% beyond r = 8) | Closure now quoted for α ≥ 1 (2.1%); far-field share plotted as its own curve |
| Collar records were NaN where the reversal radius is beyond r = 8 | Use the first finite α; panel (c) shows normal translation only |
| ValDual and GnZeroErr printed as 0.00 | Recorded as relative errors |
| Timing claim was unsupported | Replaced by recorded run times (TimeTwelve, TimeSixteen) |

Four claims contradicted the recorded numbers and were rewritten:
- slip is most effective at α ≈ 3, not at large α;
- negative βs increases rolling;
- positive βs can reverse the anisotropy;
- the stress-jump effect decays slowly as α → 0.

Figures:
- fig_creative: the reversal-radius legend now reads ρ_*.
- fig_p4(b) now uses a linear y axis.
- fig_p7(a) now shows the βs family.

## Independent checks (notes/checks/)

- **Brinkmanlet:** divergence-free, satisfies the momentum equation, gives Stokeslet/λ as α → 0, and has the stated far field (sympy).
- **Modal equations:** momentum, continuity and the traction formulas are exact (sympy).
- **Brinkman sphere:** traction force 6πλ(1+α+α²/9) and torque 8πλ(α²+3α+3)/(3(1+α)), from an independent stream-function derivation.
- **Corner:**
  - the exponents follow from the coded 8×8 system, which matches eq:app_corner_wall and eq:app_corner_if term by term;
  - the m = 1 amplitudes (eq:app_gh) were checked algebraically against the earlier ĝ, ĥ form.

## Findings (blue, `\finding{}`)

See `notes/key_findings.md`.

1. Slip is most effective at α ≈ 3 (Brinkman 1949).
2. The interface acts as a partially resisting wall (Brenner 1961; Goldman, Cox & Brenner 1967).
3. The sphere rolls along the more resistive medium, and the sense reverses (Goldman et al. 1967).
4. Diffusion is anisotropic, and a positive stress jump reverses it (Brenner 1961; Faucheux & Libchaber 1994).
5. The exchange flow closes into an eddy (Beavers & Joseph 1967).

The 4 new references were added with `rp.py addref` after confirming their DOIs.

## Remaining items

- No `\TODO`s.
- LaTeX is not installed here, so pages were not rendered from a compiled PDF. The static layout check reports no overflow. Please compile on Overleaf and, if anything looks off, send back `main.log` for `rp.py layout --log`.
- Visibility warnings accepted in figure_review.md: P5, halfsum (a), P6(b), creative.
- `rp.py tidy` moves table rows onto their `\toprule`/`\midrule` lines. The one-row-per-line form was kept in accuracy.tex for readability; LaTeX output is identical.
- The long-sentence scanner still flags about 15 sentences. They are:
  - table rows;
  - sentences that run into a displayed equation;
  - sentences ending at a closing `\finding` brace.

  None is a genuine run-on sentence above about 55 words.

## Simulated referee report

1. **Range of α.** The computations stop at α = 10, yet many porous media have α ≫ 10, and the drag is still growing there.
   *Fix:* add the matched-asymptotic Darcy limit, or extrapolate f/(λα²) and show where it levels off. At least compare the α = 10 values with the leading-order Darcy estimate of §4.1.
2. **Corner convergence.** For no-slip and λ ≠ 1, convergence is algebraic, and the tables show 4th-digit drift up to N_r = 24.
   *Fix:* fit the error to N_r^(−q), relate q to ν, and quote a Richardson-extrapolated error bar.
3. **Stress-jump admissibility for βs < 0.** Positive definiteness is shown only numerically, on the computed grid, and eq:dissipation does not cover βs < 0.
   *Fix:* bound the interfacial term by the viscous dissipation in the Brinkman layer, or state the result explicitly as numerical evidence.
4. **Physical parameter values.** The reader cannot map α, λ and βs onto real media such as hydrogels, biofilms or sediments.
   *Fix:* add a short table of K, μ_e/μ and a for representative systems, with the resulting α. The 2nd-draft skill asks for this.
5. **Mechanism behind the half-sum excess (finding 5 and finding 2).** The causal link between the exchange eddy and the excess drag is inferred from coincidence.
   *Fix:* plot the half-sum deviation against the collar flux Q, or against 1/ρ_*, over α.
6. **Position stability.** The paper assumes the sphere is held at the bisected position.
   *Fix:* discuss the normal force needed, briefly, or the stability with respect to small displacements normal to the interface. Even one or two computed off-centre cases would help.
7. **Comparison with experiment or published data.** None is given.
   *Fix:* compare the α → 0 limit with the two-fluid results for a sphere straddling a liquid–liquid interface (impermeable case). Alternatively, compare the anisotropy with measurements near a wall.
8. **Slip on both hemispheres.** Using the same dimensional β̂ is a modelling choice; the slip may differ against a porous matrix.
   *Fix:* justify it, or show one case with unequal slip.
