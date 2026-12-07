# First-draft report — 2026-12-07

No result was recomputed (author's instruction): no `rp.py build`, no figure or solver rerun. Only LaTeX was edited;
compile, lint, symbols, layout, render and diff were run.

## What changed
- **Structure (7 sections):** Introduction; Problem formulation; Exact solution (was Analysis); Motion of the particle:
  drift and dither (`sections/particle.tex`: parameters and validation, drift, dither); Action on the medium: stirring
  and heating (`sections/medium.tex`: stresslet and puller–pusher regime, reach of the flow, heating); Discussion: what
  modulation can and cannot do, with the limits of the model (`sections/discussion.tex`); Conclusions. One appendix.
  `sections/results.tex` was removed (its text is split into the three new files).
- **Renames:** P → Π (inertia group), F_n → G_n, stress σ → τ, μ = cos θ → ξ (appendix), φ_n → Φ_n, a_r, a_t → b_r, b_t.
- **Definitions and assumptions added:** Im and e; effusivities k_p/√α_p and k_e/√α_e; slip imposed on the superficial
  velocity (relative error O(1−ε)); physical meaning of puller and pusher; added mass and Basset force; uniqueness by an
  energy identity; rotational diffusion now "three to eight orders of magnitude" (6 s against periods of
  4.4 ms–49 ns over 0.1 ≤ Ω_T ≤ 30; the plan's "three to six" was corrected to the computed range).
- **Calibration:** "never reverses" → "did not reverse in any case computed" (text, abstract, conclusions, intro).
- **Orders of neglected terms** for Eqs. (Uwhigh) and (Sinf): relative O(M⁻¹, λ²/M², Ω_T⁻¹).
- **Equations:** every numbered equation is now cited; (fdef), (kn), (Fstep2) unnumbered.
- **Captions** made self-contained (κ, γ, m*ε, Π); streamline caption states ψ > 0 / ψ < 0.
- **Long sentences** (> 50 words) in the prose split; the remaining lint hits are artefacts of equations, tables and
  guide bullets.
- **Findings in blue** (`\finding`, switch off with `\showfindingsfalse` in main.tex): see `notes/key_findings.md`.
- **Abstract and conclusions** aligned; κ thresholds stated with the assumption γ ≈ 2.6κ.

## Open \TODO items (6)
Biological-gel citation (intro); Landau–Lifshitz oscillating sphere; term-by-term check against El-Sapa et al.;
effusivity reference (finding 2); radiation-pressure estimate; affiliation.

## Simulated referee report
1. The puller–pusher alternation is the headline result but needs κ ≳ 6 and γ ≈ 2.6κ; give one concrete particle
   (e.g. silicon or a metal core) with its κ, γ and the laser power needed, and check that the temperature rise
   stays within the linear range at that power.
2. The value of μ_T inside a gel is unknown; state explicitly that every ratio reported (|U_ω|/U_s, |S_ω|/S_s) is
   independent of μ_T, and flag which absolute numbers (the 33 pm dither) depend on it.
3. The Brinkman validity condition ωK/ν ≪ 1 becomes marginal at the top of the frequency range for permeable gels;
   mark on the regime map where it fails.
4. Radiation pressure superposes a dither without thermal lag; an order-of-magnitude comparison with the
   thermophoretic thrust should be given rather than left as a TODO.
5. The oscillating stresslet is not a far-field coefficient in a Brinkman medium; the reach figure partly answers
   this, but a statement of how a tracer experiment would measure S_ω is needed.
6. The uniqueness argument is stated in one sentence; a short appendix line with the energy identity would make it
   checkable.
7. The effusivity statement (finding 2) should cite a standard periodic-conduction text.
