# Changes of behaviour (exact locations; all from root finding on the closed forms)

| Figure / curve | Change | Location and dependence | Verified | Mechanism | Stated in |
|---|---|---|---|---|---|
| Fig. 4, |U_ω|/U_s | corner (half of drift) | Ω_T = 3.45 (λ = 0), 4.8 (λ = 30); moves up with λ because Darcy drag λ² delays the inertial factor until M ≈ λ | brentq; grid 3.46 | thermal filter Ω_T⁻¹ times inertial filter M⁻¹ | abstract, Sec. 4.3, discussion, conclusion |
| Fig. 4, slope | −2 power law | Ω_T ≫ 1; error of Eq. (Uwhigh) 1.3e-3 at Ω_T = 1e3, O(M⁻¹) | referee_checks §4 | one power thermal, one inertial | Sec. 3.3, 4.3 |
| Fig. 4, open circles | end of model validity | Ω_T = λ/√Π: 5.3 (λ = 2), 15.9 (λ = 6), 79 (λ = 30) | closed form | ωK/ν = εM²/λ² = 1 | Sec. 2.1, 4.3, captions 4, 7, 9, 10 |
| Fig. 5, gold phase | overshoot above 90° | crosses 90° at Ω_T = 5.5, max 96° at Ω_T = 10.2 (λ = 0) | brentq / bounded minimiser | particle inertia dominates before the history term Γ grows | Sec. 4.3 |
| Fig. 7, λ = 0 | plateau | |S_ω|/S_s → 0.50 (silica), real | Eq. (Sinf), error 6e-3 at Ω_T = 1e3 | Stokes-layer gain ∝ M cancels thermal loss ∝ Ω_T⁻¹ | Sec. 3.3, 5.1, abstract |
| Fig. 8, κ = 300 / 20 | |S_ω| crosses 1.1 S_s; phase lag turns into a lead | onset Ω_T = 2.9 / 3.3; max 4.1 / 1.91 within Ω_T ≤ 30; lead 32° at Ω_T = 30 | brentq | conducting particle keeps c₂ quasi-steady while the hydrodynamic factor grows like |Γ| | Sec. 5.1, abstract, conclusion |
| Fig. 9, contour 1.1 | onset in κ | κ = 5.4 (λ = 0, Ω_T ≤ 30); asymptotic criterion κ > 10.4; λ = 3: κ = 19 but only for Ω_T > 8.9 > 7.9 (M = λ), none within validity (max 1.076 for κ ≤ 1000) | brentq; referee_checks §2 | intermediate frequencies: thermal factor still ≈ 1 while |Γ| grows | Sec. 3.3, 5.1, abstract, conclusion, Fig. 9 caption |
| Fig. 10, λ = 0 | ratio decreasing with r | e-folding at the viscous depth 1/Re Γ; 0.16 at r = 2, Ω_T = 9 | stored figure data | oscillating flow confined to the Stokes layer | Sec. 5.2 |
| Fig. 12 | exponential decay | rate Ω_T/√2 per radius | closed form Im σ_e | thermal wave | Sec. 3.3, 5.3 |
