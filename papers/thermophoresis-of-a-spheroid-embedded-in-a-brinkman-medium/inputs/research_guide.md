# Thermophoresis of a Spheroid in a Brinkman Medium — Research Guide

Copied 2026-12-07 from the linked Claude doc (https://claude.ai/artifact/7mXVcTJREAf2hwJSgrWEft), dated 2026-12-04.
Author: A. S. Aamer

## 1. Problem and novelty
The study finds the axisymmetric thermophoretic velocity of a slightly deformed spheroid, carried to O(ε²), embedded
in a Darcy–Brinkman medium. A uniform temperature gradient is imposed at infinity, parallel to the axis of symmetry.

Two literatures meet here, and both are mature:
- Brinkman thermophoresis, spheres and cylinders only. Faltas & Ragab: sphere (2019), cylinder (2021). Later papers
  added cavities, walls, microchannels, small Péclet number, concentration, interfaces, and micropolar or hydrogel media.
- Non-spherical thermophoresis, clear gas only. Leong (1984); Keh & Ou (2004, exact spheroidal coordinates); Keh &
  Chang (2009); Mohan & Brenner (2006); Senchenko & Keh (2007, to O(ε)); Chang & Keh (2010).

The report found no study combining a spheroid with Brinkman thermophoresis (plausible, not yet confirmed).

Three contributions:
1. Breaking shape invariance (main hook). In a clear gas, an insulating particle (k_p = 0) driven only by thermal
   creep (C_m = C_t = 0) migrates at a speed independent of its shape, like Morrison's electrophoresis result. The
   Brinkman screening length √K breaks this, so eccentricity couples to permeability even as k_p → 0.
2. Second-order shape–permeability coupling. The O(ε²) correction matters most when α > 1. Senchenko & Keh (2007)
   stopped at O(ε).
3. Complete slip physics: temperature jump (C_t), thermal creep (C_s), frictional slip (C_m), optionally thermal
   stress slip (C_h). Checks in both Stokes (α → 0) and Darcy (α → ∞) limits.

Physical setting: aerosol particles moving through a high-porosity fibrous filter.

## 2. Geometry and surface operators
Lengths normalized by the polar semi-axis b. Equatorial semi-axis a = b(1 + ε), |ε| ≪ 1: ε > 0 oblate, ε < 0 prolate.
ζ = cos θ, G₂ = (1 − ζ²)/2, G₄ = (1 − ζ²)(5ζ² − 1)/8.

    r_0(ζ) = 1 + 2εG_2 − (3/5)ε²(G_2 + 4G_4),     1/r_0 = 1 − 2εG_2 + ε²(3G_2 − 2G_2²)

Normal n = n_r e_r + n_θ e_θ, tangent s = −n_θ e_r + n_r e_θ:

    n_r = 1 − 2ε² sin²θ ζ²,     n_θ = −ζ sinθ [2ε + ε²(8G_2 − 3)]

Transfer of a condition g = 0 from r = r_0 to r = 1:

    g(r_0) = g(1) + [2εG_2 − (3/5)ε²(G_2 + 4G_4)] g_r(1) + (4/5)ε²(G_2 − G_4) g_rr(1) + O(ε³)

Temperature in Legendre P_n, stream function in Gegenbauer G_n; G₂ = (P₀ − P₂)/3.

## 3. Thermal boundary-value problem
Steady, Pe ≪ 1, isotropic medium, local thermal equilibrium. ∇²T_p = 0 (r < r_0), ∇²T_m = 0 (r > r_0).
C̃_t = C_t ℓ/b, k* = k_p/k_A.
1. T_p finite at r → 0.
2. T_m → T_0 + E_∞ b r cosθ as r → ∞ (particle migrates toward −z for E_∞ > 0).
3. Temperature jump on r = r_0: T_m − T_p = C̃_t (n·∇T_m) (gas-side gradient, no conductivity factor).
4. Flux continuity: n·∇T_m = k* (n·∇T_p).

    n·∇T = [1 − 2ε² sin²θ ζ²] ∂T/∂r − ζ sinθ [2ε + ε²(4G_2 − 3)] ∂T/∂θ

(Note: the n_θ above has (8G_2 − 3); this operator has (4G_2 − 3) — inconsistency to resolve.)
k_A between the parallel and series models.

## 4. Hydrodynamic boundary-value problem
    ∇·q = 0,  μ̃∇²q − (μ/K) q = ∇p,  E²(E² − α²)ψ = 0,  α = b√(μ/(μ̃K))
1. Far field q → 0.
2. No penetration on r = r_0: (q_r − U cosθ) n_r + (q_θ + U sinθ) n_θ = 0.
3. Tangential slip: (q − U e_z)·s = (C_s μ/(ρ T_0)) (s·∇T_m) + (C_m ℓ/μ̃)(n·Π·s)
   - s·∇T_m = −n_θ ∂T_m/∂r + (n_r/r_0) ∂T_m/∂θ, n_r/r_0 = 1 − 2εG_2 + ε²[3G_2 − 2G_2² − 2 sin²θ ζ²]
   - n·Π·s = n_r n_θ (Π_θθ − Π_rr) + (n_r² − n_θ²) Π_rθ
4. Force-free: F_z* = α²(U* V_p* + 4π lim r ψ*/sin²θ) = 0, V_p* = (4/3)π(1+ε)² — to be confirmed.
Velocity scale U_c = C_s ν E_∞ / T_0 (gas ν vs effective density: open).

## 5. Corrections to carry over
- 1/r_0 at O(ε²) as above (notes had −ε²(2G₂² + 3G₂)).
- No k in the temperature jump; flux continuity with k_A and k_p; add far-field, origin and transfer conditions.
- Typo 3ε²(8G₂ − 3) → ε²(8G₂ − 3) in the E·n derivation.
- One subscript system (p particle, m medium). Heat flux q not E; mean free path ℓ or λ.
- ε > 0 oblate throughout (Chapter 2 Fig. 2.1 reversed). Don't copy Chapter 2 Eq. (2.4.2) (drops factor 2 in 2G₂²).
- Chapter 2 Eq. (2.4.9): (q_θ + U sinθ). Chapter 2 Eq. (2.5.6): check +1 vs +3 in the O(ε) bracket.
- One length symbol for the polar semi-axis.

## 6. Open questions
- Velocity scale (gas density vs ρ_A); check Faltas & Ragab (2019).
- Force formula and its signs.
- Novelty search (Faltas, Ragab, El-Sapa, Saad, Madasu 2019–2026). O(ε²) alone is not new in Brinkman deformed-sphere papers.
- Verify: Stokes drag ratio 1 + (4/5)ε + (2/175)ε²; Kundu, Dey & Prakash (JFM 2026), electrophoresis of a deformed sphere in a gel.
- Shape invariance: confirm from Mohan & Brenner (2006) the exact conditions.
- Thermal stress slip C_h: include or not.

## 7. Validation limits
| Limit | Must recover |
|---|---|
| ε → 0 | Sphere in Brinkman medium: Faltas & Ragab (2019) |
| ε → 0, α → 0, no C_h | Brock (1962); Epstein (1929) when C_t = C_m = 0 |
| α → 0, to O(ε) | Mohan & Brenner (2006); Senchenko & Keh (2007) |
| α → ∞ | Finite Darcy-limit mobility |
| k_p = 0, C_m = C_t = 0, α = 0 | Velocity independent of ε |

Validity: Kn = ℓ/b ≲ 0.1; fibre spacing > 2 max(a, b).
Targets: Physics of Fluids, Archives of Mechanics, Journal of Aerosol Science.
