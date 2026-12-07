# Outline — Physics of Fluids (REVTeX 4.2, aip, reprint/two-column)

Working title (recommended): *Drift, dither and stir: a pulsed-laser Janus particle in an unsteady Brinkman medium*
(alternatives in `title_options.md`). Direction: P1 (approved 2026-12-07), particle inertia kept.

Symbols (from the research guide, kept throughout): a radius; k_p, α_p particle conductivity and diffusivity; medium
K, μ, μ̃, ε, ρ, k_e, α_e; cap flux q(t) f(θ), q(t) = q̄(1 + cos ωt), f = cos θ H(cos θ) = Σ q_n P_n(cos θ);
slip v_s = −μ_T ∇_s T; λ = a√(μ/(μ̃K)); Ω_T = a√(ω/α_e), Ω_Tp = a√(ω/α_p); M = a√(ωρ/(εμ̃));
Γ = √(λ² − iM²); κ = k_p/k_e; m* = ρ_p/ρ (density ratio); σ_e = e^{iπ/4}Ω_T, σ_p = e^{iπ/4}Ω_Tp;
scales a, q̄a/k_e, U_ref = μ_T q̄/k_e; time convention e^{−iωt}.
Derived group: M²/Ω_T² = 1/(Pr εη) ≡ P (η = μ̃/μ, Pr = ν/α_e; P ≈ 1/7 in water — corrected in Stage 4, was Pr/(εη)), so the independent groups are
(λ, Ω_T, κ, α_p/α_e, m*, P).

---

## Abstract (guide bullets + commented draft)
- Context: laser-heated Janus particles self-propel by self-thermophoresis; pulsed and modulated lasers are used,
  and biomedical targets are gels and tissue (Brinkman media).
- Gap: theory exists for steady self-thermophoresis in a fluid, for squirmers in Brinkman media, and for externally
  driven oscillatory transport (El Sayed et al. 2026; El-Sapa et al. 2026), but not for a self-heated particle under
  modulated heating in an unsteady Brinkman medium.
- What we do: exact multipole solution, thermal waves + unsteady Brinkman modes + particle inertia, force from the
  traction.
- Key results: closed-form drift U_s(λ, κ); dither amplitude/phase; oscillating stresslet and its screened reach;
  criteria for instantaneous reversal of motion and of stirring; excess heating confined within δ_T. Numbers after
  the computations.
- Implication: what modulation can and cannot buy in experiments (control of stirring and local heating, not speed).

## I. Introduction (guide points only)
- A. Laser-driven Janus particles and modulated heating: Jiang et al. 2010; Bickel et al. 2013; Avital & Miloh 2021;
  Truong et al. 2026; Khoshzaban et al. 2025 (ns pulses).
- B. Swimming and transport in porous and unsteady environments: Leshansky 2009; Nganguia & Pak 2018;
  Guzmán-Lastra & Lushi 2025; Zhang et al. 2025 (self-diffusiophoresis in Brinkman); unsteady swimmers:
  Wang & Ardekani 2012; Redaelli et al. 2023; Maity & Burada 2022; Brinkman thermophoresis: Faltas et al. 2023,
  Ayman et al. 2024; oscillatory and transient porous-particle transport: El Sayed et al. 2026, El-Sapa et al. 2026.
  Gap: drift + zero-mean oscillation is known for an imposed gradient (El Sayed et al. 2026); a self-heated cap
  excites all modes — never solved, nor in an unsteady Brinkman medium.
- C. Contributions (the four bullets of the novelty report, section 5) and organisation.

## II. Problem Formulation: A Cap-Heated Janus Sphere in an Unsteady Brinkman Medium
- A. Configuration, assumptions and dimensionless groups
  - Rigid impermeable sphere, gold cap 0 ≤ θ ≤ π/2 absorbing q(t) f(θ) (Fig. 1 schematic); laboratory frame, matrix
    at rest; particle velocity U(t) e_z.
  - Assumptions with justification: Re ≪ 1 and Pe ≪ 1 with ∂/∂t kept (Re·St = O(1)); small oscillation amplitude
    |U_ω|/ω ≪ a (linearisation at r = a, with its numerical range); fixed orientation (rotational diffusion time
    ≈ 6 s for a = 1 μm vs period ~10⁻⁵ s); local thermal equilibrium, effective k_e, α_e; Brinkman validity
    (pore scale ≪ a; ωK/ν ≪ 1, as in El Sayed et al. 2026); the cap is thin and only sets the flux; collimated-beam
    caveat (heating follows the cap while the cap faces the beam).
  - Table I: symbols, definitions, physical values (water, silica/gold, agarose-like gel).
- B. Thermal problem
  - Heat equations in both regions, continuity of T, flux jump κ∂Θ_p/∂r − ∂Θ_e/∂r = q(t) f(θ), decay, regularity.
  - Split T = T_∞ + Θ^s + Re[Θ^ω e^{−iωt}]; Legendre expansion of f with q_n (corrected q_{2k}).
