# The 5 strongest points (2nd draft), ranked

1. **The wall screens the hydrodynamic coupling of the pair.** Between the unbounded fluid and a1/z0 = 0.9 the coupling
   coefficient −H12 of two identical spheres at (a1+a2)/d12 = 0.8 falls by 23 % (from 1.050 to 0.811), and by 35 % for
   a2/a1 = 2, while the self-resistance H11 rises tenfold.
   *Evidence:* Fig. velratio, Tables H_equal and H_unequal (two independent codes, reciprocity to 5e-7); the far-field
   theory Eq. (pf_F1) shows the mechanism, the wall image of each Stokeslet opposing the direct interaction.
   *New:* Elasmi et al. (2003) proposed the screening for no-slip spheres but did not quantify it; Lai & Keh (2026)
   have no wall; Chen & Keh (2025) have one sphere.
   *Why it matters:* pair and chain mobilities near walls (sedimentation onto surfaces, colloidal deposition) cannot be
   obtained by adding unbounded pair interactions to single-sphere wall corrections.

2. **Which surfaces slip decides the form of the near-contact resistance:** 1/δ when sphere and wall are both no-slip,
   1/(4δ) when exactly one slips, and only ln(1/δ) when both slip.
   *Evidence:* Fig. contact (a, b) with lubrication asymptotes, Table nearcontact (within 1.4 %), regime map Fig.
   contact(c) in the plane (ℓw/δ, ℓs/δ).
   *New:* Vinogradova (1995) and Hocking (1973) give the film and single-sphere limits; here the three regimes are
   resolved by a full solution for a sphere in a pair, and mapped.
   *Why:* a slipping particle can reach a slipping wall in finite time under a finite force; no-slip on either surface
   prevents contact.

3. **Extensional stresses of the plug flow add (1/3) ln(a1/δ)** to the scaled drag when both surfaces slip, a term the
   Reynolds equation with slip omits, so that it underestimates the logarithmic growth by up to a factor of 3.
   *Evidence:* Eq. (lub_extensional), Table nearcontact (within 2 %), bubble-pair data of Lai & Keh (0.494 vs 0.5).
   *New:* not found in the slip-lubrication literature for a sphere and a wall; analogous to the mobile-interface drop
   result of Davis, Schonberg & Rallison (1989).
   *Why:* the standard slip-lubrication model fails exactly in the regime (superhydrophobic wall, hydrophobic or
   gas-like particle) where slip matters most.

4. **A closed-form wall field in which the wall slip enters only through σ(k) = 2βw/(βw + 2ηk)**, giving six-figure
   drag for any number of coaxial slip spheres down to gaps of 10⁻³ radii, confirmed by two independent codes and by
   the exact or limiting results of Brenner, Cox & Brenner, Lai & Keh and the free-surface equivalence.
   *Evidence:* Eqs. (XY), (sigma); Tables convergence, brenner, laikeh, freesurface.
   *New:* Chen & Keh (2025) used Hankel transforms for one slip sphere; here the spectral functions are explicit for
   a chain, so that only the particle conditions need collocation.

5. **Wall slip acts only when the slip length is comparable with the gap, and near the wall the outer sphere carries
   the sensitivity:** half of the wall-slip effect is reached when ηw/βw ≈ δ; near the wall the drag on sphere 1 hardly
   depends on its neighbour, whereas the drag on sphere 2 passes through a maximum with spacing only if sphere 2 is
   not much larger (a2/a1 ≤ 1.25; gone by 1.5) (at a1/z0 = 0.5).
   *Evidence:* Figs. wallslip_equal, spacing_equal, spacing_unequal, sizeratio.
   *Why:* sets which particle in a pair is sensitive to surface treatment and spacing.
