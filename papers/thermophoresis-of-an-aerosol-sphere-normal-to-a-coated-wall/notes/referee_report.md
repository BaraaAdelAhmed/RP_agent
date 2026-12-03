# Referee report (2nd draft, Stage 1)

Manuscript (1st draft, `versions/v1`): "Cold but repellent: thermal creep on a low-conductivity coating arrests the
thermophoretic deposition of an aerosol sphere", M. El Sayed, S. A. Mahrous, B. A. Ahmed.

The referee looked for what is wrong, not for confirmation. Independent checks are in `notes/checks/` with their
outputs; every number quoted below is a recorded macro (`results/numbers.json`).

**Verdict on the 1st draft: major revision.** The method was sound for the bare wall, but the coated solution had no
independent check, convergence was asserted rather than measured, the main finding (arrest) rested partly on
inconsistent wall coefficients and an unrealistic coating, and neglected effects were not quantified.

**Verdict after the revision: minor revision** (remaining items are listed at the end and are for the authors, not
for the method or the findings).

## 1. Method sharpness

| # | Location | Issue and evidence | Severity | Response |
|---|---|---|---|---|
| M1 | Sec. 3, coated-wall results | No independent check of the coated solution: the 134 published values test the bare wall only; the reflection factor Φ and the creep along the coating were verified only by the same code. | major | Independent one-reflection far-field solution derived (App. A.4, Eq. `eq:refl_U`, series `eq:refl_series`), coded separately (`code/reflections.py`), checked in `notes/checks/check_reflections.py`: \|difference\|/(a/b)^5 ≤ 4.24 for every wall, i.e. agreement to O((a/b)^5); Fig. `fig:asymptotic` added; test `test_far_field_reflections`. An independent Mathematica implementation (confirmed by the authors) agrees to 10⁻⁹ at N = 4 with every parameter nonzero; sentence restored in Sec. 3. |
| M2 | Sec. 3 | Convergence stated without rate, tolerance or error budget. | major | `code/convergence.py`: N = 8–128 against N = 160 for three walls and a/b = 0.5–0.99. Geometric convergence, rate c ≈ 1.9(1−a/b)^½ (within 11% for a/b ≥ 0.9); 84 points needed for 10⁻⁶ at a/b = 0.99; error budget of all plotted values 3×10⁻⁸. Fig. `fig:convergence` and paragraph added. |
| M3 | solver | Overflow of exp(−τμ) for N ≳ 165 at a/b = 0.99. | minor | Documented; all results use N ≤ 100, well inside the converged range (M2). The solver is unchanged. |
| M4 | classical limits | Uncoated wall, insulated and isothermal limits, thin-coating law, neutral particle, isolated-sphere limit. | – | All present as tests (13 pass): bare wall 134 values; thin coating = added jump to 1.3×10⁻⁷; neutral particle 10⁻¹⁴; U → U0 as a/b → 0 with the far-field series. |

## 2. Physical soundness of the findings

| # | Finding / figure | Expected from physics | Verdict | Response |
|---|---|---|---|---|
| P1 | Arrest at a stable gap (Table `tab:equilibrium`) | A stable zero of U requires a counter-flow that grows faster than the drive as the gap closes; creep along a surface warmed by a conducting particle supplies it (cf. hovering of active colloids, Uspal et al. 2015). | sound mechanism, but **major** issue: at Ct* = 0.2 the gaps (≈0.04a, about 0.5ℓ) lie inside the Knudsen layer, and the Ct* = 0.02 cases kept the wall at Ctw* = 2Cmw* = 0.2, ten times the particle's coefficients. With that choice even the bare wall stopped a particle (a/b ≈ 0.76), an artefact. | Consistent Knudsen scaling introduced (Ctw* = Ct*, Cmw* = Cm* = Ct*/2): Tables 7 and 9 recomputed; Table `tab:equilibrium` reorganised into three groups with the gap in mean free paths; regime map `fig:regime` (325 points × 3 walls): bare wall 0 arrests, coating 195 (140 with gap ≥ 5ℓ), deposit 151 (105). Ct* = 0.2 gaps stated as indicative only. Mechanism confirmed by streamlines `fig:stream`(b,d). |
| P2 | Neutral conductivity k*(1−Ct*) = 1 | R1 = 0: no temperature disturbance, so no wall effect from any thermal condition. | sound | Stated as contribution 2; bare-wall maximum over k* explained by the far-field series (passes the neutral value at a/b = 0.639). |
| P3 | Φ limits, thin layer = Kapitza resistance, saturation at d ≈ a | tanh(τd) → 1 when τd ≳ 2, τ ~ 1/a. | sound | Unchanged; far-field order (a/b)^4 added. |
| P4 | Creep dominates (61%), reordering of parameters | Wall creep ∝ σ·tangential gradient, larger on a poorly conducting coating. | sound | Unchanged; now a strongest point. |
| P5 | Fig. 3a maxima over k* on the bare wall | Unexplained in the 1st draft. | minor | Explained: competition between the (a/b)³ thermal reflection and the (a/b)⁴ creep/jump terms (`eq:refl_series`); maximum moves from k* = 1.73 (a/b = 0.5) to 0.71 (0.99). Small-a/b crossings of Figs. 2a and 4a explained the same way and reproduced by the far-field solution. |
| P6 | Minima near contact | Viscous gap resistance drives U → 0. | sound | Unchanged. |