- C. Unsteady Brinkman flow, slip and force balance
  - (ρ/ε)∂v/∂t = −∇p + μ̃∇²v − (μ/K)v, ∇·v = 0, v → 0; no penetration and thermophoretic slip at r = a
    (linearised); dynamic equation m_p dU/dt = F(t) (steady part: F = 0).
  - Observables defined here: U(t) = U_s + Re[U_ω e^{−iωt}]; stresslet S(t) defined as the first moment of the surface
    traction (and shown to equal the n = 2 mode coefficient); medium temperature excess.
  - Why it is not trivial: thermal waves in two media with different diffusivities; slip in a Brinkman medium
    produces a net force (thrust and drag do not separate); inertia (particle and fluid) couples to Γ.

## III. Analysis: Thermal Waves, Screened Modes and the Particle Response
- A. Thermal solution
  - Steady: Θ^s_e = Σ q_n/(nκ + n + 1) r^{−(n+1)} P_n (and interior).
  - Oscillating: Θ^ω_e = Σ B_n h_n^{(1)}(σ_e r) P_n, Θ^ω_p = Σ A_n j_n(σ_p r) P_n, B_n in closed form.
  - Slip modes: v_s = Σ_n β_n(ω) dP_n/dθ … expressed as squirming modes B_n(ω) (with sign convention); low- and
    high-Ω_T asymptotes of B_n(ω) (δ_T ≪ a: β_n ∝ σ_e^{-1}).
- B. Flow solution and hydrodynamic force
  - ψ = Σ_n [E_n r^{−n} + F_n √r K_{n+1/2}(Γr)] G_{n+1}; per-mode 2×2 systems; closed forms for E_n, F_n.
  - Force by integration of the traction over r = a (derivation in Appendix B), checked against the rigid-sphere
    unsteady Brinkman drag (El-Sapa et al. 2026 rigid limit with σ → −iω; Feng et al. 1998 steady; Stokes–Basset
    when λ → 0).
  - Stresslet: the n = 2 coefficient; far-field structure (n = 1 potential dipole r^{−3} unscreened; Brinkman part
    and all n ≥ 2 decay like e^{−Γr}).
- C. Drift, dither and stir: closed forms and limits
  - U_s(λ, κ) closed form; limits λ → 0 (Bickel et al. 2013: U = (2/3)β_1) and Leshansky 2009 factor.
  - U_ω(Ω_T, λ, κ, m*, P) closed form; limits ω → 0 (→ U_s per unit heating), λ → 0 (Wang & Ardekani 2012),
    high frequency (added-mass/Basset/Brinkman asymptotes).
  - Reversal criteria: instantaneous backward motion iff |U_ω| > U_s; instantaneous switch of stirring sign iff
    |S_ω| > |S_s| (since q(t) ≥ 0 these are not automatic — they test whether fluid/particle inertia can overshoot).
  - Excess heating: Θ^ω/Θ^s at distance d; decays as e^{−d/δ_T} beyond the particle.
  - Mode truncation N: convergence argument (q_n ~ n^{−3/2}; slip and flow coefficients decay further).

## IV. Results and Discussion
- A. Parameters, convergence and validation
  - Table II: parameter values and ranges (a = 0.5–2 μm; ω = 10⁴–10⁷ rad/s → Ω_T ≈ 0.1–30; λ = 0–20 for gels with
    K ≈ 10⁻¹⁶–10⁻¹³ m²; κ = 0.1–300 (silica ≈ 2.2, polystyrene ≈ 0.2, gold-rich ≫ 1); m* = 1–2.2 (silica);
    P ≈ 7/(εη)).
  - Validation figure (Fig. 2) and convergence table in N.
- B. Drift and dither of the particle (Figs. 3–6)
- C. Stirring and heating of the medium (Figs. 7–10, streamlines Fig. 11, temperature fields Fig. 12)
- D. Insights, limitations and sensitivity: linear theory; orientation; beam geometry; thermal slip model; when
  nonlinearity (finite |U_ω|/ω) matters.

## V. Conclusions (guide bullets)
## Appendices
- A. Coefficients: thermal B_n, A_n; flow E_n, F_n; all closed forms.
- B. Force and stresslet from the surface traction (full derivation), and the convergence study.

---

## Figures and tables

| # | Figure | Axes and curves | Claim it supports |
|---|---|---|---|
| 1 | Schematic | Sphere, gold cap, beam with q(t) sketch, Brinkman medium (pores), U(t) e_z, labels a, K, k_p, k_e. No BCs, no equations | Configuration |
| 2 | Validation (4 panels) | (a) U_s vs λ: present vs Leshansky-factor × Bickel speed; (b) rigid-sphere force vs Ω for El-Sapa et al. 2026 rigid limit / Feng et al. steady; (c) λ = 0: |U_ω| vs M vs unsteady-squirmer result; (d) κ → 0, ∞ limits of U_s | Correctness |
| T1 | Symbols table | — | Notation |
| T2 | Parameters | — | Physical realism |
| T3 | Convergence in N | U_s, U_ω, S_ω at N = 4…40 for two hard cases | Truncation |

