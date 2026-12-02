# Novelty report — thermophoresis of two aerosol spheres side by side

Date of searches: 2026-12-02. Target venue: Physics of Fluids.

## 1. The idea in one sentence
The thermophoretic translation and rotation of two dissimilar aerosol spheres placed side by side, with the imposed
temperature gradient perpendicular to their line of centres, are computed in the slip-flow regime **including the
thermal-stress slip** (together with temperature jump, thermal creep and frictional slip), by a two-frame multipole
boundary-collocation solution of the coupled Laplace and Stokes problems, for all separations down to near contact.

## 2. Search log
Tool: `rp.py search` (OpenAlex; arXiv returned HTTP 403 and Semantic Scholar HTTP 429 during this session, so both
were unavailable) plus WebSearch. Raw outputs: `notes/search/q1.txt` … `q21.txt`.

| # | Query | Filter |
|---|---|---|
| q1 | thermophoresis of two aerosol spheres | – |
| q2 | thermophoretic interaction between two spherical particles perpendicular to line of centers | – |
| q3 | thermophoresis pair of particles slip flow temperature jump boundary collocation | – |
| q4 | particle interactions in thermophoresis method of reflections | – |
| q5 | thermophoretic motion of two unequal spheres arbitrary orientation | – |
| q6 | thermal stress slip thermophoresis aerosol sphere | – |
| q7 | thermophoresis aerosol particles hydrodynamic interaction multipole | – |
| q8 | thermophoresis two spheres Knudsen slip regime | – |
| q9 | thermophoresis two aerosol spheres thermal stress slip | ≥ 2022 |
| q10 | thermophoretic interaction two particles boundary collocation | ≥ 2020 |
| q11 | Saad Faltas thermophoresis two spheres | – |
| q12 | thermophoresis of a pair of spherical particles normal to their line of centres | – |
| q13 | thermophoresis of two spherical particles side by side | – |
| q14 | interaction of two aerosol particles in a temperature gradient | – |
| q15 | two interacting spheres thermophoresis exact solution bispherical coordinates | – |
| q16 | thermophoretic velocity of aerosol doublet agglomerate | – |
| q17 | thermal stress slip interaction between two particles | – |
| q18 | thermophoresis thermal stress slip particle interaction boundary effect | ≥ 2015 |
| q19 | photophoresis of two interacting aerosol spheres | – |
| q20 | thermophoretic interactions of aerosol particles with constant temperatures | – |
| q21 | thermophoresis of a sphere in a Brinkman or micropolar fluid two spheres | ≥ 2020 |
| W1–W4 | WebSearch: abstracts of Keh & Chen (1995, 1996); recent two-sphere work with thermal-stress slip (Keh group, Sone-type models) | – |

Not searched: Google Scholar and Web of Science (no access); full texts of Keh & Chen (1995, 1996) are paywalled,
so their content was judged from abstracts, abstract excerpts and later papers that cite them.

## 3. Closest prior work

| Citation | What it does | Difference from this idea |
|---|---|---|
| Keh & Chen 1996, J. Aerosol Sci. 27 (`keh1996thermophoresis`) | Boundary collocation for an **arbitrary 3-D array of N spheres** in thermophoresis; the spheres may differ in radius, conductivity and surface properties, and may be free or rod-linked. Slip model: temperature jump, thermal creep, frictional slip. | **Covers the side-by-side geometry and method.** No thermal-stress slip; the side-by-side, dissimilar-pair parametric study (rotation, near-contact behaviour) is at most one case among many. **This is the main overlap.** |
| Keh & Chen 1995, Chem. Eng. Sci. 50 (`keh1995particle`) | Method of reflections for two spheres at arbitrary orientation, accurate to O(r₁₂⁻⁷); different radii, conductivities, surface properties. | Far-field only (fails near contact); no thermal-stress slip. |
| Chen & Keh 1995, J. Aerosol Sci. 26 (`chen1995axisymmetric`) | Exact bispherical-coordinate solution, two spheres moving **along** their line of centres. | Axisymmetric case only; no thermal-stress slip. |
| Chen & Keh 1996, Aerosol Sci. Technol. 25 (`chen1996axisymmetric`) | Collocation for chains of N spheres along the gradient. | Axisymmetric; no thermal-stress slip. |
| Chen 2002, J. Aerosol Sci. (`chen2002thermophoretic`) | Thermophoretic interactions of particles held at constant temperatures. | Different thermal boundary condition; no thermal-stress slip. |
| Chang & Keh 2012, J. Aerosol Sci. 50 (`chang2012effects`) | Thermal-stress slip in thermophoresis and photophoresis of a **single** sphere. | Single particle, no interaction. |
| Li & Keh 2017, Aerosol Sci. Technol. (`li2017thermophoresis`) | Thermal-stress slip for a sphere in a concentric cavity. | Particle–wall, concentric (1-D in r) geometry. |
| Chen & Keh 2026, Surfaces 9 (`chen2026thermophoresis`) | Thermal-stress slip in **suspensions** of identical spheres using a unit-cell model. | Cell model (mean-field), identical particles; no exact two-body interaction. |
| Li et al. 2010, Aerosol Sci. Technol. (`li2010thermophoresis`) | Single-particle thermophoresis with thermal-stress slip. | Single particle. |
| Saad 2016, Fluid Dyn. Res. 48 (`saad2015interactions`) | Two **slip** spheres moving side by side, collocation (purely hydrodynamic). | No thermal problem: the hydrodynamic template of this work. |
| Onishi 1984, JFM (`onishi1984axisymmetric`) | Kinetic-theory thermal-creep flow around two unequal spheres. | Axisymmetric, kinetic theory, not free-particle thermophoresis. |

