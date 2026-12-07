# Research guide (copy of the Claude Doc, 2026-12-07)
Source: https://claude.ai/artifact/26LpwZK7N2Ub22f9weErDh

1. Idea: Janus sphere, gold cap heated by q(t) = q̄(1+cos ωt), unsteady Brinkman medium. Linear → drift (steady part,
   only net speed, depends on λ, κ) + dither (oscillating part, zero net displacement, amplitude, phase lag,
   oscillating stresslet). Messages: modulation adds no propulsion in linear theory but confines heat (δ_T = √(α/ω));
   in Brinkman the slip thrust does not cancel → U depends on permeability (Leshansky 2009); phase lag/stresslet vs ω.
2. Configuration: rigid impermeable sphere radius a (k_p, α_p) in Brinkman medium (K, μ̃, ε, k_e, α_e); cap flux
   q(t) f(θ), f = cos θ H(cos θ). Re, Pe ≪ 1 keeping ∂/∂t; |U_ω|/ω ≪ a; orientation fixed; slip v_s = −μ_T ∇_s T.
   λ = a√(μ/(μ̃K)), Ω_T = a√(ω/α_e), Ω_Tp = a√(ω/α_p), M = a√(ωρ/(εμ̃)) (M² = Ω_T² Pr), Γ = √(λ² − iM²), κ = k_p/k_e,
   m* = m_p/(ρa³). Scales a, q̄a/k_e, U_ref = μ_T q̄/k_e. σ_p = e^{iπ/4}Ω_Tp, σ_e = e^{iπ/4}Ω_T.
3. Thermal: f = Σ q_n P_n, q0=1/4, q1=1/2, q2=5/16, q4=−3/32, q6=13/256, odd n≥3 zero,
   q_{2k} = (−1)^{k+1}(4k+1)(2k−3)!!/(2^{k+2}(k+1)!). Steady: Θ_e = Σ q_n/(nκ+n+1) r^{−(n+1)} P_n.
   Oscillating: Θ_e = Σ B_n h_n(σ_e r) P_n, Θ_p = Σ A_n j_n(σ_p r) P_n,
   B_n = q_n j_n(σ_p)/[κσ_p j_n'(σ_p) h_n(σ_e) − σ_e j_n(σ_p) h_n'(σ_e)].
4. Flow, lab frame: (ρ/ε)∂v/∂t = −∇p + μ̃∇²v − (μ/K)v. ψ = Σ[E_n r^{−n} + F_n √r K_{n+1/2}(Γr)] G_{n+1}.
   BCs at r=1: v_r = U cos θ, v_θ = −U sin θ + v_s. Force: steady F=0; oscillating −iω m_p U_ω = F_ω. Derive F from
   traction (do not trust F = (4π/3)Γ²E₁). In Brinkman, slip produces net force.
5. Results: U_s(λ,κ); |U_ω|, φ vs ω; stresslet S(ω); heat confinement (peak ΔT at distance d vs ω);
   oscillation amplitude |U_ω|/ω vs drift per cycle 2πU_s/ω.
6. Validation: ω,λ→0: Bickel et al. 2013 / Jiang et al. 2010; ω→0, λ>0: Leshansky 2009; λ→0, ω>0: Wang & Ardekani
   2012; no slip imposed oscillation: classical unsteady Brinkman drag; κ→0,∞.
7. Open: novelty search; force derivation; μ_T model (Würger 2010); size/frequency window; orientation consistency
   (collimated beam); porous interior as future work.
