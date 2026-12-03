# Changes made while rebuilding (co-author PDF -> structure of main.tex)

## Mathematics of the structure file replaced by the PDF's (the structure file was a template)
1. Slip condition: main.tex had `q_θ + U sinθ = λ τ` with slip coefficient λ; replaced by the PDF's
   `v_θ = -U sinθ + τ/β` (slip coefficient 1/β, stickiness β), Eq. (5).
2. Stream function: main.tex used `q_ρ = -(1/ρ)∂ψ/∂z, q_z = (1/ρ)∂ψ/∂ρ`; replaced by the PDF's sign convention,
   Eq. (3). Checked: ψ = -Uρ²/2 gives v_z = U in both coordinate systems, and App. A follows from it.
3. Expansion `C_n r^{3-n} + D_n r^{1-n}` (main.tex) -> `B_jn r^{1-n} + D_jn r^{3-n}` (PDF); the force is
   F = 4πηD_{i2} (main.tex had an undetermined constant K).
4. main.tex described re-expansion by an addition theorem and a Bessel-Legendre relation. The PDF evaluates the
   fields of other spheres directly at the collocation points and rotates them (Eq. 13); the wall field is a closed-form
   linear function of the particle coefficients (Eqs. 14-17). The incorrect description was removed.
5. Wall field `[E + F z] e^{-k(z+z0)}` -> `[X + Y k(z+z0)] e^{-k(z+z0)}` with closed-form X, Y.
6. Collocation points: main.tex used θ_m = (m-1)π/(M-1) (includes the poles, where the equations are singular); the
   PDF's two quarter-circles avoiding poles and equator are used.
7. Convergence indicator: replaced by the PDF's criterion (relative change < 2e-6, ΔM = 10/30).
8. The three "template" validation tables of main.tex were replaced by the PDF's Tables 1-5 and a summary table
   whose entries are the PDF's stated outcomes.

## Corrections to the text
9. Reynolds number in air (main.tex): with ρ_f = 1.2 kg/m³ and η = 1.8e-5 Pa s, a = U·s = 10 µm(/s) gives
   Re ≈ 7e-6, not 1e-2 (the structure file kept the density of water).
10. Point-force theory (PDF §4.1): "a Stokeslet of strength equal to its drag" -> "equal and opposite to its drag";
    the formulas use F_j = +6πηa_j f_j U_j, the force on the fluid, so the wording now matches the signs.
11. Fig. 1 schematic (TikZ of main.tex): λ_i -> β_i, β_w; O_i, U_i, a_i, d_2i -> O_j, U_j, a_j, d_2j (PDF notation);
    panel (b) for two spheres added as in the PDF; "plate" label removed.

## Checked and consistent (no change)
- Isolated slip sphere: D_2 = -(3/2)aUf from App. A, F = 4πηD_2 recovers the Basset drag.
- Hankel representation (Eq. 11) at n = 2 reproduces ρ²/(2r³).
- Lubrication flux g(h) re-derived from the profile (App. E); f* = 1 for no slip; Table 8 theory column reproduced
  from Eq. (20)/f (e.g. 0.8889 = (2/3)/(3/4)).
- Text numbers vs tables: -H12 1.050 -> 0.811 (Table 6), H22 1.891, H11 10.94, U2/U1 = 0.61 -> 0.43, H12 a2/a1 = 0.85
  and H21 a1/a2 = 0.43 (Table 9), reciprocity of Table 9 (0.02944·2 = 0.05888 vs 0.05889).

## Open items for the authors
- References without a database record (\TODO in the text): Stokes 1851, Lorentz 1907, Wakiya 1960,
  Ladyzhenskaya 1969, Chen & Keh 1992 (J. Chin. Inst. Chem. Engrs). Add them to references.bib by hand.
- Yao et al. appears as 2018 in the .bib (Crossref online date); the PDF says 2019 (print). Choose one.
