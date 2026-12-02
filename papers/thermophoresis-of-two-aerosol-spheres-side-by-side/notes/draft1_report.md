# First draft — change report (2026-12-02)

Snapshot of the structured paper: `versions/v0/`. Word diff: `notes/draft1_word_diff_v0.txt`. Audit and approved
plan: `notes/draft_audit.md` (approved: "I approve the plan, option (a), C_t fixed").

## Author's requests
| Request | Done |
|---|---|
| Creative schematic | Redrawn (`figures/schematic.py`): shaded spheres, hot-to-cold colour field with undisturbed isotherms, gas molecules; no BCs/equations. |
| Fix Eq. (14), Eq. (34) | Both retypeset as `aligned` two-row equations (no short first line / gap in the single-column layout). |
| BC analysis in an appendix | New Appendix B "Boundary conditions in the two coordinate systems": unit vectors, rigid-body velocity, tangential projections, transfer of vectors and tensors between frames (both spheres), the six conditions No. 1–6 written out, the required temperature derivatives with the cross-frame geometric derivatives, the thermal collocation equations. |
| Figures vs normalized C_m, C_t, C_h | Three new figures (Figs. 10–12): vs C_m* (C_t* fixed, as chosen), vs C_t*, vs C_h/C_s; k* = 0, 1, 10 (and 100), C_h/C_s = 0, 1, 2.56; new Sec. VI B discusses them. |
| Reduce margins | `geometry` 2 cm. |
| Convergence table | New Table IV (identical spheres, C_h = 0 and 3, s down to 0.999, N up to 160, with the temperature coefficient S_11), in addition to Table III. |
| Authors | M. S. Faltas; M. El Sayed (corresponding, m.elsayed97@aast.edu); Baraa A. Ahmed — affiliations as in Faltas et al. 2025. |

## Structural changes (7 main sections)
I Introduction (guide points, 3 blocks) · II Problem formulation · III Two-frame multipole solution ·
**IV Validation and convergence** (parameters; comparison with exact results; convergence) ·
**V Freely suspended pairs** (identical spheres and the non-interaction of insulators; size and conductivity
contrasts; temperature and flow fields) · **VI Role of the surface coefficients and the rigid doublet** (how the
thermal-stress slip acts near contact; effect of the normalized coefficients; far-field laws and the doublet) ·
VII Conclusion. Appendices: A isolated sphere, **B boundary conditions (new)**, C basis fields, D far field.
Every figure now follows the paragraph that first cites it.

## Corrections (equations/notation), each verified
1. **∂θ₂/∂r₁ = −sin τ/r₂** (the structured draft had +sin τ/r₂ in the appendix). Verified numerically
   (r₁ = 1, θ₁ = 90°, d = 3: θ₂ decreases with r₁) and by the rotation e_r1·∇θ₂ = −sin τ/r₂. Text only; the solver
   works in Cartesian components and is unaffected.
2. **Notation:** torque T → **L** (T was also temperature); particle surface S_i → 𝒮_i (S_im are coefficients);
   thermal forcing vector f^T → f^th (looked like a transpose); single-sphere constant R → R_p; r₁₂ in the
   Introduction replaced by d.
3. **C_h sign convention** confirmed by the authors' own formulation (Faltas et al. 2025, Eq. 2.10); TODO removed,
   reference added.
4. Two sentences accidentally removed during the language pass were restored from v0 (formulation: "Far from the
   particles the gas is at rest"; analysis: node clustering and five right-hand sides) — checked against v0.

Checks added: `notes/checks/check1_single_sphere.py` (symbolic U^(0) and σ, difference 0);
`notes/checks/check2_hessian_transfer.py` (tensor transfer of the Hessian vs direct chain rule, 7e-8).

## New physical insight (blue, `\finding`)
**Perfectly insulating spheres do not interact at any separation** (identical spheres with any C_m, C_h; any sizes
when C_m = 0) — exact to 1e-10; mechanism stated; supported by Morrison (1970), Reed & Morrison (1976), Anderson
(1989). Other findings in `notes/key_findings.md`.

## Remaining items for the authors
- Introduction prose (guide points updated to the new structure).
- Representative C_h: main figures keep C_h = 3 (option a); C_h/C_s = 1 appears in Figs. 10–12.
- Two-column check (AIP jcp layout): the long displays of Appendix B (No. 1–6 and the temperature derivatives)
  exceed an 8.6 cm column; they fit the single-column PoF manuscript class used for submission. If a two-column
  preprint is wanted, those displays need splitting.
- `\showfindingsfalse` in `main.tex` prints the blue findings in black for submission.

## Simulated referee report
1. **Novelty vs Keh & Chen (1996).** "The geometry and method were treated by Keh & Chen; what is new?" — Fix: the
   Introduction must state the overlap openly and list the three genuinely new elements (thermal-stress slip in an
   exact two-body solution; the insulator non-interaction theorem; the far-field law with O(d⁻⁶) error).
2. **Validity of the thermal-stress slip at the Kn used.** Several curves reach ℓ/a₂ = 0.2. — Fix: shade or truncate
   at Kn ≤ 0.1 in all figures, or add a sentence per figure (done for Figs. 3 and 9 only).
3. **Choice of C_h.** "Why C_h = 3 rather than the C_h/C_s = 1 of earlier work?" — Fix: cite the kinetic-theory source
   of the value, or present C_h/C_s = 1 as the main case and C_h = 3 as the strong-slip case; Fig. 12 already bridges.
4. **Near-contact range.** Gaps below 0.002a are excluded; aggregation needs contact. — Fix: add lubrication
   asymptotics or state the limitation in the Conclusion (stated in Sec. IV C).
5. **Experimental relevance.** No comparison with measurements of pair thermophoresis. — Fix: discuss expected
   magnitude for soot/silica pairs in air (velocities in µm/s for E∞ = 10⁴ K/m) and cite any doublet measurements.
6. **Proof of the non-interaction theorem.** Shown numerically and argued; a referee may ask for a formal proof. —
   Fix: add a short appendix verifying that u = −U^(0)E∞⁻¹∇(T − T₀ + E∞x)-type potential flow satisfies every condition.
7. **Rotation sign convention.** Make the sense of Ω (gap-facing surfaces moving forward) explicit in Fig. 2(b)'s
   caption. — Minor.
8. **Typesetting of Appendix B** in the journal's two-column format (see above).
