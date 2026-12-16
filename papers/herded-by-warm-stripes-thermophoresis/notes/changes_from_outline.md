# Changes from the approved outline and novelty report

These changes came from the computations. Each one has a reason.

1. Method. The outline planned a Lamb solution with Hankel transforms for the flow. The paper instead uses the Lorentz reciprocal theorem with three auxiliary resistance problems (normal translation, parallel translation, rotation of a Navier-slip sphere). These are solved by Blake-image ring sources. The reason is that the creep and thermal slip have azimuthal orders 0 and 1 only, so three resistance solutions computed once for each height and Knudsen number give the mobility functions for any phase, heater period and conductivity without re-solving the flow. The Hankel solver from the coated-wall project is the independent check (Fig. V1a, agreement to 6e-7).

2. Brock factor with thermal stress slip. With C_h = 3 the Brock factor F is 0.22 for PSL, 0.006 for silica and slightly negative for alumina and other conductors at radii of 1 to 5 um. Silica therefore has almost no thermophoresis. Its trap sits at kh = 1 - F/beta = 0.99, set by the creep alone. The trap heights in `novelty_report.md`, computed with the older Brock factor, are superseded by Table 1 and Fig. P5.

3. Default material. Figures A/T1 and the design particle use PSL instead of silica, because silica (F of about 0) shows the creep but hardly any thermophoresis.

4. Figure changes.
   - P1 and P2 are plotted against kh, where the point-particle curve is a single line for all sizes.
   - P4 shows a family in the wall-to-particle creep ratio beta instead of Kn, because the Kn curves overlapped.
   - P7 shows a kappa family, because G_c changes by only 2.4 % between Kn = 0.01 and 0.1, and it gains a second panel with the levitation limit.
   - D1(b) shows both the fraction landing on the hot halves and the fraction held aloft.

5. New result: hot-line levitation. Above the hot lines a finite particle has a second equilibrium, f_z/m = G. It is a stable node whenever f_z/m decreases with height, and it holds particles heavier than G_c, up to the levitation limit G_l (2.38 against G_c = 0.58 for the design PSL particle). A point particle cannot have this equilibrium, because there it is a saddle. The levitation limit of PSL is reached at the smallest admitted gap (0.03a), so it depends on where the slip-flow model is cut off. The text says so.

6. The focus is attracting for all four materials and all sizes computed. The reason is that the point trap sits exactly at the maximum of f_z, so the hindered settling (m increasing with height) sets the sign. The outline left open whether the focus attracts or repels.

7. Conductivity sorting. Particles with F > 0 land only on the cold stripes, and alumina (F < 0 with thermal stress slip) lands mostly on the hot stripes. This depends on C_h, which is uncertain; Results 5.3 states this.
