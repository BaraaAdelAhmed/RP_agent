# Draft 1 report

The snapshot before this pass is `versions/v2/`. The word diff is in `notes/draft1_word_diff_v2.txt`. The build reports REPRODUCED: every number, figure and table was regenerated from scratch. The PDF has 31 pages; it had 27.

## What changed, by section

**Problem formulation.**
- The settling mobility is now M, so that m is only the azimuthal order.
- Silicon's conductivity is now k_w.
- The Fig. 1 caption has a bold Ω.
- Long sentences are split.
- The dimensionless groups are introduced in two sentences.
- β is explained physically: the creep coefficients depend on the accommodation of gas molecules at each surface.
- eq:uref and eq:settling are now cited where they are used.

**Wall creep cells and the point-particle trap.**
- J is named as the Jacobian. The landing phase X_ℓ is now X_d, so ℓ no longer has two meanings.
- Two corrections from the audit:
  - For a point particle there are two hot-line saddles, one below and one above the trap, when F < G < G_c^pt. There is only the upper one when G < F.
  - The hot-line node descends monotonically only when f_z/M is monotone. Otherwise nodes and saddles alternate, a node can vanish in a fold, and G_ℓ is the largest value of f_z/M below the trap.

**Exact solution.**
- Symbol renames:
  - the image matrix is now Q^{(m)}_{ln};
  - the particle coefficients are d_{lm};
  - the Legendre argument is ξ;
  - the scaled weight is W;
  - the Blake sign matrix is 𝒟;
  - the quadrature constants are γ_m.
- The expansion of the imposed field now cites eq:laplace_integral, and the sentence that introduces it is grammatical.
- The test paragraph quotes measured errors from the new script `code/solver_checks.py` instead of typed tolerances.
- New Table 3, benchmark mobility functions from `code/benchmark.py`, with a discussion paragraph.

**Results and discussion.**
- New Fig. 3, thermal lines (requested by the author during this pass): isotherms and heat-flux lines around an insulating and a conducting sphere, from the exact multipole solution (`figure_src/fig_isotherms.py`).
- Figs. P1, P2 and P4 gained a panel (b) with the departure from the point particle.
- New Fig. N1: the settling mobility, and f_z/M with the trap marked.
- New Fig. N2: equilibrium heights against G/G_c, a bifurcation diagram for PSL and silica.
- New Table 5, trap properties at the design size for five materials and three Knudsen numbers.
- New Table 6, A_c and A_ℓ for periods of 50, 100 and 200 µm.
- In Figs. P3 and P5–P7, κ = 2 replaces alumina, so all four curves are visible. Alumina stays in D1 and in the tables.
- All the new material is discussed in the text, and the captions are updated.

**Appendices.**
- The appendix equations are now cited in the text.
- The typed values 10⁻⁷, 10⁻⁶ and 10⁻⁸ are replaced by recorded numbers.
- The scaled gradient is now Γ, so it no longer resembles the settling ratio G.

**Abstract, conclusion, introduction.** The guide bullets are aligned with the new results: the mechanism of attraction, the fold for silica, the design tables, the benchmark and the thermal lines.

## Corrections to data, equations or figures

- **The direct-collocation agreement was misstated.** The old text said 2×10⁻⁶ at H = 1.5 and 3. That was the test tolerance, and the test runs at H = 2. The measured value at H = 1.5 and 3 is 6×10⁻⁶ (`\valChkDirect`). The text now quotes the measured value.
- **Brenner agreement.** The old text said 2×10⁻⁶. The measured value is 1×10⁻⁷.
- **Resistance-matrix symmetry.** The old text said 10⁻⁴. The measured value is 5×10⁻⁷.
- **Linearity in β.** The old text said 10⁻⁹. The measured value is 4×10⁻¹⁶.
- No equation was wrong. The two text corrections in the trap section are listed above.

## Findings (blue, `\finding`)

There are five; `notes/key_findings.md` gives the evidence and the artefact check for each.
1. Closed orbits at any size, from reversibility (Roberts and Quispel 1992).
2. The focus attracts because the wall hinders settling (Brenner 1961).
3. Hot-line levitation, because phoretic motion is hindered less than forced motion (Keh and Anderson 1985).
4. The trap rises with size (Keh and Chang 2006).
5. The landing side follows the sign of F (Chang and Keh 2012).

Two references were added with `addref`: Keh and Anderson (1985, J. Fluid Mech. 153) and Roberts and Quispel (1992, Phys. Rep. 216).

To print the findings in black, set `\showfindingsfalse` in `main.tex`.

## Remaining items

- No `\TODO` items.
- The Introduction is still guide points, for the authors.
- `goldman1967slow` is in the .bib but not cited. It can go into the Introduction, or be removed with `rmref`.

## Simulated referee report

1. **Levitation limit and the cut-off gap.** G_ℓ of PSL is reached at the smallest admitted gap, and it changes from 3.54 to 1.25 between Kn = 0.01 and 0.1 (Table 5), so it depends on the slip-flow cut-off. *Fix:* report the node height together with G_ℓ, or give a transition-regime estimate (for example the gap at which DSMC data show departure from slip flow).
2. **Wall conductance.** The isothermal wall is justified for silicon, but heater lines on glass or polymer substrates are common. *Fix:* add an estimate of the effective amplitude for a finite-conductance wall (a Biot-type parameter), or a sentence restricting the claims to conducting substrates.
3. **The C_h and β values.** C_h = 3 and β = 1 decide the landing side of conductors. *Fix:* add a short sensitivity statement over a plausible range of C_h (for example 0 to 4.5), with the sign change of F located in κ.
4. **Brownian motion in the levitated state.** It is estimated for the focus but not for the hot-line node, which sits closer to the wall and has a different restoring rate. *Fix:* apply the same estimate with the node eigenvalues.
5. **Experimental comparison.** No experiment is compared. *Fix:* point to a measurable quantity (the trap height in µm and its dependence on A) and give the expected values for a standard array (Table 6).
6. **Non-sinusoidal heater profiles.** The claim that higher harmonics perturb the trap weakly is only an argument. *Fix:* superpose the 3k harmonic with the given amplitude for a square-wave heater, at the point-particle level, which is cheap and exact.
7. **Benchmark digits.** Table 3 quotes five decimals. *Fix:* state the estimated uncertainty in the caption, from Table 2.
