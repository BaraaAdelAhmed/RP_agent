# First-draft audit (Pass 1) — two-soft-particles-in-brinkman-medium

Date: 2026-11-30. Snapshot: `versions/v0/`. Scanners: `notes/symbols.txt`, `rp.py lint`, `rp.py check` (clean),
`rp.py layout` (no overfull boxes in the log). Author's instruction for this pass: **adopt the corrected
(translating-shell-matrix) form that reproduces Neale et al.**

Severity: **C** critical (wrong/undefined), **M** major (breaks the flow), **m** minor (wording).

## 0. New independent verification (scripts in `notes/checks/`)

`soft_pair_solver.py` is a complete, independent collocation solver for the two-soft-particle problem, written
from the corrected equations (shell Darcy term on $\bm u_k-U_k\bm e_z$, neighbour velocity and full stress tensor
rotated into the local frame, Brinkman–Brinkman jump). Its checks:

| Check | Result |
|---|---|
| Table 2 (two solid spheres, clear fluid; Stimson–Jeffery) | reproduced in every digit, both directions (0.9304, 0.7423, 0.6578 / 1.0809, 1.5965, 4.3326) |
| Neale et al. porous sphere (single particle, `check_moving_skeleton.py`) | reproduced to ~1e-4 (β ≥ 2) with the corrected form; stationary-matrix form wrong by orders of magnitude |
| Matched media ($\alpha_1=\alpha_2=\alpha_3=5$): W independent of ξ | exactly flat (0.9132 for ξ = −0.6, 0, 0.6) |
| Fig. α₃ crossing of ξ curves | exactly at α₃ = 5 (W = 0.9206 for all ξ), as theory requires |
| Author's Table 4, corrected form | 0.945486 / 0.839705 / 0.712205 (co, δ = 0.4/0.6/0.8) vs author 0.945791 / 0.838294 / 0.699489; counter 1.057295 / 1.200520 / 1.569935 vs 1.056373 / 1.192489 / 1.497079 |
| Author's Table 4, stationary-matrix form | 0.911 / 0.724 / 0.418 — far off; **so the author's code uses the corrected (moving-matrix) form** |
| Neighbour field not rotated | W = 1.013 at δ = 0.4 (co) — wrong; **so the author's code rotates** |

Six further implementation variants (`check_variants*.py`) — stresses not rotated, moving term scaled with μ_f, μ₃
or μ_f/φ², slip defined with μ₃, jump sign flipped, jump without η — none reproduces Table 4 exactly; the corrected
model with full rotation is the closest. The remaining difference (0.03% at δ = 0.4, 1.8% co / 4.6% counter at
δ = 0.8) is **unresolved**: either the author's code or mine has a residual issue at close range; mine passes every
independent test above.

## 1. Notation (from `notes/symbols.txt`; 256 tokens)

| Item | Location | Sev. | Action |
|---|---|---|---|
| $W$, $\alpha_3$, $\eta_k$, $\delta$ used in the Abstract bullets before definition | abstract.tex:13–15 | m | acceptable in guide bullets; define in text (done in §2) |
| $F$, $\mu$, $B$ in Introduction ("$F=4\pi\mu B$") undefined | introduction.tex:49 | m | write in words in the guide point |
| $P$ (field point) in schematic caption vs $P_n$ (Legendre) | problem_formulation.tex:47 | M | rename field point to $Q$ in caption, or keep and say "point P" in words |
| $r_i,a_i,b_i$ in schematic TODO text | problem_formulation.tex:48 | m | disappears with redrawn schematic |
| $\phi$ (azimuth) vs $\phi_k$ (porosity) | problem_formulation.tex:23 | M | rename azimuth to $\varphi$ throughout |
| $i$ used as region index ($K_i$, $\bm\tau_i$) and $k$, $j$ | formulation, appendix | m | keep $i=1,2,3$ only where all three regions are meant (stated) |
| $\delta$ (separation) vs $\delta_k$ (transition-layer thickness) vs $\delta_{n,2}$ (Kronecker) | formulation, app. A | M | transition layer → $\ell_k$; Kronecker stays $\delta_{n,2}$ with a word |
| $\ell$ (reference length) introduced but results use $b_1$ only | formulation §2.4 | m | set $\ell=b_1$ throughout; mention source $a_1$ scaling once |
| $\hat\alpha_k$ vs $\alpha_k$ in Results ("written simply $\alpha_k$") | results.tex:9 | M | keep the hat-free convention but state it once in §2 |
| $\mathcal K^{(j)}_\nu$ abbreviation | app. B | m | fine; defined |
| $\Lambda_n^{(k)}$ | app. B | m | fine; defined |
| $\tilde p_k$ | formulation | – | defined |

