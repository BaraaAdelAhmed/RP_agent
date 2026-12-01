# 1st draft — report

Snapshot before the pass: `versions/v0/`. Word diff: `notes/draft1_word_diff_v0.txt` (a highlighted PDF can be made with
`latexdiff --flatten versions/v0/main.tex main.tex > diff.tex` on a machine with latexdiff). Compiled draft: `main.pdf`,
24 pages (28 before), no LaTeX errors, no overfull boxes.

## What changed (author's requests first)
- **Authors**: M. El Sayed, A. S. Aamer, Samar A. Mahrous (corresponding), Baraa A. Ahmed; affiliations from the porous
  draft (please check).
- **Margins** 1 in -> 0.7 in.
- **Bibliography**: local style `unsrtnat-nourl.bst` (ISSN, ISBN and URL suppressed, DOI kept). The 40-author optical
  tweezers roadmap replaced by Neuman & Block, Rev. Sci. Instrum. 75 (2004) (two authors). Added: Fouxon et al. 2022
  (Lamb-type unsteady Stokes representation), Batchelor (potential flow, added mass).
- **Symbols** (distinct from the porous paper): R_k/c_k radii, d/g/s geometry, epsilon_k/kappa_k porosity and
  permeability, chi_k Darcy screening, q/q_k complex wavenumbers, slip length ell_k and Lambda_k, jump coefficient beta,
  v_k/Upsilon/Theta velocities and phase lag, I_n Gegenbauer functions, s_{n,l}/M_jn/T_jn coefficients, Pi_k, Q_k, D_k,
  sigma for stress. Figures relabelled accordingly (data unchanged).
- **Structure and titles** (7 sections, 2 appendices): Oscillating Soft Particles: Configuration and Time-Harmonic
  Equations / Potential–Vortical Multipole Representation / Force on the Solid Phase, Reciprocity and the Dipole Law /
  Accuracy of the Multipole Solution / How Frequency Reshapes the Interaction / Concluding Remarks; App. A (modes,
  special functions, rotation, collocation conditions), App. B (force, reciprocity, isolated particle, inviscid check).
- **Alternative mathematics** (not a repeat of the porous paper):
  * shell equations written in the frame of the matrix for the relative velocity w = u - v e_z; the particle motion now
    enters through the surface velocity jump and the inertial (fictitious) force in the reduced pressure, and the core
    conditions become homogeneous;
  * exterior flow split into potential and vortical parts (Lamb-type), with a constructive proof and the Bernoulli
    pressure p = i omega rho Phi;
  * modified spherical Bessel functions r k_{n-1}(qr), r i_{n-1}(qr) instead of sqrt(r) K_{n-1/2};
  * Gegenbauer function notation I_n; compact mode basis f_{n,l};
  * far-field dipole law in its own subsection.
  The new formulation is mathematically equivalent to the one solved by the code (w and u differ by the uniform field,
  which is the n = 2 r^2 mode), so all numbers and figures stand.
- **Schematic**: new view (cut-away shaded spheres, penetration-depth arcs, oscillation arrows along z, magnified shell
  surface), checked for overlaps.
- **Language**: section openings state the question; long sentences split where they carried more than one idea;
  every figure placed after its first citation; all numbered equations referenced; the Lamb-type split justified
  constructively; one unsupported generalisation replaced by a reference to the reciprocity residue.

## Equation/data/figure corrections
None beyond those of Stage 5. During the rewrite the sign of the inertial term in div(sigma^(k)) was re-derived
(App. B); the force split F = F^c + F^D + F^J and the reciprocity remainder were re-checked with it.

## Findings (blue, `\finding{}`)
See `notes/key_findings.md` (7 findings). One still has `\TODO{supporting reference ...}` (energy transfer by reactive
coupling). To print findings in black for submission: `\showfindingsfalse` in `main.tex`.

## Remaining TODOs for the authors
- Introduction prose and the final abstract paragraph (guide points are complete).
- Reference for reactive energy exchange (results, Sec. 6.3).
- Bibliography titles are lower-cased by BibTeX ("stokes", "brinkman"); protect proper names with braces in
  `references.bib` if the journal style keeps title case.
- Choose a journal template.

## Simulated referee report
1. *The unsteady Brinkman model at Gamma ~ O(1).* Several trends (shell transparency) occur near Gamma = 1. —
   Answer: those regions are shaded and not interpreted; the paper's claims are restricted to Gamma < 1. Consider a
   short pore-resolved or lattice-Boltzmann comparison (Ollila et al.) for one case.
2. *Pore-fluid inertia rho/epsilon vs rho epsilon.* The volume-averaged inertia overestimates the entrained mass. —
   Discussed (Sec. 6.5) with its size (0.37 in C for the base case) and the statement that the mutual impedance is
   unaffected to leading order; a computation with the alternative coefficient would settle it.
3. *Ambient-flow force on a soft particle in the far-field law.* Exact for rigid spheres, numerically verified for soft
   particles. — A referee may ask for a proof (Faxén-type law for a soft sphere in unsteady flow); this is a natural
   appendix addition.
4. *Novelty relative to the steady soft pair (Aamer et al. 2025) and oscillating rigid pairs.* — The impedance/phase-lag
   framework, the far-field law, Wo_c = sqrt(3) and the Galilean-invariant jump are new; state them early in the
   Introduction.
5. *Relative vs absolute stress jump.* A referee familiar with Ochoa-Tapia & Whitaker may question the change. — The
   paper gives a physical (excess drag) and a mathematical (reciprocity) argument; cite also the porous–porous jump of
   Ahmadi et al., whose derivation is in the frame of the matrix.
6. *Rigid near-contact accuracy.* Rigid curves stop at s = 0.975. — Explained in Sec. 5; bispherical coordinates would
   reach contact if needed.
7. *Experimental relevance of energy absorption at Wo > 18.* — Tie to acoustofluidic pair experiments in the
   Introduction.
