# Key findings (1st draft)

Each `\finding{}` in the paper is listed below with:

- its evidence (figure and data file);
- an artefact check, where the macro value was recomputed from the CSV behind the figure (all in `figure_src/data/`);
- the reference it is compared with.

All values are from the build recorded for this draft. Defaults: α = 10, β = 0.5, γ = 1, k_b* = 2, k* = 10, C_tKn = 0.1, C_mKn = 0.05, C_s^b = 1.17, h1 = h2 = 2.

| # | Where | Statement | Evidence | Artefact check | Compared with |
|---|-------|-----------|----------|----------------|---------------|
| 1 | Sec. 4.2, P1 | Near contact (δ = 0.05, channel), U* = 0.310 for α = 1000, 0.649 for α = 10 and 0.987 for α = 1. | fig:p1 (a); `p1_permeability__a.csv` | Row δ = 0.05: 0.31029, 0.64886, 0.98680 ✓ | Goren (1979): finite resistance of a permeable wall at contact |
| 2 | Sec. 4.2, P2 | U* = 0.376 for k_b* = 0.1 against 0.817 for k_b* = 10 at δ = 0.05. | fig:p2; `p2_bed_conductivity__a.csv` | 0.37633, 0.81699 ✓. Image factor 𝒜R/(4h³) agrees with the computed difference at h = 4 and 6, with error ~h⁻² | Chen (1999): reflections for a sphere normal to an impermeable plane (extended here to a conducting, permeable bed) |
| 3 | Sec. 4.2, P5 | U* is strong as β → −√γ: 0.989 at β = −0.5 and 1.717 at β = −1. | fig:p5p6 (a); `p5_stress_jump__a.csv` | 0.98865, 1.71692 ✓. β = −1 unchanged under 3648-node quadrature (`notes/checks/check_beta_marginal.py`); continuous from β = −0.9, −0.99, −0.999 | Faltas et al. (2021) sign convention; long-wave friction α(√γ + β) derived in `check_images.py` |
| 4 | Sec. 4.2, P5 | Fitted β must satisfy β > −√γ before use in confined geometries. | App. A (toroidal denominator); `check_regular.py` scan: no zero for β > −√γ | Derived analytically, scan confirms | Ochoa-Tapia & Whitaker (1995b); Valdés-Parada et al. (2007): fitted β of order one and of either sign |
| 5 | Sec. 4.3, P3 | Close to the bed the order reverses: U* = 0.665 for h1 = h2 = 1.5 against 0.616 without walls at δ = 0.05. | fig:p3; `p3_channel_width__a.csv` | 0.66521, 0.61648 ✓ | Keh & Chen (2003): isothermal walls steepen the gradient |
| 6 | Sec. 4.3, P3 | Isothermal walls screen bed creep: C_s^b U_b* goes from −0.109 (no walls) to −0.070 (h = 1.5). | fig:p3, split; `record_results.py` output | Macros valPthreeCreepNone/Narrow from the recorded split | Keh & Chen (2003) |
| 7 | Sec. 5.1, P7 | Bed creep would arrest deposition at δ = 0.05 only for C_s^b = 9.2, so it slows deposition but cannot arrest it. | fig:p7; `p7_bed_creep__a.csv` | 0.74287 / ((0.74287 − 0.64886)/1.17) = 9.25 ✓ | Talbot et al. (1980): C_s ≈ 1.17 |
| 8 | Sec. 5.2, P8 | Wall creep with C_s^w = 1.17 raises U*_tot to 2.45 on the axis of W = 4 far from the bed; U_w* = 1.26 per unit C_s^w. | fig:p8 (a); `p8_wall_creep__a.csv` | δ = 10: 2.44703; (2.44703 − 0.96856)/1.17 = 1.264 ✓; δ = 0.05: (1.32505 − 0.64886)/1.17 = 0.578 ✓ | Talbot et al. (1980) coefficient; Sharipov (1999) and Sone (2007) for the creep circulation |
| 9 | Sec. 5.3, arrest | Arrest near the walls of W = 6 needs C_s^w ≥ 1.61 at δ = 3 and 3.22 at δ = 1; at δ = 0.2 the share is positive across the whole channel. | fig:arrest; `arrest_map__a.csv` | The share changes sign in the W = 6 columns for δ = 1 and 3 (negative at x_c/(W/2) = −0.6) and stays positive at δ = 0.2 ✓ | Talbot et al. (1980) |

Supporting (not marked as findings):

- The interaction term (+0.053 at δ = 0.2, −0.001 at δ = 3) shows that additive corrections fail near the bed. Compared with the method of reflections (Happel & Brenner).
- ℓ-sensitivity: U_w* changes by at most 3.6 % for ℓ = 0.05–0.2. The change is 3.6 % at δ = 0.2, 0.8 % at δ = 1 and 0.01 % at δ = 3 (`ell_sensitivity.json`).
