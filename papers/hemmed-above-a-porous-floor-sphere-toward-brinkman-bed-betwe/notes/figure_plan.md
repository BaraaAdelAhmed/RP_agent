# Figure plan (2nd draft)

## 1. Inventory (from `rp.py figures`)

Default parameters for every figure unless stated: α = 10, β = 0.5, γ = 1, k_b* = 2, k* = 10, C_tKn = 0.1, C_mKn = 0.05, C_s^b = 1.17, no wall creep.

| Figure | Varies | Holds fixed | Plotted | Claim supported | Weaknesses |
|---|---|---|---|---|---|
| fig:schematic | — | — | geometry | the set-up | Adequate 3D cut-away. Not redesigned. |
| fig:p1 (2 panels) | α = 1–1000, δ | defaults; (a) channel h = 2, (b) bed alone | U*(δ) | P1, permeability sets the near-contact slowdown | None. 5 curves, well separated near the bed. |
| fig:p2 | k_b* = 0.1–10, δ | channel h = 2 | U*(δ) | P2, conductivity | Mechanism (image term) was asserted only at h = 4 and 6. Fixed by the new fig:asymptote. |
| fig:p5p6 (a) | β = −1…1, δ | channel h = 2 | U*(δ) | P5, admissibility bound | β = −1 is the limit of the range; marked in the caption. |
| fig:p5p6 (b) | k* = 0.1–100 | δ = 0.2, 1, 5 | U*(k*) | P6, non-monotonic in k* | None. |
| fig:p3 (2 panels) | h1 = h2 = 1.5–5, δ | defaults | U*(δ) and wall factor | P3, walls speed deposition near the bed | None. |
| fig:p4 (2 panels) | x_c | W = 4, 6; four δ | U*(x_c) | P4, nearly uniform across the channel | None. |
| fig:p7 | C_s^b = 0–2, δ | channel h = 2 | U*(δ) | P7, bed creep cannot arrest | Single panel, but it carries an independent finding. Kept. |
| fig:background (2 panels) | — | W = 4 | streamlines of v^w; v_z^w profiles | creep circulation | None. |
| fig:p8 (2 panels) | C_s^w, δ, x_c | W = 4 | U*_tot | P8, wall creep dominates | None. |
| fig:arrest (2 panels) | x_c, δ, W, C_s^w | — | U_w*, U*_tot | arrest near the walls | Serves as the regime map (sign of U_w* across the channel). |

**Parametric count:** p1, p2, p5p6, p3, p4, p7 and p8 are 7 parametric figures showing how U* responds to α, k_b*, β, k*, W, x_c, C_s^b and C_s^w. That is at least 6, so the requirement is met.

## 2. Gaps and new figures

- **Streamlines / flow field, 4 panels (new, fig:flowfields).**
  - Gas velocity in the symmetry plane y = 0, channel h = 2, δ = 0.2.
  - Panels: (a) α = 1000 without bed creep; (b) α = 10 without creep; (c) α = 10 with creep; (d) k_b* = 0.1 with creep.
  - This isolates the three mechanisms behind P1, P2 and P7 (squeeze flow, seepage and slip into the bed, creep).
  - Computed from the paper's own solution (`code/flowfields.py`, `Channel.C` plus the bed-creep flow).
  - Shared colour scale |v|/|U|, equal aspect, bed and walls marked.
- **Error analysis (new, fig:convergence).**
  - (a) Bed alone: |U*(N) − U*(N_max)| against N at δ = 0.05 and 0.2, log scale, giving the observed rate.
  - (b) Channel: U*(N)/U*(N_max) − 1 at δ = 0.05, 0.2 and 1.
  - Answers referee issue M2 (no convergence shown at the gap where the headline numbers are quoted).
- **Asymptotic vs exact overlay (new, fig:asymptote).**
  - The far-field image term 𝒜R/(4h³) against the exact bed-alone difference, for k_b* = 0.1 and 10.
  - The relative error decays as h⁻³. This corrected the text, which had claimed h⁻².
- **Regime map.** fig:arrest (a) already divides each channel into the descending core (deposition helped) and the rising wall layer (deposition opposed, arrest possible). The crossover gap of the wall factor (fig:p3 b) marks the near-bed regime in which the walls speed deposition. No separate map is added: the two available regime boundaries are already shown, and a new 2D parameter sweep would need about 40 channel solves for little extra content.
- **Comparison with published data.** There is no experimental data for this configuration. Published numerical values (Brenner, Keh & Chen, Faltas et al.) are compared in Table 2, which is the appropriate form for single values.
- **Creative angle.** The interaction term (bed–wall coupling) is already in the text. The reciprocal identity is a second exact check. Both are kept.
- **Schematic.** Already a 3D cut-away with few colours. Kept.

## 3. Budget

There were 10 figures; 3 are added (flowfields, convergence, asymptote), making 13. Nothing is removed, because each existing figure carries a distinct finding or mechanism.
