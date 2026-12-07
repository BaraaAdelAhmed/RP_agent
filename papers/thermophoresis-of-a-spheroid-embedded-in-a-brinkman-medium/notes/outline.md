# Outline (Stage 3, 2026-12-07)

Working title: Permeability breaks the shape invariance of thermophoresis: an aerosol spheroid in a Brinkman medium
Target: Physics of Fluids (revtex4-2, aip, pof options). At most three subsections per section.

Decisions taken (author did not object): thermal stress slip C_h included; velocity scale with the gas kinematic
viscosity ν; O(ε²) perturbation plus boundary collocation for finite aspect ratios.

Symbols: polar semi-axis b (length scale), equatorial semi-axis b(1+ε), ε > 0 oblate, ε < 0 prolate; aspect ratio
χ = 1 + ε (equatorial/polar); α = b√(μ/(μ̃K)); k* = k_p/k_A; C̃_t = C_tℓ/b, C̃_m = C_mℓ/b, C_s, C̃_h; Kn = ℓ/b.
Main output: U* = U/U_c, U_c = C_s ν E∞/T₀ (gas ν); also the shape-sensitivity ratio
Λ(ε, α) = U*(ε, α)/U*(0, α) and the coefficients U₁*(α), U₂*(α) of U* = U₀* + εU₁* + ε²U₂*.

---

## Abstract
Guide bullets: aerosol filtration context → clear-gas shape invariance vs no non-spherical Brinkman theory → O(ε²)
+ collocation → invariance broken, quantitative coupling → filter design / shape-selective separation.

## 1. Introduction (guide points only)
1.1 Thermophoresis of aerosols in fibrous media — filtration, thermophoretic precipitators, why Brinkman.
1.2 Related work — (a) Brinkman thermophoresis: Faltas & Ragab 2019, 2021; Faltas & Saad 2023; Faltas, Sherief &
    Ismail 2023; Ayman et al. 2024; Faltas et al. 2025; Nishad & Madasu 2025. (b) Non-spherical thermophoresis in a
    clear gas: Williams 1986; Keh & Ou 2004; Mohan & Brenner 2006; Senchenko & Keh 2007. (c) Deformed bodies in a
    Brinkman medium: Madasu et al. 2021; Madasu & Sarkar 2023. (d) Shape invariance of phoresis and its breaking by a
    finite screening length: Ganguly & Gupta 2026 (electrophoresis analogue). Gap.
1.3 Contributions (novelty-report bullets) and organisation.

## 2. Problem Formulation: an aerosol spheroid in a thermally conducting Brinkman medium
2.1 Geometry, porous medium and regime of validity
    - Spheroid surface r = r₀(ζ) to O(ε²); spherical coordinates (r, θ, φ), ζ = cos θ; G₂, G₄.
    - Medium: high-porosity fibrous filter, effective viscosity μ̃, permeability K, effective conductivity k_A
      (bounded by parallel/series models), local thermal equilibrium; particle conductivity k_p.
    - Assumptions with justification: Re, Pe ≪ 1; Kn ≲ 0.1 (slip-flow); fibre spacing > 2 max semi-axis;
      quasi-steady; translation along the axis (no rotation by symmetry of the axisymmetric problem).
2.2 Thermal problem
    - Laplace equations in both phases; far field T → T₀ + E∞ z; regularity; temperature jump T_m − T_p = C̃_t n·∇T_m;
      flux continuity n·∇T_m = k* n·∇T_p. Surface operators (n, s, n·∇, s·∇) to O(ε²) — derivation in App. A.
2.3 Brinkman flow, slip conditions and the force-free condition
    - Brinkman equations, E²(E² − α²)ψ = 0 in the lab frame; decay at infinity.
    - No penetration; tangential slip: thermal creep C_s, frictional slip C̃_m, thermal stress slip C̃_h.
    - Force F* = α²(U*V_p* + 4π lim rψ*/sin²θ) (derived in App. C; verified against direct stress integration);
      force-free condition determines U*. Discussion of why the problem is hard: shape couples Legendre/Gegenbauer
      modes; non-separable in spheroidal coordinates for α > 0; V_p* depends on ε so lower orders feed higher ones.

## 3. Second-order perturbation solution and the breaking of shape invariance
3.1 Temperature field to O(ε²)
    - Expansion T = T⁽⁰⁾ + εT⁽¹⁾ + ε²T⁽²⁾; transfer of conditions to r = 1; P₁, P₃, P₅ modes; closed-form coefficients
      (App. B).
3.2 Flow field and thermophoretic velocity to O(ε²)
    - Stream-function modes G₂, G₄, G₆ with r⁻ⁿ⁺¹ and √r K_{n−1/2}(αr); slip forcing from 3.1; force-free condition
      order by order → U₀*(α), U₁*(α), U₂*(α) in closed form.