## 3. Realistic parameters

| # | Issue | Severity | Response |
|---|---|---|---|
| R1 | kc* = 0.1 for the reference coating is below what soot deposits give: measured EGR deposit 41 mW/m K (Lance et al. 2009) against 26 mW/m K for air, so kc* ≈ 1.5; porous media cannot conduct much less than the gas (Wiener bound, Torquato 2002). | major | Reference coating reframed as idealised (oil/hydrocarbon films); a soot-like deposit (kc* = 1.5, d/a = 10) added to Table `tab:equilibrium`, Fig. `fig:asymptotic`, Fig. `fig:regime` and the text; the arrest survives on the deposit (16ℓ and 78ℓ for k* = 10 and 100 at Ct* = 0.02). |
| R2 | Mean free path and Ct* not mapped to particle size. | minor | ℓ = 67 nm (kinetic theory; MD value cited, Tsalikis et al. 2024): Ct* = 0.2 ↔ a ≈ 0.7 µm, 0.02 ↔ 7 µm; right axis of `fig:regime` gives the radius. |
| R3 | Gravity, Brownian motion, quasisteady coating not quantified. | major | Sec. 2: settling velocities (0.06 and 6 mm/s), no lateral force from parallel settling (Goldman et al. 1967), Brownian Péclet number, coating growth time ≫ transit time. |
| R4 | k* ranges | – | k* from a few (organics) to several hundred (NaCl); soot k* ≈ 1–10 stated. |

## 4. Scoop check
Searches of the novelty report rerun (`rp.py search --year-from 2025`, web search). New related work: Faltas et al.
2026 (thermophoresis/thermocapillarity near a fluid interface; B. A. Ahmed is a co-author), Chen et al. 2025 (slow
motion normal to two slip walls), Jansen et al. 2025 (transition-regime thermophoretic force experiments), Rohne et
al. 2025 (hovering active particles). None treats a coated wall or conduction through a wall layer; the novelty claim
holds. All four are now cited and distinguished (Introduction, Sec. 5).

## 5. Number consistency
Every number in the abstract, text, tables, captions and conclusion is a `\val…` macro written by a script, except
fixed model parameters and literature values. Stale 1st-draft macros (`\valGapMfpCtSmall`, `\valGapKsHundredCtSmall`,
…) were removed with their cases; `rp.py build` regenerates numbers.json from scratch and confirms the text
(see `notes/build_report.md`).

## 6. Reproducibility
`pipeline.txt` runs tests, `code/*.py` (including the new convergence, asymptotics and regime scripts) and
`figures/make_figures.py`; every figure and table is regenerated. Old Fig. 12 (U vs σ) is no longer drawn (its data
still feed Table 8); stale `fig12.pdf` and `fig20.pdf` removed.

## 7. Verdict after revision: minor revision
All major issues were fixed and re-verified (M1, M2, P1, R1, R3). Remaining minor items, for the authors:
1. CRediT roles in the declarations.
2. Two references still to be added by hand (no BibTeX served): Waldmann & Schmitt (1966) and Chen & Keh (2003).
3. The creep coefficient of a real deposit surface (σ) is unknown; the arrest weakens as σ falls — stated as a
   limitation, and an experiment is suggested.
4. Solver overflow above N ≈ 165 (M3), harmless for the results.
