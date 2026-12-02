# The 5 strongest points (2nd draft), ranked

1. **Insulating spheres do not interact — exactly.** Perfectly insulating spheres (k* = 0) with common reduced
   coefficients migrate at the isolated velocity (C_s + C_m*C_h)/(1 + 2C_m*) · νE∞/T0 and do not rotate, for any
   separation, number and arrangement (any sizes when C_m = 0).
   - Evidence: proof in Appendix E (Eqs. psiins–Uins2); computed U − U^(0) = O(1e-10) to s = 0.99 (C_m* = 0.3, C_h = 3);
     Figs. cm(b,c), ct(b), ch(b) identically zero for k* = 0.
   - New vs prior work: Morrison (1970) and Reed & Morrison (1976) proved non-interaction for electrophoresis with
     thin double layers (no slip terms); no thermophoretic counterpart with temperature jump, frictional slip and
     thermal-stress slip has been reported (Keh & Chen 1995, 1996 computed interactions for k* > 0).
   - Why it matters: an exact benchmark for any thermophoretic multiparticle code; explains why poor conductors
     barely interact (residue σ + 1/2 in Eq. farfield) and implies that clouds of insulating particles migrate
     without thermophoretic aggregation.

2. **Thermal-stress slip changes two-body thermophoresis near contact and for dissimilar pairs, not in the far
   field.** For identical conducting spheres the near-contact slowing grows from 7.2 % to 8.4 % (k* = 10) and
   7.5 % to 11 % (k* = 30) at s = 0.95; a conducting particle next to a poor conductor migrates towards the hot side
   and reverses at a lower C_h/C_s than alone (2.13 vs 2.37 for k2* = 100); the line of centres turns 56 % faster.
   - Evidence: Figs. identical, contrast, ch(c), slip (mechanism: stress slip falls by 80 % on the gap side
     against 50 % for creep), map(b).
   - New: all previous two-body analyses (Keh & Chen 1995, 1996; Chen & Keh 1995) omit C_h; the cell model of
     Chen & Keh (2026) cannot resolve the near field and finds C_h-independence.
   - Matters: aggregation and relative motion of dissimilar aerosol pairs (soot–salt, droplet–metal).

3. **Closed-form far-field law with an O(d^-6) error.** U_i = U_i^(0)[1 − σ_j(a_j/d)³] − ½U_j^(0)(a_j/d)³; the
   normalized interaction of identical spheres is purely thermal, independent of C_s, C_m, C_h; rotation ∝ d^-7.
   - Evidence: Eq. farfield, Appendix D; Fig. farfield (error ∝ d^-6 over four decades; local exponent −7.02).
   - New: the reflection results of Keh & Chen (1995) are series without C_h and without this closed form.
   - Matters: replaces computation for d ≳ 3a; gives modellers an explicit law.

4. **An accurate, validated two-frame least-squares collocation method.** Exact bispherical solution reproduced to
   1e-8; Jeffrey & Onishi resistance to 4 digits down to a gap of 0.002a (point collocation of Saad 2016 drifts by
   7 % at s = 0.99); exponential convergence (rates 0.46, 0.18, 0.086 per term at s = 0.9, 0.99, 0.999); symmetric,
   negative-definite resistance matrix (Lorentz reciprocity, positive dissipation).
   - Evidence: Tables validation, convergence, convergence2; Fig. convergence; notes/checks/check3–4.
   - Matters: makes the near-contact claims trustworthy.

5. **Surface-coefficient maps and the rigid doublet.** Frictional slip amplifies the thermal-stress slip through
   C_m*C_h (reversal of k* = 10 spheres at C_m* = 0.10 for C_h/C_s = 2.56, 0.26 for C_h/C_s = 1); a temperature jump
   makes conductors effectively insulating (U from 0.16 to 0.54); a rigid doublet moves 4.7 % slower than the free
   pair and, when dissimilar, rotates up to 65 % faster with C_h, aligning the conducting particle on the hot side
   within 4–400 ms for a 1 µm particle.
   - Evidence: Figs. cm, ct, ch, doublet; regime map (Fig. map a).
   - New: no doublet analysis with thermal-stress slip exists.
