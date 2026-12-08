# 2nd draft — report

Open this first, then `main.pdf` (34 pages).

The snapshot of the 1st draft is `versions/v3`, and the word diff against it is `notes/draft1_word_diff_v3.txt`.

`rp.py build` reports **REPRODUCED**: all 12 solver tests pass, every figure is regenerated and every quoted number
comes from a script.

## Referee verdict

- **Before: major revision.**
- **After: minor revision.**

Details, with a Response column for every issue, are in `notes/referee_report.md`.

| # | Issue | What was done |
|---|---|---|
| M1 | The near-contact cut-off ε_c = 0.03 lies below the continuum bound η/α = 0.1 of the Brinkman model. | The descent was recomputed with ε_c = 0.1. Landing angles at θ = 45°: 48° (α = 1), 65° (reference bed), 74° (wall). The delay falls by 2 %, 6 % and 14 % respectively. Separability holds within 8 %. New paragraph in §6.3; sentence in the abstract and the conclusion. |
| M2 | The tangential reflection by the bed was checked only by the agreement of two solutions that share the same Fourier factors. | An independent symbolic derivation of the point-force reflection (`code/first_reflection.py`, `notes/checks/check_reflection.py`). At a wall it gives exactly −9/8 and −9/16. The full solution converges to the first reflection as h⁻³ for f_n and for f_t. **New Fig. 3(c)** and text in §4.3. |
| M3 | Fig. 2 had too few points (your note). | 33 method-II solves per bed for δ = 0.1–0.9. The lines now come from these values, with method I as markers and the 2021 values as open markers. |
| M4 | Table 1 (applications) was empty. | Filled from published measurements; see the Table 1 section below. |
| m1 | The bound σ > −1/η was checked for the toroidal factor only. | The poloidal factors are bounded down to σ = −0.99 and diverge with t_C below the bound (`notes/checks/check_wellposed.py`). Sentence added in §5.2. |
| m2 | The onset of the rotation reversal was not located. | Root finding gives ε = 0.17 for the drop at the wall, confirmed by direct solves at N = 32 and 40. The other onsets are listed under the changes of behaviour. Added to §6.1, the abstract and the conclusion. |
| m3 | The Fig. 3 legends overlapped the data. | Fixed. |
| m4 | There were no flow fields. | New streamline figure; see the figures section. |

**Scoop check:** nothing new on drops or slip particles near a stress-jump bed since the novelty report. Chen & Keh
(2025, *Fluids*), on a sphere between slip walls, is now cited and distinguished: their walls slip but are impermeable.

## The 5 strongest points and where they appear

Full table in `notes/strongest_points.md`.

1. **The bed acts as an impermeable wall displaced below its surface.** The depth is c_n/α with c_n = 1.71 for the
   normal motion, and about one shear slip length η²/[α(1+ση)] for the tangential motion.
   - Where: title ("effective wall depth"), abstract, keywords, §5.3, Fig. 13, and the new flow fields of
     Fig. 10/§5.3, conclusion.
2. **The bed alone sets the landing angle, and the delay separates into a drop factor and a bed factor.**
   - Where: title ("landing"), abstract, §6.2–6.3, Figs. 11–12, conclusion. Now robust at ε_c = 0.1.
3. **The stress-jump problem is well posed only for σ > −1/η.**
   - Where: abstract, keywords, §5.2 (now including the poloidal check), conclusion.
4. **A moderately permeable bed makes a slip particle roll faster than a wall, and drops reverse their rotation
   near a wall from ε = 0.17.**
   - Where: title ("rolling"), abstract, §6.1, Fig. 8, conclusion.
5. **An exact two-route solution, confirmed independently, with corrected benchmarks for Faltas et al. (2021).**
   - Where: abstract, contributions, §4, Figs. 2–3, conclusion.

## Title and keywords

- **Old title:** "Resistance and trajectories of the skewed descent of a slip droplet near a stress-jump porous layer".
- **New title:** "Slip droplet descending obliquely onto a stress-jump porous bed: effective wall depth, rolling and landing".
  - It names the system, the motion and the three main effects.
  - It has 17 words, slightly over the target of 15. I kept the three effects rather than shorten it.
  - The candidates and the reasoning are in `notes/title_options.md`. They are not in a comment block in `main.tex`
    because `rp.py tidy` removes every comment from the submission source.
