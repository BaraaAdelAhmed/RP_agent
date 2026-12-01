# Referee report (2nd draft) — economical review

Scope agreed with the author: checks already passed in Stage 5 / 1st draft (validation table, convergence study,
reciprocity, figure physics of Figs. 1–4 and 6–11, symbolic checks in notes/checks/check1) were not re-run. This review
targets what was new or weak.

| # | Item | Severity | Evidence | Response |
|---|---|---|---|---|
| 1 | Far-field dipole law (strongest claim) shown only through Wo_c values, never as an asymptotic-vs-exact comparison | major | Sec. 4.3; no figure | New Fig. `fig_farfield`: full solution vs Eq. (4.10) over d/R = 2–100; error decays as e^{-g/delta_v}, < 1 % for g > 4 delta_v at Wo >= 3, floor 1e-4–1e-3 from higher multipoles. Discussed in Sec. 6.2 (new finding: d^{-1} -> d^{-3} change of range at d ~ delta_v). |
| 2 | "Mutual impedance unaffected to leading order" by the rho/eps pore-inertia ambiguity — unsupported | major | Sec. 6.5 | Computed (notes/checks/check2_inertia_sensitivity.py): mutual damping < 2 %; C12 3 % (Wo=1), 13 % (Wo=3), 26 % (Wo=6) at s = 0.8; sign and ninefold soft/rigid contrast unchanged. Text corrected with these numbers; limitation added to the conclusion. |
| 3 | Finding on energy exchange had no supporting reference (TODO) | minor | Sec. 6.3 | Supported by Box et al. (JFM 2018): a driven oscillating sphere sets a free neighbour in motion. TODO removed. |
| 4 | Shell parameter range (chi-hat = 10–100) not tied to measured permeabilities | minor | Sec. 2.4, Table 2 | Cited agarose / agarose–dextran Darcy permeabilities, 10^2–10^3 nm^2 (White & Deen 2002; Mattern et al. 2008). |
| 5 | Ambient-flow force on a soft particle (used in the dipole law) verified numerically, not proved | minor | Sec. 4.3 | Now supported by the far-field figure (agreement to 1e-5 at large gaps for soft particles); a Faxén-type proof is left as an author task (draft2_report). |
| 6 | Scoop check | — | rp.py search (year >= 2026) for oscillating soft / permeable pairs | Nothing new on oscillating soft or permeable pairs; novelty holds. Related: elasto-inertial force on a sphere oscillating near a soft interface (arXiv 2026, Salez group) — different system, optional citation. |
| 7 | Number consistency | — | new numbers (sensitivity %, error levels, 1/d range) traced to check2_output.txt and data/vs_delta.npz + data/farfield.npz; earlier numbers verified in Stage 5 | consistent |
| 8 | Reproducibility | — | every figure from figures/make_figures.py using data from figures/compute_data.py (new: d_farfield, fig_farfield); tables from figures/validation.py | complete |

Verdict before fixes: **minor revision** (two major items 1–2). After fixes, re-check of items 1–6: **accept / minor
revision** — remaining minor point: a formal proof of the ambient-flow force for soft particles.
