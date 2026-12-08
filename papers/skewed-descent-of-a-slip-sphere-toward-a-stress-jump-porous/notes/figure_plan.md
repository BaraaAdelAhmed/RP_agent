# Figure plan (2nd draft, Stage 4)

## Inventory

| Fig. | Varies | Fixed | Plotted | Claim | Weakness → action |
|---|---|---|---|---|---|
| 1 schematic | — | — | geometry | defines the problem | Already redesigned in the 1st draft (cut-away bed, muted palette); kept. |
| 2 validation | δ = a/h; 5 beds | β* = 5, σ = 0.1 | W_t, % excess | corrected benchmarks | Too few points (author). **Now 33 values of δ per bed** from method II. The I/II overlap is intended (agreement). |
| 3 convergence | N, ε, h | reference bed | relative errors | accuracy, error budget | Did not check the m = 1 reflection independently → **new panel (c)**, first reflection vs full, h⁻³. |
| 4 permeability | ε; α = 1, 3, 10, 30, ∞ | κ = 1, β* = 10 | f_n, f_t | normal levels off, tangential hardly changes | parametric (1) |
| 5 viscosity | ε; κ = 0, 0.1, 1, 10, ∞ | α = 10 | f_n, f_t | interface mobility | parametric (2) |
| 6 stress jump | ε; σ = −0.9…0.9 | α = 3 | f_t, χ | σ acts on shear; f_t maximum | parametric (3) |
| 7 slip and η | ε; β*, η | reference | f_t(β*), f_n(η) | slip and the effective viscosity | parametric (4) |
| 8 rolling (5 panels) | ε, α; (α, σ) maps | — | χ | enhancement and reversal; regime map | parametric (5); panels (c–e) are the **regime map** of the sign of χ. |
| 9 trajectories | x_c − x; α | θ = 45° | path, φ | the bed bends the path | — |
| 10 contact time | α, κ | ε_c | ΔT | delay grows with α, κ | parametric (6) |
| 11 landing angle | θ, α; κ | — | φ_0, f_n/f_t | landing angle set by the bed | the κ curves coincide (the claim; VISIBILITY accepted) |
| 12 map | (α, κ) | — | ΔT/ΔT_wall | separable delay | the scaling picture for strongest point 2 |
| 13 effective gap | ε; σ, η | — | collapse, c_t/(αℓ_s) | displaced wall (strongest point 1) | **scaling collapse** (creative angle) |
| 14 dissipation | ε | — | power shares, slip identity | the bed absorbs the squeeze flow | **energy budget** (creative angle); the interior-share maximum is now stated |

There are eight parametric figures (4–8, 10–12), more than the required 6.

## Gaps and decisions

- **Streamlines: added (printed as Fig. 10, file fig15_streamlines.pdf, `fig:streamlines`), 4 panels.**
  - Contrast: normal approach (a, b) and tangential translation (c, d), each at the impermeable wall and over a permeable
    bed (α = 1 for the normal motion, α = 3 for the tangential).
  - Computed from the method-II solution of the paper (`code/streamlines.py`), reference drop κ = 1, β* = 10, η = 1,
    σ = 0.3, at ε = 0.1, in the lab frame for the normal motion and the drop frame for the tangential motion (the lab-frame
    tangential fields showed no visible contrast, so the frame was changed).
  - Drawing: equal aspect, a shared logarithmic colour scale of |u|/U, the drop outline, the wall hatched, the bed
    shaded.
  - It shows strongest point 1 (squeeze flow diverted into the bed; the shear at the slipping bed surface).
- **Error analysis:** Fig. 3, now three panels.
- **Regime map:** Fig. 8(c–e), the sign of χ on the (α, σ) plane, and Fig. 12, the delay on (α, κ).
- **Asymptotic vs exact:** Fig. 3(c) (first reflection), Fig. 13 (displaced-wall lubrication), Fig. 14(d)
  (reciprocal slip identity).
- **Published data:** Fig. 2 (Faltas et al. 2021) and Tables 2–3 (Brenner, Goldman–Cox–Brenner). No experimental
  data for drops near porous beds exist.
- **Budget:** no figure removed. Each panel supports a distinct claim, and the new figure is the only flow field.