- **Keywords** (after the abstract): low-Reynolds-number flow; porous media; Brinkman equation; stress-jump condition;
  droplets; Navier slip; particle deposition.

## Changes of behaviour

Full table in `notes/behaviour_changes.md`.

- **Rotation of the drop at the wall changes sign at ε = 0.17.** Direct solves bracket it between 0.165 and 0.175,
  with the same result at N = 32 and 40.
- **Over the reference bed the onset moves outward as the interface becomes more mobile:**
  - ε = 0.43 for κ = 0.1;
  - ε = 1.17 for the bubble (confirmed by direct solves);
  - ε = 0.81 for β* = 0.1.
- **A bed surface that slips less brings the reversal back:** ε = 0.13 for η = 0.25.
- **The f_t maximum at σ = −0.9 lies at ε = 0.76,** confirmed by direct solves.
- **The interior share of the dissipation peaks at about 15 % near ε ≈ 0.17.** Now stated in §5.3.
- **The slip solid's rolling peaks at α = 10,** the regime maps are Fig. 8(c–e), and f_n levels off near contact.
- Every location is quoted through the same macro everywhere it appears.

## Figures

**Added: Fig. 10, streamlines, 4 panels.**
- It is computed from the method-II solution at ε = 0.1 (`code/streamlines.py`, about 10 minutes per panel, cached
  in `data/streamlines/`).
- Panels: (a) normal approach at a wall, where the outflow closes in eddies; (b) normal approach over α = 1, where
  liquid enters the bed at up to 91 % of U and the surface slips at up to 23 %; (c, d) tangential motion at the wall
  and over α = 3, in the drop frame, showing the interior circulation cells.
- The discussion is in §5.3.

**Changed:**
- Fig. 2: dense δ.
- Fig. 3: new panel (c), first reflection vs the full solution, and the legend fix.

**Removed or merged:** none. There are eight parametric figures, and the regime maps and asymptotic overlays already
exist. The inventory is in `notes/figure_plan.md`, the physics review in `notes/figure_review.md`.

## Table 1: realistic parameters

**How it was filled.**
- Values come from a literature search, with every source added through `addref` (DOIs verified).
- Derived quantities are computed in `code/applications.py`, which is in the pipeline: K from the measured
  permeance, resistivity, cake resistance or conductivity, then α = a/√K and ε_min = η/α.

**What it shows.**
- **Oil drops on ceramic membranes:** α ≲ 71–6.8×10³, with Ca = 3×10⁻⁸–3×10⁻⁶.
- **Bubbles near biofilms:** α = 63–1.9×10³.
- In both cases the model holds down to ε ≈ 10⁻³–10⁻².
- **Carriers near the glycocalyx:** α spans 0.46–7×10³, but the layer is only 0.15–0.4 µm thick, so the semi-infinite
  bed applies to the smallest carriers only.
- **Colloids on a sand streambed:** α < 0.45, so the continuum model does not apply there. This is stated honestly
  in §6.3.

**What you need to check or fill.**
- **Filter-cake row:** a, κ, α, ε_min and Ca are TODO. Only solid-particle cakes have published permeabilities
  (Mahdi et al. 2019); I found no emulsion-cake numbers.
- **Biofilm Ca:** no approach speed U was found.
- **κ for the membrane row:** the range 1–20 is a simulation range (Darvishzadeh et al. 2013), not a measurement.
  Hexadecane–water would give κ ≈ 3, if you have a source.

## References

- **Added**, all through `addref` with DOIs:
  - Tummons 2016, Qin 2020, Darvishzadeh 2013 (membranes);
  - Dalwadi 2020, Secomb 1998, Muro 2008 (glycocalyx);
  - Batchelor 2025, Derlon 2016 (biofilms);
  - Mahdi 2019 (cakes);
  - Fox 2018 (streambed);
  - Chen & Keh 2025 (slip walls, recent).
- **Placement:** the Introduction's Applications bullet now cites a source for each application, which removed its
  TODO. Nagasawa 2020 and Cogan 2010 are cited there instead of in the table.