## 2. Physical terms

"soft particle", "Brinkman screening parameter", "effective (Brinkman) viscosity", "stress jump", "transition layer",
"Navier slip", "Darcy dipole", "screening", "co-/counter-directional": all defined at first use except **"Darcy
dipole"** (results §4.3: define as the potential, pressure-driven part of the far field decaying like $r^{-3}$) and
**"screening length"** ($\alpha^{-1}$; define in §2.2 where $\alpha_k$ is introduced). (M)

## 3. Equation checks

- Dimensional consistency: all numbered equations checked; $\overline\xi_k$ has units 1/length (stated), $\xi_k^*$
  dimensionless, $J=\mu_f\xi(K_k^{-1/2}-K_3^{-1/2})$ has units of viscosity/length, consistent with τ/u. ✓
- Stresses, pressures, velocities: re-derived in `soft_pair_solver.py` (generic mode formulas) and agree with
  Eqs. (3.7)–(3.17). ✓  Hoop stress (B.6) derived and used. ✓
- Drag Method 1 = Method 2 = $F_{z\infty}$ to 8 digits (`check_isolated_sphere.py`, `check_moving_skeleton.py`). ✓
- Limits verified: Brinkman solid sphere $6\pi(1+\kappa+\kappa^2/9)$; El-Sapa slip-sphere table; Neale porous sphere;
  Stimson–Jeffery two spheres; matched-media ξ-independence; Darcy-dipole limit $W\to1-3U_r(b/h)^3$ for solid spheres. ✓
- (C, done in draft, now final) Corrected shell equation and its consequences: Eqs. (2.4)/(2.8), (3.6), (3.8), (B.12),
  (3.21), (D.5). Remove the `\TODO`s and state the physical reason once.
- (C, done) Eq. (2.1) signs; (C, done) homogeneous-limit statement; (C, done) neighbour rotation (Table 2 proves it).

## 4. Reverse outline (core sections)

Formulation: 2.0 question → 2.1 geometry/regions/frames → 2.2 assumptions, Brinkman eqs, effective viscosity,
moving matrix, reduced pressure, stress tensor → 2.3 core slip, jump (vector, scalar), infinity, three consistency
limits, range of ξ → 2.4 groups, ξ*, KC closure, notation table → 2.5 statement, difficulty.
Analysis: 3.0 question → 3.1 stream function, PDEs, Table 1 → 3.2 general solutions (shell, exterior), velocities,
pressures, stresses → 3.3 collocation, ξ̄, algorithm → 3.4 drag Methods 1 and 2, El-Sapa limit → 3.5 isolated
sphere → 3.6 limits.
Results: 4.0 question → 4.1 parameters, validation, convergence → 4.2–4.8 one parameter each → 4.9 flow → 4.10 insights.
Jumps: (M) the drag theorem and the isolated sphere are the paper's analytical contribution but are buried as 3.4–3.6
of a long section → move into their own section. (M) Validation sits inside Results → own section. (m) Table 1
(clear vs Brinkman) is cited before the solution is shown; keep but move after §3.2.

## 5. Claim–evidence map

