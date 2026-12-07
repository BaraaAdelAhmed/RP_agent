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
4. **Conducting particles: amplification by the matrix and reversal by thermal stress slip.**
   - The prolate/oblate velocity ratio rises from 2.07 at α = 0 to 8.10 at α = 30 (k* = 10).
   - With the convention of Faltas & Ragab (2019), a thermal stress slip Ch* ≈ 0.24 reverses the migration. The value is nearly independent of α (0.236 → 0.238) and of shape; for the sphere it is exactly (1+k*Ct*)/(k*−1−k*Ct*) = 0.25.
   - Evidence: fig05, fig09, faltas2019_compare.py.
5. **Exact crossover of the coupling.** The minimum of U1 is at α = 9.239, the root of α³−6α²−27α−27. It separates the −4α²/15 screening regime from the −72/(5α) Darcy decay, and it moves to α ≈ 4.8 at k* = 1 and 3.3 at k* = 10.
   - Evidence: eq:U1hook, fig10a.

Demoted after reading Faltas & Ragab (2019), Eur. Phys. J. Plus 134:475, which the author supplied:
- The force formula F = μ̃α²(UV_p + 4π lim rψ/sin²θ) is their eq. (31), after Lawrence & Weinbaum.
- The free drag −6πμ̃U(1+α+α²/9) is in their eq. (41).
- The Darcy scalings 1/α and 1/(C̃m α²) are their eq. (37).
- These are now credited to them and are no longer claimed as new. The physical explanation of the exponent change stays as our contribution.
