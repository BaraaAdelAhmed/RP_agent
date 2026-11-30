# Figure plan (2nd draft)

## Inventory
| Figure | Varies | Fixed | Claim | Weakness / action |
|---|---|---|---|---|
| Schematic | — | — | geometry | ok (author's layout changes applied) |
| Error analysis | N, δ | Table-4 case | spectral convergence | ok |
| W vs δ | δ; α₁, λ₁ | b₂/b₁=2, α₂=α₃=5 | interaction vs separation; slip hidden | near-contact beyond continuum validity → shaded band added |
| W vs λ₁ | λ₁; a₁/b₁, α₃ | δ=0.9 | slip effect scales with core | ok |
| W vs α₃ | α₃; δ, ξ | α_k=5 | matrix weakens interaction; matched-media crossing | does not show solid spheres → new Darcy-asymptote figure |
| W vs b₂/b₁ | size ratio; α₃, ξ | δ=0.5 | extremum vs plateau (dipole) | ok |
| W vs ξ | ξ; α₁, α₃ | δ=0.6 | sign of jump effect; matched media | ok |
| W vs η₁ | η₁; α₃, ξ | δ=0.8 | contrast crossing at η₁=6.25 | ok |
| W vs a₁/b₁ | core size; α₃, ξ | δ=0.8 | core blocks flow; jump persists | ok |
| Old streamlines P/N, speed contours | — | — | flow structure | not reproducible (authors' earlier code) → **removed**, replaced |
| Darcy table | α₃, δ | solid spheres | dipole limit | superseded by figure → **removed** |

## New figures
1. **Regime map** (`make_figures2.py regime`): 1−W in the (α_shell, α₃) plane (δ=0.6, co-directional), with matched-media
   line; side panel: 1−W vs α₃ for several shells and for solid spheres, with the Darcy-dipole level. Supports point 1.
2. **Darcy asymptote overlay** (`make_figures2.py asym`): W vs α₃ for solid and soft pairs, δ=0.5 and 0.8, co/counter,
   with the point-dipole asymptote 1−3U_r(δ/2)³. Asymptotic-vs-exact overlay for point 1.
3. **Four-panel streamlines** (`make_streamlines.py`): solid/soft × clear/dense. Physical contrast behind point 1.

## Not added
- Comparison with published two-soft-particle data in a porous medium: none exist (scoop check); clear-fluid and
  solid-sphere comparisons are in the validation tables.