### Parametric figures (≥ 6), each a family of curves
| # | x-axis | y-axis | curves (all visible) | fixed | claim |
|---|---|---|---|---|---|
| 3 | λ (0.01–30, log) | U_s/U_ref | κ = 0.2, 1, 2.2, 10, 100 | — | Brinkman screening and conductivity set the drift; Leshansky-type rise with λ, κ shrinks the slip |
| 4 | Ω_T (0.05–50, log) | |U_ω|/U_s | λ = 0, 1, 3, 10 | κ = 2.2, m* = 2.2, P = 7, α_p/α_e = 6 | Dither falls once δ_T < a; Brinkman resistance and screening shift the corner |
| 5 | Ω_T | phase lag φ (deg) | m* = 0, 1, 2.2, 5 | λ = 1, κ = 2.2 | Particle inertia vs thermal lag: which delay dominates the phase |
| 6 | Ω_T | |U_ω|/U_s and φ (2 panels) | κ = 0.2, 2.2, 20 (α_p/α_e tied to material) | λ = 1, m* = 2.2 | Particle conductivity controls the thermal lag (interior thermal wave) |
| 7 | Ω_T | |S_ω|/|S_s| | λ = 0, 1, 3, 10 | κ = 2.2, m* = 2.2 | Stirring amplitude vs frequency; tests the stir-switch criterion |S_ω| > |S_s| |
| 8 | Ω_T | arg S_ω (deg) | κ = 0.2, 2.2, 20 | λ = 1 | Phase of stirring vs heating; when the medium stirs out of phase |
| 9 | r/a (1–6) | stirring reach: |v_θ^ω(r, π/2)| / |v_θ^ω(1, π/2)| | λ = 0, 1, 3, 10 at Ω_T = 2 (2 panels: Ω_T = 0.5, 5) | κ = 2.2 | Brinkman screening vs viscous depth set how far the oscillating stirring reaches |
| 10 | d/a (1–6) | excess heating |Θ^ω_e(d, 0)| / Θ^s_e(d, 0) | Ω_T = 0.1, 1, 3, 10 | κ = 2.2 | Modulation's extra heating stays within ~δ_T of the particle |
| 11 | Regime map (Ω_T, λ) | contours of |U_ω|/U_s and |S_ω|/|S_s| | — | κ = 2.2, m* = 2.2 | Where reversal of motion or of stirring could occur (or proof that it cannot) |
| 12 | Streamlines (4+ panels) | steady flow; oscillating flow at ωt = 0, π/2, π, 3π/2 (λ = 1, Ω_T = 2) | — | Stirring structure and screening |
| 13 | Temperature fields (2–4 panels) | |Θ| at Ω_T = 0.1 and 5, κ = 0.2 and 20 | — | Confinement of the thermal wave |

Curve values will be adjusted with `rp.py curves` if any pair is indistinguishable.


---

## As written (Stage 4, 2026-12-07) — differences from the plan above

- Title 1 (approved). Results has three subsections (A setup/validation; B drift and dither; C stirring, heating and
  limits) to respect the three-subsection rule; one appendix with two subsections (coefficients; traction, force,
  stresslet, convergence).
- Correction: P = 1/(Pr εη) ≈ 1/7, not 7. With it the silica stresslet is attenuated, not amplified; the stress
  dipole reverses only for conducting particles (κ ≳ 6 in a liquid, ≳ 20 at λ = 3). Headline results now:
  particle never reverses; stirring outlives swimming (S survives, U filtered by inertia); amplification and
  puller–pusher alternation for conducting particles, suppressed by screening; heating and oscillating flow confined.
- New closed forms: S = (8π/3)c₂(Γ²+3Γ+3)/(1+Γ); high-frequency limits of U_ω (Ω_T⁻², 90°) and S_ω/S_s (finite,
  effusivity ratio); amplification criterion √P(2κ+3) > 3(1+κ/√γ).
- Figures as built: 1 schematic; 2 validation (3 panels); 3 drift vs λ; 4 dither vs Ω_T (λ = 0, 2, 6, 30);
  5 inertia (m*ε = 1, 2.1, 5, 18); 6 material (κ = 0.2, 2.3, 20, 300); 7 stresslet vs Ω_T (silica, λ set as Fig. 4);
  8 stresslet vs material; 9 regime map (Ω_T, κ) for λ = 0 and 3; 10 reach of the mode-2 flow; 11 streamlines;
  12 excess heating on the axis; 13 temperature fields. Table I symbols, Table II parameters, Table III convergence
  (appendix).
