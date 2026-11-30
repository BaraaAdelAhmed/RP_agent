# Outline

Format: `\documentclass[11pt]{article}`, 1 in margins (switch to REVTeX/AIP if the target is Physics of Fluids).
Rule for this draft: **every equation, table and figure of `inputs/Main_G3.tex` is kept**; long substituted forms move to
appendices, nothing is deleted. Section numbers below refer to the new paper.

## Abstract (guide bullets + commented draft paragraph)
- Context: soft (core–shell) particles moving through gels, biofilms, filters, tissue.
- Gap: pair interaction of soft particles studied only in clear fluids; porous–porous interfaces only for single particles with continuous stress.
- What we do: exact collocation solution, Brinkman–Brinkman stress jump, two closed-form drag formulas.
- Key results: (from figures) role of $\alpha_3$, $\xi$, $\lambda_1$, $a_1/b_1$, $b_2/b_1$, $\eta_1$; six-digit convergence.
- Implication.

## 1. Introduction (guide points only)
- 1.1 Soft particles and porous environments (motivation; Brinkman model).
- 1.2 Interfacial conditions at porous boundaries (Ochoa-Tapia–Whitaker; Ahmadi et al.; continuous-stress models: Grosan et al., Deo & Gupta).
- 1.3 Hydrodynamic interaction of particle pairs (Stimson–Jeffery; Gluckman et al.; Ganatos et al.; Chen 1998; El-Sapa et al. 2018; Saad & Faltas 2025; Aamer et al. 2025; Chou & Keh 2024).
- 1.4 Gap and contributions (bullets of the novelty report).
- 1.5 Organisation.

## 2. Physical Model and Problem Formulation (in full)
- 2.1 Geometry, regions and coordinate systems — Fig. 1 (schematic, `figures/Schematic.pdf`); Eqs. (1.1)–(1.2) of the source; three regions with $\phi_k,\mu_k,K_k$.
- 2.2 Volume-averaged Brinkman equations — effective viscosity $\mu_k=\mu_f/\phi_k$, Eqs. (2.1)–(2.5); assumptions stated in prose (creeping flow, rigid non-deforming skeleton, homogeneous isotropic media, quiescent at infinity, same fluid in all pores).
- 2.3 Boundary and interface conditions — core impermeability and Navier slip; Brinkman–Brinkman stress jump (vector form, scalar form), its three consistency limits; admissible range of $\xi$.
- 2.4 Dimensionless groups and Kozeny–Carman closure — list of groups ($U_r,\eta_k,\hat\alpha_k,\sigma_k,\delta,\lambda_k,\xi_k^*$), closure $\phi_k=(1+\gamma_{KC}\alpha_k)^{-1}$; notation table.
- 2.5 Statement of the problem and its difficulty — what is sought ($F_{z,k}$, $W_k$), why hard (two non-concentric frames, Bessel modes, coupled jump conditions, near-contact conditioning).

## 3. Semi-Analytical Solution and Exact Drag Formulas (in full)
- 3.1 Stream-function formulation — Eqs. (2.6)–(2.10); Table 1 (clear fluid vs Brinkman exterior).
- 3.2 General solutions in the shells and in the exterior medium — $\psi_k$, $\psi_3$ (superposition in two frames, justified by linearity); velocities, pressures, stresses (Eqs. 3.x); identities to Appendix A.
- 3.3 Boundary-collocation system — truncation, $12N$ unknowns, collocation points, conditioning; full substituted equations A–F in Appendix B.
- 3.4 Hydrodynamic drag: Method 1 (shell coefficients) and Method 2 (exact Brinkman drag theorem for a two-particle system); solid-sphere limit and El-Sapa et al. formula; derivations in Appendix C.
- 3.5 Isolated soft sphere: exact 6×6 system, $F_{z\infty,k}$, elementary Bessel forms; normalisation $W_k$ and its limit (Appendix D holds the 6 equations).
- 3.6 Limiting and validation cases (four limits).
- Algorithm box: build/solve collocation system, compute both drags, check agreement.

## 4. Results and Discussion (in full, figures from the author)
- 4.1 Parameters, validation and convergence — parameter table; Table 2 (two solid spheres vs Stimson–Jeffery, El-Sapa); Table 3 (single slip sphere in Brinkman vs El-Sapa closed forms); Table 4 (convergence staircase); Fig. (error analysis, $E(N)$ vs $N$).
- 4.2 Separation and core slip — Fig. $W$ vs $\delta$ for $\lambda_1$, $\alpha_1$ (co/counter).
- 4.3 Exterior permeability — Fig. $W$ vs $\alpha_3$ for $\delta$, $\xi$.
- 4.4 Stress-jump coefficient — Fig. $W$ vs $\xi$ for $\alpha_3$, $\alpha_1$.
- 4.5 Core size — Fig. $W$ vs $a_1/b_1$ for $\alpha_3$, $\xi$.
- 4.6 Size ratio — Fig. $W$ vs $b_2/b_1$ for $\alpha_3$, $\xi$.
- 4.7 Core slip — Fig. $W$ vs $\lambda_1$ for $a_1/b_1$, $\alpha_3$.
- 4.8 Viscosity (porosity) ratio — Fig. $W$ vs $\eta_1$ for $\alpha_3$, $\xi$.
- 4.9 Flow structure — streamlines (co-directional, counter-directional), speed contours.
- 4.10 Insights, limitations and sensitivity.
Each figure: physics-first check in `notes/figure_review.md` before discussion. Data are the author's; no curves regenerated unless a check fails, in which case the issue is flagged to the author.

## 5. Conclusion (guide bullets)

## Appendices (in full, every source equation kept)
- A. Gegenbauer and modified Bessel identities.
- B. Fully substituted boundary conditions (A–F at $r_k=a_k$, $r_k=b_k$) and the modified jump grouping $\bar\xi_k$.
- C. Derivation of the two drag formulas (orthogonality, $n=2$ stresses, divergence-theorem argument).
- D. The 6×6 system for an isolated soft sphere.
