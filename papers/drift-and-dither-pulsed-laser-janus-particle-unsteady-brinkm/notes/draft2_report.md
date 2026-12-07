# Second-draft report — 2026-12-07

Author's instruction respected: no existing result was rerun. New independent checks are in
`notes/checks/referee_checks.py` (+ `.out`). Only the three figure groups affected by the major issue were
regenerated (`make_figures.py fig_dither fig_stresslet fig_map`, a few seconds of closed-form evaluation; the map was
replotted from its stored data). **A full `rp.py build` was not run; run it before submission.**

## Referee verdict
Before: **major revision.** After the fixes and the re-check: **minor revision.** Details and responses:
`notes/referee_report.md`.

The decisive issue (fixed without stopping, as the skill requires): the unsteady Brinkman model needs the viscous
penetration depth to exceed the pore size, ωK/ν = εM²/(ηλ²) ≪ 1, i.e. **M ≲ λ**. The 1st draft quoted the headline
amplification (3.5×, pusher fraction 0.41) at λ = 1 and Ω_T up to 30, where ωK/ν reaches 130; at the validity limit
the amplification is only 1.02. In a gel within validity, inertia is an O(M²/λ²) correction and no amplification
occurs (λ = 3: < 1.08 for every κ ≤ 1000). The amplification, the puller–pusher alternation and the inertial dither
results are therefore **liquid (λ = 0) results**; the gel removes them. Changes:
- Sec. 2.1: validity condition in dimensionless form, dynamic permeability (Johnson, Koplik & Dashen 1987).
- Figs. 5, 6, 8 moved from λ = 1 to λ = 0; Figs. 4, 7: open circles at M = λ and dotted high-frequency limits;
  Fig. 9: validity line and shading; Fig. 10 caption flags λ = 3, Ω_T ≥ 10.
- New numbers (κ = 300, liquid): max 4.1, onset Ω_T = 2.9, lead 32°, limit 6.7, minimum depth 0.24, pusher fraction
  0.42; κ = 20: max 1.91, onset 3.3. Gold phase: 90° at Ω_T = 5.5, peak 96° at 10.2.
- Grid-read numbers replaced by root finding: Ω_T(half) 3.45, κ_crit 5.4 (λ = 0), 19 (λ = 3, beyond M = λ),
  κ_asym 10.4.
- Text, abstract, conclusion, discussion, intro and title updated consistently.

## Five strongest points and placement
See `notes/strongest_points.md`: (1) stirring without swimming; (2) puller–pusher alternation by temporal modulation
alone; (3) exact mode-diagonal solution; (4) validity bound M ≲ λ and what a gel does; (5) no reversal, effusivity
control, confined heating. Each appears in the abstract, the Introduction contributions, the body (blue \finding or
the paragraph discussing its figure), the captions and the conclusion.

## Title
Old: "Self-thermophoresis of a Janus sphere under modulated heating in an unsteady Brinkman medium".
New: **"Stirring without swimming: a Janus sphere under modulated laser heating in liquids and Brinkman gels"**
(15 words) — conveys point 1 and the liquid/gel contrast of point 4; the old title is kept in the comment block of
main.tex.

## Keywords
active colloids; self-thermophoresis; Janus particles; unsteady Stokes flow; Brinkman medium; stresslet; modulated
laser heating (plain line after the abstract; the class has no keyword command).

## Changes of behaviour
`notes/behaviour_changes.md`: dither corner, −2 power law, validity limit, gold phase overshoot, stresslet plateau,
amplification onset and lead, κ threshold (5.4 / 10.4 / none within validity at λ = 3), flow-reach decay, thermal
decay — each located by root finding and stated identically in all places.

## Figures
No figure added or removed (eight parametric figures, 5-panel streamlines, regime map, asymptotic overlays already
present; convergence is Table III). Modified: Figs. 4, 5, 6, 7, 8, 9 (see `notes/figure_plan.md`,
`notes/figure_review.md` addendum). Comparison with published data: none exists for modulated self-thermophoresis.

## References
Added (addref, DOIs verified): Johnson, Koplik & Dashen 1987 (dynamic permeability); Maxey & Riley 1983 (added mass,
history force — replaces the Landau–Lifshitz TODO); Mandelis 2001 (diffusion-wave fields — supports the effusivity
finding, TODO removed); Johnson & Deen 1996 (agarose permeability); Rohde et al. 2026 (scoop check: pusher/puller
switching by patterned heating — cited and distinguished). 30 cited keys, no uncited entries.

## Mathematics to appendices
Nothing moved: the body's derivations are short; the one appendix already holds the coefficient lists, traction
integrals and convergence study.

## Self-overlap
Compared with the 7 other projects in papers/ (no prior papers supplied in inputs/prior/). One 12-word run
(spherical-coordinates sentence, shared with the spheroid paper) rewritten; now CLEAN, highest share 0.3 %. No reused
figures. **If you have earlier published papers or theses on related topics, put them in inputs/prior/ and rerun
`rp.py overlap`.**

## Still for the authors
- Run `python3 scripts/rp.py build drift-and-dither-pulsed-laser-janus-particle-unsteady-brinkm` (full reproducibility).
- 4 TODOs: biological-gel citation; El-Sapa et al. term-by-term rigid-limit check; radiation-pressure estimate;
  affiliation.
- Decide whether to extend the gel analysis beyond M ≈ λ with a dynamic permeability (future work).
- Highlighted diff: `latexdiff --flatten versions/v1/main.tex main.tex > diff.tex` (word diff in
  notes/draft1_word_diff_v1.txt).
