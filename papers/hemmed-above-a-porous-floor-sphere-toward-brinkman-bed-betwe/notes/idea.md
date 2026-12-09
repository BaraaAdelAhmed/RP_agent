# Stage 1 — Idea (started 2026-12-09)

Source: Paper Pipeline app, idea card "Hemmed above a porous floor: creeping motion of a sphere toward a Brinkman bed
between rigid side walls" (target venue: Physics of Fluids; co-author on card: Baraa A. Ahmed), with the attached
research note `inputs/three_interfaces_proposal.pdf` (5 pages, 7 Dec 2026; text in `inputs/three_interfaces_proposal.txt`).

## What the card and the note propose
- One paper in three stages: (A) sphere moving normal to a stress-jump Brinkman floor (validation against the authors'
  2021 Eur. J. Mech. B/Fluids solution, doi:10.1016/j.euromechflu.2021.08.005); (B) one side wall + floor (L-shaped
  corner); (C) two side walls + floor (three interfaces).
- Method: 3D Lamb general solution about the sphere; exact Fourier-space images of every Lamb mode (n, m) across the
  Brinkman floor (Ochoa-Tapia–Whitaker stress jump); sheets of point forces behind the side walls, each carrying its own
  exact floor image (floor Green's function); least-squares collocation on the sphere and on finite wall patches.
- Outputs: normal drag; off-centre sideways force and torque; channel confinement; settling trajectories near the corner.
- Benchmarks: k → 0 (sphere in a rigid U-channel), k → ∞ (Ganatos–Pfeffer–Weinbaum 1980, two parallel walls),
  d1, d2 → ∞ (2021 single-interface solution), z0, d2 → ∞ (single wall, Goldman–Cox–Brenner / Faxén).

## First reading: points to settle
1. The note mixes two geometries: §2 is a two-wall rigid corner with the sphere moving PARALLEL to the floor; §3 and the
   card are the sphere moving NORMAL to the porous floor between two side walls. The paper should be §3 (the card).
2. Walls vs bed — this decides whether the floor treatment is "exact":
   - Walls continue into the bed (channel walls bounding both clear and porous regions): physical (packed-bed or
     hydrogel channel), but no-slip must also be imposed on the wall patches inside the porous region. With the
     floor Green's function the porous-side field is known in closed (Fourier) form, so this only adds collocation
     points on x = −d1, d2 for −z0 − several·√k < z < −z0; Brinkman screening keeps that patch short.
   - Walls end at the floor (thin fences on an unbounded bed): the floor Green's function is then exact everywhere,
     but the bed continues under fluid on both sides of each wall, so the "behind-the-wall" singularities would sit in
     physical fluid; the clean version of this is a sphere between two thin plates standing on a bed — less physical.
   - Recommendation: walls continue into the bed (option 1).
3. The (n, m) Brinkman-floor images for m = 0 (2021) and m = 1 (Hankel form, `papers/skewed-descent-of-a-slip-sphere-
   toward-a-stress-jump-porous/`) already exist in the authors' work. The new pieces are general m (needed once side
   walls break axisymmetry) and, above all, the confinement. The novelty must therefore be stated as the bounded
   geometry, and the text must avoid recycling the skewed-descent paper (self-overlap check in the 2nd draft).
4. Corner regularity: Moffatt (1964) covers two no-slip planes; the junction of a no-slip wall with a stress-jump
   Brinkman interface is not covered by it. A short local analysis (or a numerical check of convergence near the
   junction) is needed — possibly a small creative result in itself.
5. Scope: three stages in one paper is heavy for PoF. Proposal: (A) only as validation, (B) as the d2 → ∞ limit,
   main results for (C). Trajectories need more than the normal mode (lateral translation across the channel and
   rotation, because off-centre the modes couple) — decide whether to include them.
6. Unknown counts: wall patches of size ~8–12 max(d1, d2) with clustered nodes, two walls, symmetry about y = 0 (and
   x = 0 when d1 = d2). Expect a few thousand unknowns; feasible in Python with least squares, but the floor Green's
   function is a 2D Fourier integral per singularity–field pair, so fast evaluation (Hankel form + rotation, or
   tabulation in (ρ, z, z')) is the main computational risk.

## Dimensionless groups (draft)
h = z0/a (gap to floor), d1/a, d2/a (wall distances), α = a/√k, γ = μe/μ, β (stress jump).

## Decisions from the author
(to be filled in)
