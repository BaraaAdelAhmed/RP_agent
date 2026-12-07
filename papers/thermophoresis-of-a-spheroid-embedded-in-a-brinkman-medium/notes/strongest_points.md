# The 5 strongest points (ranked)

1. **Brinkman screening breaks the shape invariance of thermophoresis, through an exact added-mass law.**
   The velocity of an insulating particle driven by creep is U* = 1 − α²M/R for any shape (M added mass, R Brinkman resistance).
   - Evidence: eq:addedmass; collocation agrees to 1.6e-7 (\valAddedMassDev); fig04.
   - New because: Morrison (1970) gave the invariance in an unscreened fluid; Mohan & Brenner (2006) and Senchenko & Keh (2007) treat clear fluids; Faltas et al. treat spheres only.
   - Why it matters: it names the mechanism (the added mass sets the shape dependence) and gives the velocity of any shape from two potential-flow and Stokes–Brinkman quantities.
2. **Closed-form shape coefficients with proven third-order accuracy.**
   U1 = −36α²(2α+3)/[5(α²+9α+9)²], with asymptotes −4α²/15 and −72/(5α) and a minimum of −0.419 at α = 9.239 (root of α³−6α²−27α−27). A benchmark table is given.
   - Evidence: eq:U1hook, tab:coefficients, fig02 (c3 identical on both branches), fig10.
   - New: there is no prior second-order thermophoresis result for a deformed particle in a porous medium.
   - Why it matters: it is a design formula, accurate to 1% for 0.8 ≤ χ ≤ 1.25 at α ≤ 2.
3. **Size of the effect, realistic and asymptotic.**
   - In filters (α ≤ 1) the coupling changes the velocity by at most about 7% (χ = 1.6) and raises the conducting shape coefficient by < 10%.
   - In matrices finer than the particle (α = 30) the prolate and oblate particles move at 1.83 and 0.56 times the sphere; at equal volume, 1.41 and 0.72. The effect is mostly one of shape, not size.
   - Evidence: fig04, fig05, fig10, draft2_checks.json.
4. **Free-particle Brinkman drag and a shape-free force formula.**
   F = α²(UV_p + 4πD) for any body. A free sphere has drag 6π(1 + α + α²/9), smaller than the fixed-sphere value of Neale et al. (1973) by the Darcy force on the particle volume.
   - Evidence: eq:app-F3, eq:app-drag, notes/checks/sphere_drag.py.
   - Why it matters: the force balance in phoretic problems in Brinkman media must use the moving-particle resistance.
5. **Darcy-limit scaling and conductivity selectivity.**
   - With frictional slip the velocity decays as α⁻² instead of α⁻¹ (eq:Darcy).
   - Conducting particles are the most shape-selective in relative terms: the prolate/oblate ratio rises from 1.09 to 2.07 at α = 0.5 as k* goes from 0.01 to 1000.
   - Evidence: eq:Darcy, fig06.
