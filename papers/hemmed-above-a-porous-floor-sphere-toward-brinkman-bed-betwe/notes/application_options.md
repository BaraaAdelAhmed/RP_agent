# Application and reconfiguration options (2026-12-09)

Author's request: the configuration should have an excellent application; reconfigure if needed.

## Option 1 (recommended): particle settling onto a packed bed inside a narrow vertical slot (fracture)
- Physical picture: a vertical slot of width W = d1 + d2 (hydraulic fracture, rock fracture, or a Hele-Shaw settling
  cell) whose bottom holds a packed bed of settled particles (proppant pack, sediment, fines). A particle settles under
  gravity toward the bed, off the mid-plane (d1 ≠ d2). The bed fills the slot, so the walls CONTINUE into the bed
  (reverses the earlier "stop at the floor" choice); the Brinkman bed has no-slip on the walls.
- Why it is a strong application: settling of proppant in fractures is modelled with an empirical "wall factor"
  (retardation by the fracture walls) that ignores the bed; the last stage of settling, onto the bed, decides where
  particles land and how the pack grows. The paper would give the combined wall + bed correction and the drift
  toward a wall during the final approach.
- Ochoa-Tapia–Whitaker stress jump was derived for exactly this kind of fluid / packed-bed interface.
- Realistic numbers: proppant d ≈ 0.2–0.8 mm, slot W ≈ 1–5 mm → a/d_wall ≈ 0.1–0.5 (finite-size regime where
  reflections fail). Packed bed of the same spheres, ε ≈ 0.4, Kozeny–Carman √k ≈ 0.03 d → α = a/√k ≈ 15–20.
  Creeping flow needs a viscous carrier (gel fracturing fluids, μ ≳ 0.05 Pa s: Re ≈ 10⁻² for 0.4 mm sand) or fine
  particles (fines, d ≈ 10–50 μm, in water) — state this limit honestly; slickwater sand is NOT Stokesian.
- Method impact: collocation on the walls also a few √k deep inside the bed; wall singularities also behind the
  bed-part of the walls (point force in the porous half-space with its interface image — same Fourier derivation).
- Motions: settling along z (author's choice) PLUS translation across the slot (x) and rotation about y. These share
  the same symmetry class about y = 0, so they use the SAME collocation matrix with two extra right-hand sides —
  almost no extra cost — and give the free-settling (force- and torque-free) trajectory: lateral drift, rotation,
  landing position, settling-velocity retardation.

## Option 2: microchannel with a porous membrane or hydrogel floor (organ-on-chip, membrane filtration)
- Walls are channel walls bonded on the membrane: they stop at the floor, and the bed top under them is sealed
  (no-slip), not a fluid interface — needs collocation on the sealed strips of the interface.
- Weaknesses: real membranes are thin (semi-infinite bed poor); hydrogels have tiny k (α ≫ 100, porous effect only at
  contact); cells are deformable.

## Option 3: thin plates (fences/fins) standing on an unbounded bed (current choice)
- Mathematically clean, but hard to name a convincing application.
