# Validation findings (Stage 4, method I and the bipolar wall check)

## Passed (tests/test_solver.py, 8 tests)
- Unbounded limits are exact: Basset slip sphere (0.875 at β* = 5), Hadamard–Rybczynski (5/6), bubble (2/3).
- Rigid sphere normal to a rigid wall: Brenner's (1961) series to 1e-7 (method I) and 1e-10 (bipolar).
- Parallel mode far field: Faxén f_tt and g_rr at h/a = 10 to 2e-6; reciprocity f_tr = (4/3) g_rt to 1e-8,
  also with Brinkman bed + stress jump + slip.
- Fluid drop: torque vanishes (≈1e-15).
- Small-slip reciprocal identity d f/d(1/β*) = −∫|t_t|² dS/(6π) at h/a = 5 to 0.1%.

## Discrepancy with Faltas et al. (2021), Table 2 (slip sphere, β* = 5, normal approach)
That paper validated only the no-slip rigid-wall limit (its Table 4). Its slip values near a solid wall
(row α → ∞) differ from two independent solutions that agree with each other:

| δ = a/h | method I (Lamb + Fourier, collocation) | bipolar (exact wall, independent) | Faltas et al. 2021 |
|---|---|---|---|
| 0.2 | 1.24207 | 1.24207 | 1.240417 |
| 0.4 | 1.61724 | 1.61724 | 1.608083 |
| 0.6 | 2.27755 | 2.27755 | 2.227444 |
| 0.8 | 3.87820 | 3.87820 | 3.646187 |
| 0.9 | 6.3919  | 6.392 (4 s.f.)  | 6.052888 |

The difference grows from 0.13% at δ = 0.2 to 5.6% at δ = 0.9. The Brinkman rows of that table show the same
trend (e.g. η = 0.5, α = 10, δ = 0.9: 4.976 here vs 4.699). Both solutions reproduce Brenner exactly in the
no-slip limit and satisfy the reciprocal small-slip identity. The likely cause is under-resolution of the
2021 collocation with slip at small gaps. In the paper, Table 3 should present this as a corrected benchmark,
worded neutrally, after the author has looked at it.

## Still to do
- Parallel mode near contact: an independent check (method II bipolar m = 1; the GCB 1967 tables if the author
  has the paper). Method I gives f_tt = 1.5674, g_rr = 1.0998 at h/a = 1.5431 and f_tt = 2.1516, g_rr = 1.3877 at
  h/a = 1.1276; these are not yet checked against a source.

## Author decisions (2026-12-07)
- Approved the three creative angles in the outline.
- Approved presenting Table 3 as corrected benchmarks for Faltas et al. (2021), worded neutrally.

## Method II (focus-centred, bipolar-equivalent) — agreement and range
- Rigid wall, no slip: Brenner f_n and method-I parallel coefficients reproduced at h/a = 1.5431 and 1.1276 to
  6–7 digits (f_tt = 2.151578, g_rr = 1.387711 at h/a = 1.1276).
- Slip sphere β* = 5, rigid wall: δ = 0.6 to 12 digits vs the stream-function bipolar solution; δ = 0.9:
  6.39185; δ = 0.95: 10.5041 (N = 24, 32 agree to 5e-6).
- Default drop (κ = 1, β* = 10, α = 10, σ = 0.3, η = 1): methods I and II agree to 7 digits at h/a = 2 and 1.25
  (f_n = 1.4055454 / 2.2762062, f_t = 1.0372848 / 1.2432966). At h/a = 1.1: f_n = 2.866497, f_t = 1.351421.
- Collocation needs the mixed point set (uniform θ ∪ uniform η); a pure bipolar set aliases the interior harmonics.
- Reliable range of the full solution for the drop above the bed: ε = h/a − 1 ≳ 0.05. At ε = 0.01 the residual is
  3e-2 and memory is the limit (Fourier nodes ∝ N/√ε). Below that, use lubrication theory matched to the full
  solution (outline §4.3). f_n grows only weakly as ε → 0 (≈2.87 at ε = 0.1, ≈3.5 at ε = 0.01, not converged).

## Loads from coefficients; production settings (sweep.py)
- Force = −8π × Stokeslet coefficient; torque about the singular point = −8π (rotlet) + 8π (antisymmetric doublet),
  shifted to the centre; drop rotation = coefficient of Lamb's degree-1 rotational term. They agree with surface
  quadrature to 1e-13 (test_loads_from_coefficients_equal_quadrature) and make each solve 4–6× faster.
- Truncation: N = 24 (ε ≥ 0.5), 32 (≥ 0.1), 40 (≥ 0.05), 48 (≥ 0.03). Convergence for the default drop:
  ε = 0.05: f_n = 3.16648/3.16649/3.16653 (N = 32/40/48); ε = 0.03: 3.3073/3.3076/3.3074 (N = 40/48/56), so
  four significant figures down to ε_min = 0.03.
- Sweep started 2026-12-07 with 4 workers: 1032 solves (outline P1–P8, maps), cached in data/coeffs.
- Wavenumber panel width: 2.0 (16 Gauss nodes per panel) agrees with 0.5 to 4e-8 (f_n), 7e-10 (f_t) and 5e-7
  (rolling) at ε = 0.05, N = 40, and is 4× faster; the sweep used 0.5 for its first ~700 solves and 2.0 after.
