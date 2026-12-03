# Key findings (Pass 4)

## Main points of Secs. 4–5, in reading order

1. Near a bare wall every parameter changes U/U0 by less than about 0.35 at a/b = 0.9; near the coated wall the
   particle conductivity, the particle slip/jump and the wall creep each change it by 0.7–1.1 and can reverse it
   (Sec. 4, Table 7).
2. The coating acts in opposite directions on poorly and highly conducting particles (Figs. 2, 3, 6, 7, 9, 10).
3. A thin coating is an added temperature jump d*/kc*; the effect saturates at d ≈ a (Figs. 6, 7, 15; Eq. Phi_thin).
4. Most of the slowing of a conducting particle comes from creep along the coating, not from the thermal force
   (Fig. 17); the fields show why (Figs. 18–20).
5. The velocity can change sign and the particle stops at a stable gap; the stop is inside the slip-flow range only for
   small Knudsen numbers (Table 8 with gap/ℓ).

## Findings in blue (`\finding{}`)

### F1. Thermally neutral particle: the crossover is exactly at k*(1 − Ct*) = 1 (Sec. 4.1)
- Statement: coated and uncoated walls give the same U/U0 at every separation when k*(1 − Ct*) = 1; the coating
  accelerates particles below this value and slows those above it.
- Evidence: computed crossover at a/b = 0.5, 0.8, 0.9, 0.99 and without creep: k* = 1.2500 (`\valKsCross`), equal to
  1/(1 − 0.2) (`\valKsNeutral`). Coated (d/a = 1 and 10, kc* = 0.1 and 0.01, σ up to 2) and uncoated walls agree to
  1e-14 for Ct* = 0.02, 0.1, 0.2, 0.3 at a/b = 0.7 and 0.95.
- Not an artefact: it follows analytically. R1 = (1 − k* + k*Ct*)/(2 + k* + 2k*Ct*) = 0 (Eq. iso_R1), so the particle
  does not disturb the uniform gradient, which satisfies every wall condition; there is then no temperature
  disturbance at the wall and no wall creep. Test `test_thermally_neutral_particle` checks it.
- Reference: Batchelor & O'Brien (1977), Proc. R. Soc. A 355, 433 (DOI 10.1098/rspa.1977.0100). Standard treatment of
  conduction through a medium containing spheres of a different conductivity: a sphere of matched conductivity does
  not disturb the field, and a more conducting one concentrates the flux. Confirmed with `addref` (Crossref record).

### F2. Thin coating = series (Kapitza-type) thermal resistance (Sec. 4.3)
- Statement: only Ctw* + d*/kc* matters for a thin coating, so a thin fouling layer is indistinguishable from a larger
  temperature jump at a bare wall.
- Evidence: Eq. (Phi_thin); Fig. 15(b) curves equal the uncoated curves with Ctw* + 0.1; computed difference
  `\valThinDiff` (checks.py), and test `test_thin_coating_is_added_jump`.
- Reference: Swartz & Pohl (1989), Rev. Mod. Phys. 61, 605 (DOI 10.1103/RevModPhys.61.605). The standard review of
  thermal boundary (Kapitza) resistance, which is a temperature discontinuity proportional to the heat flux, the same
  form as the jump condition. Confirmed with `addref`.

### F3. Saturation of the coating effect at d ≈ b ≈ a (Sec. 4.2)
- Statement: the disturbance reaches the wall through wavenumbers τ ~ 1/b, so tanh(τd*) → 1 once d ≳ b, and the
  coating acts as semi-infinite (limit iii).
- Evidence: Eq. (Phi), Figs. 6–7 (curves flat beyond d/a = 1; |U(d=10) − U(d=1)| ≤ `\valDSat`).
- Reference: none found that states this for phoretic problems; `\TODO{supporting reference needed}` is left in the
  text.

### F4. Arrest = hovering on the wall's own phoretic counter-flow (Sec. 5.3)
- Statement: creep along the coating, driven by the particle's temperature disturbance, pumps gas against the
  particle and balances the thermophoretic drive at a stable height.
- Evidence: Figs. 19(b), 20(b) (axial stagnation point `\valStagCoat`a and `\valStagKsHundred`a above the coating);
  Table 8 (U changes from positive to negative as a/b increases, so the position is stable); the arrest disappears
  without creep (Fig. 17, σ = 0 curves stay positive).
- Reference: Uspal, Popescu, Dietrich & Tasinkevych (2015), Soft Matter 11, 434 (DOI 10.1039/C4SM02317J). It shows
  that wall-induced phoretic flows hold self-phoretic (active) particles at a stable hovering height above a planar
  wall; here the analogous balance arises for a passive particle in an imposed gradient. Confirmed with `addref`.