- **Totals:** 46 entries, all cited, no missing keys.
- **Lint:** two "citation as subject" flags are false positives (the authors are named in the sentence).

## Mathematics and appendices

- Nothing moved. The body has no long derivations beyond those already in Appendices A–B, and nothing was shortened.

## Self-overlap

- `rp.py overlap` compared the paper with your 2021 paper (`inputs/Ra_Baraa_2021.pdf`) and every project in
  `papers/`. It is **clean**: no verbatim run of 12 or more words, and at most 0.2 % shared 8-word sequences.
  Report: `notes/overlap_report.md`.
- No figures were reused from earlier papers.

## Still for the authors

1. Author list and affiliations (TODO in `main.tex`).
2. The Table 1 cells listed above: filter-cake row, biofilm Ca, a source for κ of the membrane drops.
3. Check the new physical statements in blue: the bed removes the lateral outflow (§5.3), and the onset of the
   reversal and its dependence on mobility (§6.1).
4. Whether to shorten the title to 15 words, for example "Oblique descent of a slip droplet onto a stress-jump porous
   bed: wall depth, rolling, landing".
5. New dependency: `sympy` (used by `code/first_reflection.py`).

## Author revisions after the 2nd draft

- **Author:** Baraa A. Ahmed, sole author, with the affiliation of the 2021 paper (Institute of Basic and Applied
  Science, College of Engineering and Technology, Arab Academy for Science, Technology and Maritime Transport,
  Alexandria, Egypt). No e-mail was added.
- **Title:** now "Skewed descent of a slip droplet onto a stress-jump porous bed". The subtitle was removed and
  "descending obliquely" became "skewed descent"; the noun form is used so the title reads grammatically.
- **Fig. 1:** the caption now sits to the right of the schematic (two minipages).
- **Transpose:** the stress definitions in §2.2 and the Brinkman stress in Appendix B use the superscript ⊤, so it no
  longer clashes with the stress tensor T.
- **Table 1: every cell is now filled, with no TODO left.**
  - κ = 3.5 for the hexadecane drops. It comes from μ_i = 2.95 mPa s for n-hexadecane at 300 K (Meng et al. 2018,
    Table 4) and μ = 0.854 mPa s for water (IAPWS, Huber et al. 2009). This replaces the simulation range 1–20, and
    Darvishzadeh 2013 was removed.
  - **Filter-cake row:** the emulsion drops and capillary numbers of the membrane row, combined with the
    permeabilities of solid-particle cakes. α = 4.1–1.1×10³ and ε_min = 8.8×10⁻⁴–0.24. A sentence on this row was
    added in §6.3.
  - **Biofilm Ca:** 1.1×10⁻⁸–1.1×10⁻⁶, for bubbles rising by buoyancy (Hadamard–Rybczynski speed) with γ = 72.8 mN/m.
    Faster, radiation-driven bubbles would give larger Ca.
- The build reports REPRODUCED.

### Author revisions (round 3)
- Nomenclature added as Appendix C (two tables: Latin; Greek with subscripts and superscripts), each symbol with the section or equation that defines it; §2.1 points to it.
- Fig. 3 caption reduced to the panel contents and the line key. Its detail went into the §4.3 text: N = 56 as the reference, the three clearances, the slope −3 line, the meaning of the dip near h/a = 1.6, and the ordering of the first-reflection error by permeability (checked against data/first_reflection.json).
- Every figure and table discussion now ends with a measured physical reading tied to the main picture: displaced wall, landing angle set by the bed, delay set by bed and drop, rotation as a secondary response. Values come from existing `\val` macros or are read directly from the tabulated values (Tables 3, 4, 5, 6). Two absolute phrasings were softened ("a property of the bed alone" → "set mainly by the bed"; "confirms" → "consistent with").
- Source cleanup: removed `\TODO`, the `\finding` / `\ifshowfindings` machinery (the findings are now plain text) and the `xcolor` package. `algorithm` / `algpseudocode` (Algorithm 1), `multirow`, `float` and `array` are still used.
- References damiano2004motion and feng1998motion re-added so their author names are no longer in capitals.
- Build: REPRODUCED; compile, lint and layout clean.