Background references also added: Brock 1962, Talbot et al. 1980, Sone 1972, Young 2011.

## 4. Verdict
**Partially novel — confidence: medium.**

- **Overlap.** The geometry (two dissimilar spheres, gradient ⟂ line of centres), the unknowns (U_i, Ω_i) and the
  method (multipole boundary collocation) are covered in principle by Keh & Chen (1996), with the 1990s slip model
  (jump + creep + frictional slip). With C_h = 0 the draft problem reproduces a special case of that work. A paper
  framed as "first collocation solution for side-by-side thermophoresis" would be rejected.
- **What is new (no prior work found).** Every two-particle thermophoresis analysis found leaves out the
  thermal-stress slip. Thermal-stress slip with interaction has been treated only for a single sphere, a sphere in a
  concentric cavity, or a cell model. The exact two-body side-by-side problem with C_h appears not to have been
  solved. This is plausible physically, because the C_h term depends on the **second** derivative of the gas
  temperature at the surface (∂_r of the tangential gradient). That quantity is sensitive to the near-field dipole
  of the neighbour, so the neighbour's effect on the C_h contribution should differ from its effect on thermal creep
  (to be confirmed by the computation).
- **Why medium, not high.** The full texts of Keh & Chen (1995, 1996) could not be read. arXiv and Semantic Scholar
  were unavailable. A recent conference or regional-journal paper by the Keh or Saad groups could have been missed.
  The author should check Google Scholar for "thermal stress slip" + "two spheres" before submission.

## 5. Strong point
**First exact two-body solution of thermophoretic interaction with thermal-stress slip.** It shows how the
thermal-stress slip changes the interaction-induced translation and rotation of two dissimilar aerosol spheres side
by side. The result is accurate from far apart to near contact and is reduced to closed-form far-field laws.

Contribution bullets (end of the Introduction):
1. A two-frame multipole collocation solution of the coupled temperature and Stokes problems for two dissimilar
   spheres side by side, with temperature jump, thermal creep, frictional slip **and thermal-stress slip**. It reduces
   exactly to Keh & Chen's model when C_h = 0 (validation) and to Saad (2016) when the thermal driving is removed.
2. Closed-form far-field expressions for U_i and Ω_i to O(d⁻³)–O(d⁻⁴), including the C_h contribution, checked
   against the collocation results. They give designers a formula instead of a table.
3. A complete parametric map of U_i/U_i⁰ and Ω_i over separation, size ratio, conductivity ratios, Knudsen number
   and the slip/jump coefficients, identifying where the thermal-stress slip reverses or amplifies the interaction.
   Physical consequences for aggregation of thermophoretically migrating particles are also discussed
   (e.g., whether a dissimilar pair drifts relative to itself).
4. Optional, if the author agrees: the rigidly connected doublet (agglomerate primary pair), whose mobility follows
   from the same solution with a different closure.

## 6. Reviewer risks and answers
1. **"Incremental over Keh & Chen (1996)."** Answer: state the overlap openly. Reproduce their C_h = 0 values as
   validation. Make the thermal-stress-slip interaction and the far-field closed forms the headline, with
   quantitative evidence that C_h changes the interaction (not only the single-particle velocity).
2. **Consistency of the slip model.** The thermal-stress slip is formally O(Kn²) while other O(Kn²) terms are
   dropped (see Young 2011). Answer: adopt the established formulation of Chang & Keh (2012) and Sone (1972), state
   the Kn range (≲ 0.1–0.3), and show the C_h effect against Kn so readers see where it matters.
3. **Collocation convergence near contact.** Answer: convergence tables against the number of collocation points,
   down to gap/a ≈ 0.01–0.05, with an error estimate.
4. **Novelty uncertainty.** Answer: the search log above; the author's own Scholar check.
5. **Physics of Fluids scope.** Answer: emphasise the mechanism (how the neighbour's temperature disturbance enters
   through the second-derivative stress slip) and the closed forms, not only tables.

## 7. If a stronger pivot is wanted
- **P1 (recommended, small extra effort):** the above, plus the rigid-doublet case and the far-field analytical laws.
- **P2:** two-particle **photophoresis** side by side, where internal heat generation in one or both spheres
  changes the temperature field. No two-sphere photophoresis analysis was found (q19), but this changes the thermal
  problem.
- **P3:** thermophoresis of a pair with one particle held at constant temperature (heated/cooled particle beside a
  free one). Partly covered by Chen (2002) without C_h.
- 2026-12-02: author approved the novelty assessment and asked to include the rigid-doublet case (contribution 4 is now firm).