| Claim | Evidence | Status |
|---|---|---|
| six-digit convergence up to δ = 0.999 | Table 4, error figure (author's code) | supported for the author's code; my solver converges more slowly at δ = 0.8 — **see Q2** |
| W → 1 as α₃ grows (soft particles) | Fig. α₃; independent solver (0.9991 at α₃ = 100) | supported |
| solid spheres stay coupled, W → 1 − 3U_r(b/h)³ | `check_two_solid_spheres.py` | supported (computed, not a figure) → add a small table or sentence with numbers |
| stress jump changes W by ≤ ~20% | Fig. ξ (author) | figure inconsistent (C) — recompute |
| ξ effect sign set by $\sqrt{\eta_k}\alpha_k-\alpha_3$ | Eq. (2.20), independent solver | supported; author's Figs. α₃, ξ, η₁ contradict it at matched media (C) |
| core slip hidden when $\alpha_1(b_1-a_1)\gtrsim1$ | Fig. δ (author) | supported |
| plateau for large $b_2/b_1$ due to Darcy dipole | Fig. b₂/b₁ + dipole argument | plausible; not separately verified |
| quoted numbers in §4.3–4.8 | author's figures | will change if figures are regenerated |

## 6. Referencing

- 39 labels never referenced (mostly appendix equations and Eqs. (3.4), (3.5), (3.9)): make unreferenced displays
  unnumbered or reference them. (m)
- Figures appear on separate float pages far from their discussion (pages 19–29 vs text 17–27). Use `[tbp]` and
  place each figure environment right after the paragraph that first cites it. (M)
- Captions: self-contained ✓; streamline/contour captions corrected to the in-panel parameters ✓.
- Axes: author's figures label $W$, $\delta$, $\alpha_3$, … without "(dimensionless)"; acceptable for ratios. Legends:
  in Figs. ξ, a₁/b₁, λ₁, η₁ the colour black encodes both a parameter value and the line-style key, which is ambiguous
  (M, quality §4); legends overlap curves in Fig. ξ(a) and a₁/b₁(a). Panel titles "(a) $U_r=1$" inside the plot area are
  fine.
- Table 2 "Error vs S&J" column shows non-zero errors although both columns print identically (m): print more digits.

## 7. Language and house style (lint)

- 5 main sections (target 6–7) → §8.
- 32 sentences > 50 words (some are table rows/captions); real ones in §2.2 (85 words), §4.1 (154), §4.3 (102),
  §4.10 (66) → split. (M)
- Banned: "very" (fixed). No "Ref. [n]", no bold/italic, no `\paragraph`, no theorem environments. ✓
- Bridging words: "can be written in terms of a Stokes stream function" (analysis.tex:14) is justified with citation ✓;
  "by linearity"-type step for superposition (analysis §3.2) is justified ✓; "follows from" in §3.4 points to
  App. C ✓. No unjustified bridging words found.
- Section openings: no content lists ✓.
- `\TODO` density: 22 items, of which 9 are resolved by the author's instruction or by the checks above.
- Repeated "project folder notes/checks" pointers in the paper text → replace with "Supplementary material" wording.

## 8. Restructuring plan (5 → 7 main sections)

| Old | New |
|---|---|
| 1 Introduction (guide points) | 1 Introduction (guide points; organisation bullet updated) |
| 2 Physical Model and Problem Formulation | 2 Physical Model and Problem Formulation (unchanged content; transition-layer symbol renamed; screening length defined) |
| 3.1–3.3 Stream function, general solutions, collocation (+ Table 1, Algorithm 1) | 3 Semi-Analytical Solution by Boundary Collocation |
| 3.4 Drag, 3.5 isolated sphere, 3.6 limits | 4 Exact Drag Theorems and Limiting Cases |
| 4.1 Parameters, validation, convergence (Tables 2–4, error figure) | 5 Validation and Convergence |
| 4.2–4.10 parametric study, flow structure, insights | 6 Hydrodynamic Interaction: Results and Discussion (merged into 5 subsections: separation and core slip; permeability of the matrix and the Darcy dipole; stress jump and permeability contrast (ξ, η₁); particle geometry (core size, size ratio, slip vs core size); flow structure and limitations) |
| 5 Conclusions | 7 Conclusions |
| Appendices A–D | unchanged |

No remark/lemma/definition/assumption environments exist; nothing to relocate.

## 9. Candidate physical insights

1. **Permeable shells suppress the long-range Darcy dipole, so soft particles decouple in a dense matrix whereas solid
   particles remain coupled with $W\to1-3U_r(b/h)^3$.** Evidence: isolated-sphere dipole strength (−4.74 → −0.0018 b³U for
   α₃ = 1 → 100), two-solid-sphere solver (0.955 vs 0.953 predicted at δ = 0.5). Not an artefact: converged in N,
   matches the analytical point-dipole limit. Support: Durlofsky and Brady (1987) — $r^{-3}$ far field of the Brinkman
   fundamental solution (added); Brinkman (1949).
2. **The effect of the stress jump changes sign with the contrast $\sqrt{\eta_k}\alpha_k-\alpha_3$ and vanishes exactly
   for matched media.** Evidence: Eq. (2.20); independent solver (flat at matched media, crossing at α₃ = 5). Support:
   Ahmadi et al. (2017) (jump proportional to contrast).
3. **Core hydrophobicity is hidden when $\alpha_1(b_1-a_1)\gtrsim1$.** Evidence: Fig. δ. Support: Brinkman boundary-layer
   thickness $\alpha^{-1}$ (Brinkman 1949; Nield and Bejan 2017).
4. **Brinkman drag theorem for a two-particle system** (Eq. (3.29)) as the analogue of the Stokeslet theorem of Payne and
   Pell (1960); reduces to El-Sapa et al. (2018). Analytical; verified numerically.

## 10. Mathematical sufficiency (§1 of the standards)

- Well-posedness: not argued. Add one sentence: the Brinkman problem with these linear conditions is uniquely solvable
  for positive dissipation; cite Happel & Brenner / energy argument; note admissible ξ range (jump term dissipative for
  $\xi(K_k^{-1/2}-K_3^{-1/2})\ge0$, indefinite otherwise → uniqueness not guaranteed for large negative jump). (M)
- Truncation: justified by the convergence study ✓; state the collocation points (uniform $\theta_m=(m-\tfrac12)\pi/N$,
  $N$ even, which avoids 0, π/2, π — the choice used in the independent solver). (M)
- Column scaling of Bessel modes: state it (used in the independent solver). (m)
- Order of neglected terms: Darcy-dipole estimate is leading order in $(b/h)^3$ — state. (m)

## 11. Figure review

See `notes/figure_review.md` (updated). Summary of verdicts:

| Figure | Verdict |
|---|---|
| W vs δ (λ₁, α₁) | valid (physics); quality: legend style OK |
| W vs α₃ (δ, ξ) | **C — ξ crossing at 2.5–3 instead of 5**; independent solver crosses at 5; magnitudes differ (e.g. α₃ = 1, δ = 0.9: ~0.77 vs 0.81) |
| W vs ξ (α₃, α₁) | **C — matched-media curve not flat**; independent solver flat |
| W vs a₁/b₁ | sign of ξ effects suspect (same cause); physics otherwise valid |
| W vs b₂/b₁ | valid; waviness at extreme ratios |
| W vs λ₁ | valid |
| W vs η₁ | **C — crossings inconsistent with $\sqrt{\eta_1}\alpha_1=\alpha_3$** |
| Error analysis, Table 4 | consistent with the author's code; differs from independent solver at δ ≥ 0.6 (unresolved) |
| Streamlines P/N, speed contours | valid; captions corrected |
| Schematic | contains "stress jump" and "slip cores" labels → **redraw** (§5) |

## 12. Layout

No overfull boxes. Static estimate flags Eqs. (3.2), (3.5) and Tables 1, 3 as near the margin — confirmed fine on the
rendered pages. Figures float far from their text (M, see §6).

## 13. Proposed corrections to equations, data or figures

1. Corrected shell equation and consequences — **adopted per author instruction**; remove TODOs. (Verification: Neale,
   Table 4 consistency in sign/magnitude, Method 1 = Method 2.)
2. Eq. (2.1) signs; homogeneous-limit statement; neighbour-rotation equations — keep as in the draft, remove TODOs
   (verification: independent solver reproduces Table 2 only with rotation and with O₂ above O₁).
3. **Regenerate the parametric figures with the independent solver** (all seven W figures for one consistent data
   set, or at least Figs. α₃, ξ, η₁), and add a table for the solid-sphere Darcy-dipole limit. Requires the author's
   approval (Q1).
4. Redraw the schematic without boundary-condition labels.

## 14. Questions for the author

- Q1. May I regenerate the parametric W figures with the independent solver (validated against Table 2, Neale, matched
  media)? Options: (a) all seven W figures + error figure + Table 4, so every number comes from one verified code;
  (b) only the three inconsistent figures (α₃, ξ, η₁); (c) keep all figures and leave TODOs until you check your code.
- Q2. Your Table 4 and my solver agree to 3e-4 at δ = 0.4 but differ by 1.8% (co) / 4.6% (counter) at δ = 0.8. Can you
  share the collocation code (or the point distribution and how the stress conditions on the neighbour are imposed)?
- Q3. May I redraw the schematic in the same style as the other figures (matplotlib), without the BC labels?
- Q4. Any reference value of $b_1S_0\sqrt{c_K}$ supporting $\gamma_{\mathrm{KC}}=0.05$?
