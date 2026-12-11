# The 5 strongest points (draft 2), ranked

Each point survived the referee review in `notes/referee_report.md`.

## 1. The interaction across the interface is a leading-order effect

**Statement.** The drag of a bisected sphere cannot be built from the two half-spheres in their own media.
- In the computed range (α ≤ 10) the deviation from the half-sum reaches 32%.
- In parallel translation the deficit grows to 45% as α → ∞.

**Mechanism.** The clear liquid holds the interface at constant pressure, which relieves the Darcy pressure on the porous hemisphere.

**Evidence:**
- fig_halfsum;
- Darcy analysis, eq:darcy_parallel and eq:darcy_limits;
- fig_asymptotics: the computed coefficients extrapolate to the Darcy limits within 2%.

**Why it is new.** Every earlier straddling-sphere study (O'Neill et al. 1986; Danov et al. 2000; Faltas et al. 2021, 2026) has an impermeable or stress-free plane, which is a reflection-symmetry plane. Here the permeable plane is a pressure-release boundary, so the half-sum fails by a finite factor.

**Why it matters.** Mobility estimates for particles at gel, biofilm and sediment surfaces that average the two media are wrong by tens of per cent for motion along the interface.

## 2. First full resistance matrix by an exact two-medium Green's function, with an independent large-α check

**Statement.** All five coefficients are computed by a method whose basis satisfies the permeable interface conditions exactly. The method is validated:
- against exact limits, to 2e-12;
- by a duality, to 7e-9;
- against an independent solver, to 5e-7;
- against the new Darcy limits, to 2%.

Its convergence rate (about N_r^−3) is explained by the corner singularity.

**Evidence:** tab:limits, tab:convergence, fig_convergence, fig_asymptotics.

**Why it is new.** Separable expansions do not apply to a permeable plane cutting a sphere. The Darcy limits f_n → λα²/18 and f_p → 0.0304 λα² are new closed-form results that extend the coefficients to dense gels.

## 3. The sphere rolls along the more resistive medium, with a mapped crossover

**Statement.**
- A torque-free sphere pushed along the interface rotates in the sense of rolling along whichever medium resists more: Ω_y/U_x = −0.326 at λ = 1 and −0.594 at λ = 5.
- For λ < 1 the sense reverses at α_c(λ), located by root finding: 9.41, 3.30, 0.44 for λ = 0.3, 0.5, 0.9, with α_c ≈ 4.3(1 − λ) near λ = 1; no reversal for λ ≥ 1.

**Evidence:** fig_p6, fig_regime, duality eq:duality.

**Prior work and significance.** This extends the wall-induced rolling of Goldman, Cox & Brenner (1967) to a boundary with two finite resistances. The rotation is an optically measurable signature of which medium dominates.

## 4. Anisotropic diffusion, reversible by the stress jump

**Statement.**
- D_n/D_p goes down to 0.647, so diffusion along the interface is faster.
- A positive stress jump βs = 1 reverses the anisotropy (1.11 at α ≈ 0.5).

**Evidence:** fig_p7.

**Prior work and significance.** The hindered normal diffusion near walls (Brenner 1961; Faucheux & Libchaber 1994) is here produced by a permeable boundary. Its sensitivity to βs gives a possible experimental route to the empirical stress-jump coefficient.

## 5. Integrable corner singularity: no slip is not needed for a finite force

**Statement.**
- For no slip and λ ≠ 1, the flow at the contact circle behaves as ξ^ν with ν < 1, for example 0.914 at λ = 2.
- The stress is integrable, so the force is finite, unlike at a free surface (O'Neill et al. 1986).
- With slip, or with λ = 1, the corner flow is regular.

**Evidence:** Appendix B (eq:app_corner_det), §2 corner paragraph, fig_convergence.

**Why it matters.** It removes the need for slip as a regulariser, and it predicts the convergence rate of any smooth-basis method.

## Placement

- Abstract: all 5.
- Keywords.
- Introduction contributions: all 5.
- Body: §4.1 (2), §4.2 (2, 5), §5.3 (1), §6.1 (3, 4), Appendix B (5).
- Captions: fig_halfsum, fig_asymptotics, fig_regime, fig_p7, fig_convergence.
- Conclusion: all 5.
- Title: "pressure relief" (point 1), "rolling" (3), "anisotropic mobility" (4).
