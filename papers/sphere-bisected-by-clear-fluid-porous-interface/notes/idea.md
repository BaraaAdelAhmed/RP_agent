# Stage 1 — Idea notes

## Inputs (copied to `inputs/`)
- O'Neill, Ranger & Brenner, Phys. Fluids 29 (1986) 913 — slipping sphere half-submerged in a semi-infinite
  viscous fluid bounded by a planar free surface; full 6x6 resistance matrix (k_par^t, k_par^r, k_perp^t, k^c,
  k_perp^r) as exact Legendre series; Basset slip beta removes the contact-line singularity (k_par^t ~ 8 ln beta).
- Faltas, Sherief, Allam & Ahmed, J. Fluids Eng. 143 (2021) 071402 — same problem with a semi-infinite Brinkman
  medium below a free surface; exact series in modified spherical Bessel functions; resistances and mobilities vs
  slip and permeability; Stokes and Darcy limits.
- Faltas, Ashmawy, Mahrous, El Sayed & Ragab, Eur. J. Mech. B 117 (2026) 204441 — thermophoresis of the same
  half-submerged sphere at a Brinkman free surface; slip-flow regime, exact expressions.

## Common assumptions of all three (what the new paper relaxes)
1. The second medium is passive: a gas/vacuum, so the interface is stress-free (viscosity ratio -> 0).
2. Only one half of the sphere feels any fluid.
3. 90 deg contact angle, flat interface (Ca -> 0).
These make the problem separable in spherical coordinates (each mode satisfies the free-surface conditions).

## New idea
Sphere bisected by the plane interface between a clear fluid (Stokes) and a fluid-saturated porous medium
(Brinkman): both halves loaded, the two flows coupled across the interface.

## Key mathematical fact
With fluid on both sides, separation of variables fails on the interface theta = pi/2: Stokes modes go like r^n,
Brinkman modes like k_n(alpha r), and they cannot be matched term by term for all r > 1. So the exact series method
of the three inputs does not close. Options: (a) exact series in each region + interface/sphere conditions by
least-squares collocation (semi-analytical), validated against the exact limits; (b) viscosity-ratio perturbation
about the 2021 free-surface solution; (c) transform methods.

## Interface model choice (to settle with the author)
- Permeable interface (same fluid in both media, Ochoa-Tapia–Whitaker): continuity of all velocity components,
  of normal stress, tangential stress jump (coefficient beta_s). No contact line, no singularity.
- Impermeable immiscible interface (e.g. oil over a water-saturated bed): u_z = 0, continuity of tangential
  velocity and tangential stress, viscosity ratio lambda; contact line -> Basset slip needed.

## Exact limits available for validation
- Permeable, beta_s = 0, alpha -> 0, mu_eff = mu: sphere in unbounded Stokes fluid (Basset).
- Impermeable, lambda -> 0: Faltas et al. (2021). lambda -> infinity: O'Neill et al. (1986) on the upper half.
- alpha -> infinity: Darcy-like bed (wall-like lower half).
