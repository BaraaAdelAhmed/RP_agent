# 1st-draft audit (Pass 1, no edits) — 2026-12-03

Snapshot: `versions/v0/`. Tools run: `rp.py symbols`, `lint`, `check`, `layout`, `build`; independent checks in
`notes/checks/check_equations.py` (sympy + scipy; 51 of 52 checks pass, the remaining one is a rounding item, see §3).
Severity: **critical** (wrong or undefined), **major** (breaks the reader's flow / referee risk), **minor** (wording).

Author requests for this pass: Introduction, Abstract and Conclusion become guide points, summarized from the current
prose, with new points where needed.

## 1. Notation

| Symbol | Meaning | Units | Defined | Issue |
|---|---|---|---|---|
| $E$ | far-field temperature gradient | K/m | problem_formulation.tex:11 | **major**: same letter as the Stokes operator $E^2$, $E^4$ (problem_formulation.tex:66). Rename the operator $\mathcal{E}^2$. |
| $\tau$ | Hankel transform variable | 1/length (dimensionless after scaling) | analysis.tex:19 | **major**: also the shear stress $\tau_{r\theta}$ (problem_formulation.tex:77,80). Rename the stress $\Pi_{r\theta}$. |
| $C$ | shorthand for $\Cmw$ in App. A | – | appendix.tex:5 | minor: extra symbol; write $\Cmw$. |
| $F,H,L,M$ | wall functions | – | analysis.tex:79–99 | minor: $H_n^{(1,2)}$, $L_n^{(1,4)}$ integrals and the force $F_z$ reuse the letters; keep, but say so once. |
| $\ks$, $\Cts$ | conductivity ratio, jump coefficient | – | problem_formulation.tex:92 | **major**: used in the Abstract (l.8) and Introduction (l.54) before definition. Define where first used (Intro points). |
| $T_0$ | reference gas temperature at $z=0$ | K | only implicit (problem_formulation.tex:52) | minor: define explicitly. |
| $\ell$, $C_s$, $C_t$, $C_m$ | mean free path, creep/jump/slip coefficients | m, – | introduction | ok; repeat in Sec. 2 once the Intro is bullets. |
| $e_n$ vs $\e$ | wall function vs exponential | – | appendix | minor: upright e for exponential already distinguishes. |
| $\rho$ vs $\rho_f$ | radial coordinate vs gas density | – | ok | |
| $\phi$, $\Phi$, $\varphi_n$ | azimuth, reflection factor, potential | – | ok | |
| dimensional/dimensionless | $\rho$, $z$ reused dimensionless in Sec. 3 | | analysis.tex:3 | ok (stated); keep. |

Vectors ($\bm{e}_z$) consistent. No symbol with two meanings other than $E$ and $\tau$.

## 2. Physical terms

| Term | First use | Defined physically? |
|---|---|---|
| thermophoresis | intro l.4 | yes |
| thermal creep | intro l.28 | yes (Maxwell) |
| temperature jump, frictional slip | intro l.34 | **minor**: named only; add one-line physical meaning (gas–surface temperature difference / slip velocity across the Knudsen layer). |
| Knudsen layer | formulation l.17 | **minor**: not defined (kinetic layer ~ℓ thick where continuum fails). |
| Stokeslet | analysis l.110 | minor: define (point-force solution, the only term carrying net force). |
| dividing streamline, stagnation point | results | ok in context. |
| separation parameter $a/b$ | abstract | ok in Table 1. |
| reflection factor $\Phi$ | analysis | yes (ratio of reflected to incident harmonic). |
| quasisteady, small Péclet/Reynolds | formulation | minor: say why (particle time scales ≪ motion time scale). |

## 3. Equation checks (independent, `notes/checks/check_equations.py`)

Verified symbolically or numerically: Eq. (5) satisfies (3)–(4) and gives $T_s$; Eq. (13) from (47) and Eq. (48) $Q$;
limits (i), (ii), (iv), thin-coating Eq. (14); $-1\le\Phi<1$ on 20 000 random points; Eq. (11) for $n=0$–3
(quadrature); Eqs. (49)–(52) reduce to Brock's Eq. (9); $U_0/U_s=-0.055$ and $-0.31$; particle-part velocity and shear
rate (Eq. 21 and text); Stokeslet force; Eq. (29) for $n=3$–6 and its Hankel form (31) numerically; continuity
relation behind Eq. (32); wall values (33)–(35) and $\partial v_\rho/\partial z$; Eq. (22) from the stream function;
Eqs. (36)–(37); $\mathrm{d}M/\mathrm{d}z$, $\mathrm{d}L/\mathrm{d}z$; wall system (38) and its solutions (39)–(42);
shear rate (43) against finite differences; collocation points (26). By hand: (15)–(19), (24)–(25), (44)–(46).
Dimensional consistency of (1)–(9): all terms consistent (velocity scale $C_s\nu E/T_0$ ✓).

Findings:
- **minor**: Table 8 gap for $(a/b)_e=0.486$ is 1.058, printed 1.060 (equilibrium value must be ≈0.4855). Print $(a/b)_e$
  to four digits or the gap as 1.06.
- **minor**: Conclusion says the thin-coating law was reproduced "to within $10^{-7}$"; Sec. 3.3 reports $1.3\times10^{-7}$.
- **minor**: Conclusion "less than 0.005" vs Table 7 "0.005" (already a \TODO).

## 4. Reverse outline (core sections)

Sec. 2: geometry → assumptions → heat equations and BCs → undisturbed field (no wall creep) → Stokes flow → particle BCs
→ wall BCs → isolated velocity → parameters/linearity → Table 1. Flow is clear; the isolated-particle paragraph sits
inside "Flow field" (fine after merge).
Sec. 3: scaling → temperature representation → $\Phi$ and limits → collocation equations → flow representation →
wall functions → force-free condition → collocation equations → numerics → checks → convergence → validation.
Jump: the numerics paragraph quotes software and Mathematica before the reader knows what is validated (minor).
Sec. 4: reference case → 4.1 particle (Figs 2–5) → 4.2 coating + surface (Figs 6–16) → 4.3 mechanism (17–20), tables,
arrest, limitations. **major**: 4.2 now holds 11 figures and 4.3 mixes mechanism, ranking, arrest and limitations;
the paper's headline (arrest) appears only at the end. See §8.

## 5. Claim–evidence map

| Claim | Evidence | Status |
|---|---|---|
| first analysis of a coated wall | novelty report | ok ("to our knowledge") |
| reproduces 134 values | Tables 3–5 + text | ok (36+56+42) |
| thin coating = added jump $d^*/k_c^*$ | Eq. (14), Fig. 15, check 3.3 | ok |
| 0.558→0.166, ~60% from creep | Fig. 17, arithmetic | ok |
| +48% for $k^*=0.1$ | Fig. 17(b), Table 6 | ok |
| sign change at $a/b$ 0.49–0.96, stable stop | Table 8 | **major**: see below |
| deposit may limit its own growth | Table 8 + EGR refs | hedged ("may") ok |

**major — continuum validity of the arrest positions.** The gap must be large compared with the mean free path. With
$C_t=2.18$, $\ell/a=\Cts/2.18$, so gap$/\ell=[(b-a)/a]\times2.18/\Cts$. Reference case: $0.043\times2.18/0.2=0.47$,
i.e. the gap is half a mean free path, where the slip-flow model does not hold; $\sigma=2$: 2.1ℓ; $C_{mw}^*=0$: 1.6ℓ;
$k^*=100$: 1.6ℓ; $\Cts=0.02$: 30ℓ; $\Cts=0$ (ℓ→0): valid; $k^*=100,\Cts=0.02$: 115ℓ. The title and abstract rest
on "arrest"; the robust cases are the small-Knudsen ones ($\Cts\le0.02$), which arrest the particle at 0.27a–1.06a.
Proposal: add a gap/ℓ column to Table 8, state which arrests are inside the slip-flow range, and lead the abstract and
conclusion with those. No number changes.

## 6. Referencing

- Figure citation order (lint, 18 figures): each float is placed before the paragraph that first cites it. Move each
  float after its first citation. **minor**
- 37 labels never referenced: section labels (harmless) and appendix equations. Reference the appendix equations from
  the main text where they are used, unnumber the rest. **minor**
- Captions self-contained: yes. Axes: $U/U_0$, $a/b$ etc. dimensionless, labelled (co-author's figures).

## 7. Language and house style

- Long sentences: 28 > 50 words (lint), mostly in the Introduction (becomes bullets) and Results; split in Pass 3.
- Acronym "NO$_x$" not spelled out (intro l.17) → "nitrogen oxides (NO$_x$)".
- Bridging words without justification:
  - analysis.tex:111 "the wall part is a regular Stokes flow around the particle and contributes no net force" →
    add: it is free of singularities inside the sphere, so its stress has zero divergence there and its traction
    integrates to zero over the sphere (Happel & Brenner).
  - problem_formulation.tex "U/U0 is the same for approach and recession" → justification already added.
  - analysis "which follows from ... by differentiation" — justified. "the same way" (thermal creep) — points to App. A ok.
- No theorem-like environments, no bold/italic, no "Ref. [n]" (lint clean).
- Short paragraphs: problem_formulation.tex:106, analysis.tex:3 (scaling), results 174, 231 → merge.

## 8. Restructuring plan (5 → 6 main sections)

| Old | New |
|---|---|
| 1 Introduction (prose) | 1 Introduction — guide points: 1.1 Thermophoresis and the fouling of cooled walls; 1.2 Particles near walls: what is known; 1.3 Gap, contributions and outline |
| 2.1–2.3 | 2 Coated-wall model and governing equations: 2.1 Geometry and assumptions; 2.2 Temperature field; 2.3 Flow field and the isolated particle |
| 3.1–3.3 | 3 Hankel-transform collocation solution: 3.1 Temperature field and the reflection factor; 3.2 Flow field and the force-free condition; 3.3 Numerical procedure, convergence and validation |
| 4 intro + 4.1 + 4.2 (Figs 2–16) | 4 How the coating changes the role of each parameter: 4.1 Particle conductivity and slip (Figs 2–5); 4.2 Coating thickness and conductivity (Figs 6–10); 4.3 Slip, creep and jump at the coating surface (Figs 11–16) |
| 4.3 (Figs 17–20, Tables 6–8, arrest, limitations) | 5 Why the coating slows or accelerates the particle, and when it stops it: 5.1 Thermal effect versus creep along the coating (Figs 17–20); 5.2 Ranking of the parameters (Tables 6–7); 5.3 Arrest of deposition and the limits of the slip-flow model (Table 8 with gap/ℓ) |
| 5 Conclusions (prose) | 6 Conclusions — guide points |
| Abstract (prose) | Abstract — guide points (author request) + commented prose kept |
| App. A–D | unchanged |

## 9. Candidate physical insights (for `\finding{}` in Pass 4; references to be searched and confirmed)

1. A coating turns the wall temperature from a boundary value into a field the particle disturbs, so the sign of the
   coating effect follows the particle's heat-flux diversion ($k^*<1$ diverts flux, $k^*>1$ concentrates it): evidence
   Figs 2, 3, 18, 20. Support: classical conduction around a sphere in a uniform gradient (Carslaw & Jaeger / Batchelor
   type references) and Maxwell's creep toward the hot side.
2. Thin coating = series thermal resistance added to the temperature jump (Eq. 14, Fig. 15, check to 1.3e-7): analogy
   with interfacial (Kapitza) thermal resistance (Swartz & Pohl, Rev. Mod. Phys. 1989, to confirm).
3. Saturation at $d\approx a$: the particle's disturbance has wavenumbers $\tau\sim1/a$, so $\tanh(\tau d)\to1$ once
   $d\gtrsim a$ (Eq. 13; Figs 6–7).
4. Creep-driven counter-flow and stable hovering: wall-induced phoretic flows producing stable heights are known for
   self-phoretic particles (Uspal et al., Soft Matter 2015, to confirm); here it arises for externally driven
   thermophoresis. Evidence: Table 8, Figs 19–20.

Each is consistent with the limits (Eq. 14, $\kc\to\infty$) and converged (Table 2). None can be re-checked against
recomputed curves until a solver exists (see §13).

## 10. Mathematical sufficiency (§1 of the standards)

- State the size of each linear system: thermal $2N$ unknowns ($R_n,\bar R_n$, $n<N$) and $2N$ equations; flow
  $2N$ unknowns ($B_2..B_{N+1}$, $D_3..D_{N+1}$, $U$) and $2N$ equations. **minor**
- Validity of the representations: (11) is used only on the wall side ($z<0$); the reflected terms $W_n$ and the wall
  part of Ψ are regular for $z>-2b$, so they hold on the whole particle surface. Say it. **minor**
- Well-posedness: cite uniqueness of the Stokes problem with slip/creep conditions and of the conduction problem.
  **minor**
- Convergence: by study (Table 2) with tolerance 5e-5 ✓; τ-integral truncation justified ✓.

## 11. Figure review

See `notes/figure_review.md` (all 20 valid; physics consistent with limits and tables). Quality (§4) of Figs 2–20:
fonts and lines fine, but **legends sit inside the axes over empty space** and several panels have six close
curves; data files are absent (`rp.py curves` cannot run). These are the co-author's renderings; they cannot be
regenerated without the solver. Schematic: redrawn, no BCs ✓.

## 12. Layout

`rp.py layout`: no overfull boxes. Static estimate flags Eq. (6) (107 chars) — fine in the PDF but will be split
(operator definition on its own line). Table 6 is wide but fits the text width.

## 13. Errors in equations/data/figures proposed for fixing

None in the equations. Data: Table 8 gap 1.060 → 1.06 (§3). Text: Conclusion "within 10^-7" → "1.3×10^-7".

**Reproducibility (`rp.py build`): NOT CLEAN** — there are no tests, pipeline or recorded numbers, because the solver
code is not in the repository. The skill requires them before the draft can be finished.

## 14. Questions for the author

1. Solver: may we write an independent solver (Python, following Sec. 3 and App. A) so that every table and figure
   is regenerated, the numbers become recorded macros, the figures can be redrawn to the quality rules, and the
   build reports REPRODUCED? Alternatively, can M. El Sayed provide the code?
2. Approve the 6-section restructuring of §8?
3. Approve renaming the Stokes operator ($\mathcal{E}^2$) and the shear stress ($\Pi_{r\theta}$)?
4. Approve the gap/ℓ column in Table 8 and leading the arrest claim with the small-Knudsen cases?
