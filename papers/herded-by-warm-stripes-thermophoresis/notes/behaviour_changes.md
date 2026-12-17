# Changes of behaviour (draft 2, Stage 4b)

`rp.py curves` lists every extremum, sign change and crossing in the saved figure data. Most of them are grid
artefacts of step-like data (the landing fractions of D1(b)) or the round-off plateaus of the convergence figure.
The table keeps the changes that carry physics. Locations come from root finding in `code/behaviour.py` (splines in
ln(H - 1) on the converged tables), `code/sensitivity.py`, `figure_src/fig_trap.py` and `figure_src/fig_equilibria.py`.
Every value is a recorded number (`\val...`). Each location was checked to be the same in the mobility tables at
both truncation levels of Table 2: the refinement changes the functions by less than 1e-5, far below the slopes at
these points.

| Figure / curve | Kind of change | Exact location and how it moves | Verified | Mechanism | Stated in |
|---|---|---|---|---|---|
| P3, f_Ω, κ = 0.5 (ka = 0.3) | sign change | gap 0.053a (`RotRevGapLow`). None for κ = 2, 5.7, 53. | root of the spline; the tables are converged to 1e-5 near contact | Near contact the wall reflection of the thermal disturbance of an insulator drives a rotation opposite to the creep vorticity, and it wins below this gap. For conductors the reflected rotation has the sense of the creep. | results.tex, P3 paragraph (macro replaces the earlier "about 0.05a") |
| P4, f_x(H = 3) against κ, β = 1 | sign change (reversal of the lateral drift) | κ = 2.4 (`KappaReversal`) | root in fig_mobility.py | F falls with κ, and at κ = 2.4 the creep drift β e^{-kh}(1 - kh) balances the thermophoretic drift at kh = 0.6 | results.tex, P4 paragraph |
| F against κ (Brock factor with thermal stress slip) | sign change | κ = 66 for C_h = 3, 20 for C_h = 4.5, none for C_h ≤ 1.5 (`KappaFzero`, `KappaFzeroChHigh`) | brentq on the closed form | The thermal stress slip pushes the particle toward the hot side; it dominates when the conductivity suppresses the surface gradient that drives the thermal creep | formulation.tex (Table 1 range of F); results.tex limitations; conclusion limitations |
| Benchmark f_x(H), PSL, ka = 0.2 | sign change | H = 3.97 (`BenchTrapH`), between the tabulated H = 3 and 5 | trap centre from the tables | the trap height | analysis.tex, benchmark paragraph (was "between H = 3 and 5") |
| P5, trap height, κ = 0.5 | end of the branch (trap reaches the wall) | ka ≈ 0.61 (`TrapKaMaxLow`). The other materials keep a centre up to ka = 1. | last tabulated ka with a centre | The point trap of κ = 0.5 is at kh = 0.21, and the rise with size brings the centre to the gap cut-off | results.tex P5 paragraph; conclusion |
| P6, focus rate against ka | minimum (fastest contraction) | ka = 0.12, 0.39, 0.62, 0.81 for κ = 0.5, 2, 5.7, 53, at trap gaps of 1.0, 0.6, 0.5 and 0.5 radii (`FocMinKa*`, `FocMinGap*`) | parabola through the three samples around the minimum on the 400-point dense curve | The trace is G M d ln(f_z/M)/dZ. The logarithmic slope grows as the trap nears the wall, but M itself falls, so the product peaks at a gap of half a radius to one radius. The ka of the minimum scales with the trap height of the material. | results.tex P6 paragraph (new) |
| P7(b), G_ℓ of silica against ka | onset (kink): the levitation band opens | ka = 0.11, a = 1.8 μm on the 100 μm array (`LevOpenSilica`, `LevOpenSilicaMicron`) | first ka with G_ℓ > 1.01 G_c on the dense curve | For silica f_z/M is nearly flat (N1(b)); a maximum below the trap appears only once the wall weakens the settling enough, at this size | results.tex P7 paragraph |
| N2(b), silica hot-line branch | fold (saddle-node), bistability | G/G_c = 1.22 (`FoldSilicaG`) | located on the dense f_z/M curve; the saddle and the node meet | A weak maximum of f_z/M below the trap gives two hot-line equilibria, which annihilate at the fold | results.tex N2 paragraph; abstract (Result 3); conclusion |
| N2(a), PSL hot-line branch | continuous descent to the cut-off | the node reaches the gap cut-off at G = G_ℓ = 2.38 (`TfourGlPSL`), against G_c = 0.58 | depends on the cut-off: 1.68 and 1.30 for 0.1a and 0.2a (`GlPSLGapTenth`, `GlPSLGapFifth`) | f_z/M increases monotonically toward the wall for PSL | results.tex N2 paragraph and limitations (new robustness sentence) |
| N1(c), H(1 - M) | approach to an asymptote | tends to (9/8)(1+2λ)/(1+3λ) from below; departure 6e-5 at H = 81 (`LorentzErr`) | Lorentz's reflection result | the next term of the reflection series is O(H^{-3}) in M | results.tex N1 paragraph (new) |
| C1(a), drag error against N_r | exponential decay, then plateau | 0.16, 0.26, 0.30 decades per ring at H = 1.1, 1.5, 3; plateau 1e-8 (`RateRing*`, `FloorRing*`) | exact Brenner reference | collocation/quadrature floor of the auxiliary problems | analysis.tex (new) |
| C1(b), thermal error against N | exponential decay at the bispherical rate | 0.33, 0.55, 1.18 measured against 0.27, 0.54, 1.14 decades per multipole predicted by 2 arccosh(H)/ln 10 | fitted against the prediction | ρ = H - √(H²-1) is the decay ratio of the multipoles of a sphere and its image | analysis.tex (new) |
| Square-wave heater, Z_c against kδ | monotone rise from the wall to the sinusoidal height | Z_c = (1 - F/β) tanh(Z_c + kδ). PSL: 0.44, 0.63, 0.73 for kδ = 0.2, 0.5, 1, against 0.78. κ = 0.5: 0.25, 0.55, 0.83 of its sinusoidal height. | closed form against the harmonic sum (1e-10) | the creep of a sharp step is concentrated at the step, and its cell collapses onto the wall | results.tex limitations (new eq:square); abstract Result 4; conclusion; introduction contributions |
| D1(b), hot-landing fraction of alumina against G | maximum | near G ≈ 0.45 on the 21-point grid | coarse: each point is a count over released particles, so the location is not refined; the text quotes only HotAluminaFive at G = 0.5 | as G grows the particles cross the creep cell faster and land nearer their release phase | results.tex D1 paragraph (value at G = 0.5 only) |

## Consistency review

- "about 0.05a" (P3 paragraph) is now `\valRotRevGapLow`. No other place quotes it.
- "between H = 3 and H = 5 ... between kh = 0.6 and kh = 1" (benchmark paragraph) is replaced by H = `\valBenchTrapH`.
- The heater-harmonic statement ("perturbs the trap only weakly") contradicted the square-wave result. It was
  replaced, and the conclusion's limitation bullet ("higher heater harmonics superpose") was replaced by the
  design-rule bullet.
- The levitation limit appears in the abstract, results, Table T4 and conclusion with the same value
  (`\valGlevDesignPSL` = `\valTfourGlPSL` = 2.38). The cut-off dependence is added in the results and the conclusion.