3.3 Limiting cases and the shape–permeability coupling
    - ε → 0: Faltas & Ragab 2019; α → 0, ε → 0: Brock 1962; α → 0, O(ε): Senchenko & Keh 2007 / Mohan & Brenner 2006;
      Darcy limit U* = O(α⁻¹) with explicit coefficient; insulating + pure creep: U₁*(0) = U₂*(0) = 0 but
      U₁*(α) ≠ 0 — physical mechanism (Darcy force weighs particle volume and potential dipole differently).

## 4. Boundary-collocation solution for finite aspect ratios
4.1 Representation and collocation scheme
    - Truncated series in P_n (temperature) and Gegenbauer/Bessel modes (flow) on spherical coordinates; exact
      spheroid boundary; least-squares collocation; algorithm environment; cost.
4.2 Convergence and validation
    - Convergence table in N; agreement with Keh & Ou 2004 (exact spheroidal, α = 0) and with the O(ε²) result as
      ε → 0; error of the perturbation result vs aspect ratio.

## 5. Results and Discussion
5.1 Parameters, baselines and validation
    - Table 1: dimensionless parameters and realistic ranges for fibrous filters (α 0–20, k* 0.01–100 log, C_s 1.17,
      C̃_t 0–0.5, C̃_m 0–0.5, C̃_h 0–0.3, χ 0.6–1.6). Baselines: sphere in Brinkman (FR2019), spheroid in a clear gas
      (Keh & Ou 2004), O(ε) clear-gas theory.
    - Table 2: comparison with published values (limits). Table 3: collocation convergence.
5.2 Shape–permeability coupling
    - Figures P1, P2, P7, P8, streamline figure.
5.3 Conductivity and slip effects, and implications for fibrous filters
    - Figures P3–P6, P9; insights, limitations (LTE, small Pe, Brinkman validity, axial translation only),
      sensitivity.

## 6. Conclusion
Guide bullets.

## Appendices
A. Surface operators and transfer of conditions to r = 1 (all steps).
B. Coefficients of the O(ε) and O(ε²) temperature and flow fields.
C. Derivation of the force formula in a Brinkman medium.

---

## Figures and tables

Non-parametric:
- Fig. 1 Schematic: oblate and prolate spheroid (two insets), semi-axes b and b(1+ε), axis z, E∞ arrow, fibrous
  medium shading with K, μ̃, k_A; particle k_p; U along −z. No boundary conditions.
- Fig. 2 Validation: U* vs aspect ratio χ ∈ [0.6, 1.6] at α = 0 — collocation (markers), exact Keh & Ou 2004 (line),
  O(ε) and O(ε²) (dashed); claim: O(ε²) good to |ε| ≲ 0.3, collocation exact.
- Fig. 3 Streamlines (4 panels, lab frame): oblate χ = 1.3 and prolate χ = 0.7, at α = 0 and α = 5, insulating,
  pure creep; claim: screening confines the disturbance, the pressure dipole survives.
- Table 1 parameters; Table 2 limit comparison; Table 3 collocation convergence.

Parametric (each: x = one parameter, curves = second parameter). Default fixed values unless stated:
k* = 0.1, C_s = 1.17, C̃_t = 0.1, C̃_m = 0.1, C̃_h = 0, α = 2, χ = 1.3. Curve values to be confirmed with
`rp.py curves` in Stage 4.
- P1 U* vs α (log, 10⁻²–10²), curves χ ∈ {0.6, 0.8, 1, 1.25, 1.6}, insulating pure creep (k* = 0, C̃_t = C̃_m = 0):
  curves coincide at α → 0 (invariance) and fan out for α ≳ 0.3 — the headline figure.
- P2 U* vs χ (0.6–1.6), curves α ∈ {0, 0.5, 2, 5, 20}; collocation markers on perturbation lines; oblate/prolate
  asymmetry grows with α.
- P3 U* vs k* (log, 10⁻²–10²), curves χ ∈ {0.6, 1, 1.6}, α = 2: conductivity reverses/attenuates shape effects.
- P4 U* vs C̃_t (0–0.5), curves α ∈ {0, 1, 5, 20}.
- P5 U* vs C̃_m (0–0.5), curves χ ∈ {0.6, 0.8, 1, 1.25, 1.6}.
- P6 U* vs C̃_h (0–0.3), curves α ∈ {0, 1, 5, 20} (thermal stress slip can reverse the direction — check).
- P7 Shape coefficients U₁*(α) and U₂*(α) vs α (log), curves k* ∈ {0, 0.1, 1, 10}: the coupling coefficient that
  vanishes at α = 0 for the insulating creep-only case.
- P8 Regime map in the (α, χ) plane: contours of |Λ − 1| (shape effect, %) with the line where O(ε²) error = 1%.
- P9 Application: dimensional thermophoretic velocity vs particle polar semi-axis b (0.1–10 μm) in a filter of
  given K, for χ ∈ {0.5, 1, 2}; claim: shape-selective separation window.


Note (Stage 4): collocation in spherical harmonics converges to 5–6 digits only for 0.6 ≤ χ ≤ 1.6 (N = 32);
the plotted range of χ is restricted accordingly.
