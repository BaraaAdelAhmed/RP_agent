# Referee report (2nd draft) — two-soft-particles-in-brinkman-medium

Manuscript reviewed: first draft (snapshot `versions/v1/`). As agreed with the author, the independent verification
scripts were not re-run in this pass; the evidence for item 1 is the set of checks run during the first draft
(`notes/checks/*_output.txt`, `notes/figure_review.md`), which this report cites.

Severity: **fatal / major / minor**.

## 1. Method sharpness

| # | Issue | Evidence | Sev. | Response |
|---|---|---|---|---|
| 1.1 | Independent re-derivation of the central results | Mode fields re-derived generically (`soft_pair.py`); drag Method 1 = Method 2 = $F_{z\infty}$ to 7–8 digits (`check_isolated_sphere_output.txt`, `check_moving_skeleton_output.txt`); Stimson–Jeffery, El-Sapa slip sphere, Neale porous sphere reproduced (`check_corners_output.txt`, `check_pressure_constant_output.txt`) | — | accepted from 1st draft (not re-run, by agreement) |
| 1.2 | Convergence and error budget | Table `tab:convergence_W`, Fig. error: exponential convergence, round-off $\sim10^{-13}$; adaptive $N$ with successive-agreement $<10^{-8}$; boundary residuals $<10^{-8}$ on whole surfaces. Error budget of plotted $W$: truncation $<10^{-6}$, round-off $<10^{-12}$, plotting interpolation none (200+ points) | minor | error budget sentence added to Sec. 5 |
| 1.3 | Classical limits | Stimson–Jeffery (all printed digits), El-Sapa single sphere ($<6\times10^{-7}$), Neale (0.1%), matched media (round-off), Darcy dipole $1-3U_r(b/h)^3$ | — | now also shown graphically (new Fig. Darcy asymptote) |
| 1.4 | Uniqueness for $\xi(K_k^{-1/2}-K_3^{-1/2})<0$ not proven | energy argument covers one sign only | minor | stated as such; all reported isolated drags oppose the motion; residuals small |

## 2. Physical soundness of the findings

| Finding | Expected from physics | Literature | Verdict |
|---|---|---|---|
| F1: dense matrix decouples soft particles, not solid ones | Brinkman far field = potential dipole $\sim r^{-3}$ with amplitude set by the displaced volume flux; a permeable shell can short-circuit the flux | Durlofsky & Brady (1987) | **sound**; strengthened by the new regime map and streamline figure |
| F2: jump effect reverses with the contrast, vanishes for matched media | interface law $\propto K_k^{-1/2}-K_3^{-1/2}$ | Ahmadi et al. (2017) | **sound**, exact |
| F3: core slip hidden by dense shells | penetration depth $\alpha^{-1}$ | Brinkman (1949); Nield & Bejan | **sound** |
| F4: Brinkman drag theorem for a pair | divergence theorem with $\nabla\cdot\bm\tau=\mu\alpha^2\bm u$ | Payne & Pell (1960) (Stokes analogue) | **sound** |
| W trends in $\xi$ that fall although the drag rises | $W$ is a ratio | — | sound, but the text must say so (done in 1st draft) |

## 3. Realistic parameters

| # | Issue | Sev. | Response |
|---|---|---|---|
| 3.1 | No mapping of $\alpha_3$, $\alpha_k$, $\delta$ to real systems | **major** | New subsection "Physical parameter ranges" in Sec. 2: agarose/hydrogel permeabilities $K_3\sim10^2$–$10^3$ nm$^2$ (White & Deen 2002; Mattern et al. 2008) give $\alpha_3\sim30$–100 for $b_1=1\,\mu$m; polyelectrolyte layers have screening lengths of order 1 nm (Ohshima 2009) → $\alpha_k\gg\alpha_3$ (solid-like); loose gel coronas $\alpha_k\sim1$–10 (decoupling regime) |
| 3.2 | Kozeny–Carman constant $\gamma_{KC}=0.05$ gives porosities as low as 0.5 at $\alpha=20$, unrealistic for hydrogels ($\phi\approx0.95$–0.99) | **major** | Sensitivity check (`check_kc_sensitivity_output.txt`): $\gamma_{KC}=0.005$ or $\phi\equiv1$ changes $W$ by at most 1.5% in representative cases; stated in Sec. 2 and the limitations; the closure therefore affects results only weakly |
| 3.3 | Continuum validity near contact: Brinkman needs gap $\gg\sqrt{K_3}=\sqrt{\phi_3}/\alpha_3\,b_1$; at $\delta=0.995$ in Fig. δ the gap (0.015 $b_1$) is smaller than $\sqrt{K_3}$ (0.18 $b_1$) | **major** | Validity criterion gap $>3\sqrt{K_3}$ stated; δ-figure range beyond the criterion ($\delta>0.85$ there) marked by a shaded band; near-contact numbers in text qualified as model results |
| 3.4 | Shell homogeneity: for $\alpha_1=1$ the pore scale $\sqrt{K_1}\approx b_1$ exceeds the shell thickness | minor | stated in limitations |

## 4. Scoop check (2026-11-30)
`rp.py search` with `--year-from 2026` for "two soft particles Brinkman medium", "composite sphere porous shell Brinkman
medium interaction", "stress jump interface two porous media sphere", "hydrodynamic interaction particles hydrogel
Brinkman screening": no new work on two soft particles in a porous medium or on spherical Brinkman–Brinkman jumps; the
closest (El-Sapa 2026, single soft sphere in a micropolar fluid) is already cited. **Novelty claim holds.**

## 5. Number consistency
Numbers in Abstract, Results, Conclusion traced to `figures/data/*.npz`, `figures/table_*.tex` and check outputs.
Mismatches found and fixed: "six-digit accuracy requires $N\approx8$ at $\delta=0.6$" (table shows 12; fixed in 1st draft);
"changes $W$ by up to 25%" → 27%. No other mismatch.

## 6. Reproducibility
All parametric figures and tables: `figures/make_figures.py`; new figures: `figures/make_figures2.py`,
`figures/make_streamlines.py`, schematic `figures/make_schematic.py`. **Not reproducible:** the three streamline /
speed-contour figures from the authors' earlier code (`NO SCRIPT FOUND`) — **major**. Response: replaced by a
four-panel streamline figure computed from the paper's solution.

## 7. Verdict
- **Before fixes: major revision** (3.1, 3.2, 3.3, 6).
- **After fixes (re-run of items 1–6): minor revision** — remaining minor points: uniqueness for negative jumps
  (1.4), shell homogeneity at small $\alpha_k$ (3.4), Abramowitz & Stegun reference to add by hand.
