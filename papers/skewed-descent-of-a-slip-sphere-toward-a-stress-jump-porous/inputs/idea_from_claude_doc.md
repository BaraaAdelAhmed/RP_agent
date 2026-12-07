# Source: Claude Doc https://claude.ai/artifact/RZwXrbEbFrvCZ9tmU69Wid (dated 2026-12-03)
# "Skewed Descent of a Slip Sphere Toward a Stress-Jump Porous Layer — Research Idea"

## 1. Motivation and gap
Full resistance of a slip sphere moving obliquely toward a planar fluid–porous interface with the Ochoa-Tapia–Whitaker
stress-jump condition; trajectory under a constant force at angle θ to the interface (settling on an inclined permeable bed).
Oblique motion = normal (axisymmetric, m=0) + parallel (m=1, translation–rotation coupled) modes. Normal mode near a
Brinkman stress-jump interface already solved (author's 2021 Eur. J. Mech. B/Fluids paper). Parallel mode across a
stress-jump interface believed open → main contribution. Applications: filtration on membranes/filter cakes, deposition
on biofilms and sediment beds, drug carriers near tissue/hydrogels.

## 2. Formulation
Sphere radius a, centre height h above z=0. Stokes fluid (μ) in z>0; Brinkman layer (k, μ_e) in z<0 (semi-infinite first,
finite thickness H later). U=(U_x,0,U_z), Ω=(0,Ω_y,0). Low Re.
- Stokes: μ∇²u = ∇p, ∇·u=0 (z>0)
- Brinkman: μ_e∇²v − (μ/k)v = ∇q, ∇·v=0 (z<0)
- Interface: continuous velocity, continuous normal stress, stress jump
  μ_e ∂v_t/∂z − μ ∂u_t/∂z = (βμ/√k) u_t
- Sphere: no penetration; Navier slip with slip length ℓ.
Groups: δ=h/a−1, α=a/√k, γ=μ_e/μ, β, λ=ℓ/a. Core–shell sphere as follow-up.

## 3. Method
F_z = −6πμa f_n U_z; (F_x, T_y/a) = −6πμa [[f_tt, f_tr],[4/3 g_rt, 4/3 g_rr]] (U_x, aΩ_y). Reciprocity check.
Normal mode: reuse 2021 paper (+slip). Parallel mode (new): Lamb solution m=1 + reflected Hankel-transform field in z>0;
Brinkman Hankel field decaying as exp(√(s²+α²/γ) z); interface conditions in Hankel space; slip by boundary collocation.
Fallback: tangential bipolar coordinates (Goldman–Cox–Brenner 1967, O'Neill 1964). Lubrication δ→0 by matched asymptotics.

## 4. Trajectory
Torque-free, F = F(cosθ,0,−sinθ). aΩ_y = −(g_rt/g_rr)U_x; U_x = F cosθ/(6πμa f_t,eff), f_t,eff = f_tt − f_tr g_rt/g_rr;
U_z = −F sinθ/(6πμa f_n). tanφ = (f_t,eff/f_n)… report: coefficient tables (4 s.f.), trajectories h(x), final approach
angle, contact time (finite vs infinite; critical permeability), rolling direction map on (α,β), sliding friction tanθ_c.

## 5. Validation / novelty / venue
Limits: α→∞ λ=0 (GCB 1967/O'Neill 1964); δ→∞ Basset slip sphere f_tt→(1+2λ)/(1+3λ); α→∞ λ>0 slip sphere near wall;
normal mode vs 2021 EJMB; δ→0 lubrication; reciprocity. Target: Physics of Fluids (JFM/PRFluids if contact-time
transition or rolling reversal is clean). Figures: sketch; 5 coefficients vs δ; β and λ effects; trajectories; rolling
phase map; contact time vs α. Risks: slow Hankel convergence at small gaps; check Faltas, Ashmawy, Saad, Sherief.
