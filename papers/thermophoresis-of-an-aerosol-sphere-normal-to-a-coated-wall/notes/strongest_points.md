# The 5 strongest points (2nd draft, Stage 2), ranked

Each point survived the referee review (`notes/referee_report.md`); every number is a recorded macro.

## 1. A coated cold wall arrests conducting particles; a bare wall never does
- Sentence: with all surface coefficients scaled consistently with the Knudsen number, a bare cold wall stops no
  particle anywhere in the (k*, Ct*) plane, whereas a low-conductivity layer, including a soot-like deposit
  (kc* = 1.5, d/a = 10), stops every conducting particle (k* ≳ 3–5) larger than about 1–2 µm at a stable gap inside the
  slip-flow range (16ℓ for k* = 10 and 78ℓ for k* = 100 at Ct* = 0.02 on the deposit).
- Evidence: Fig. `fig:regime` (325-point maps for three walls), Table `tab:equilibrium` (groups 2–3), streamlines
  `fig:stream`(b,d), Sec. 5.3.
- New: Chen & Keh (1995), Keh & Hsu (2005) and Keh & Chang (2006) treat bare walls and find monotone retardation without
  a stable position. Hovering on wall-induced phoretic flow was known only for self-propelled particles (Uspal et al.
  2015; Rohne et al. 2025).
- Why it matters: it suggests a self-limiting mechanism for the thermophoretic fouling of cooled walls (EGR coolers),
  in which the deposit itself repels further conducting particles.

## 2. The coating's effect changes sign exactly at the neutral conductivity k*(1 − Ct*) = 1
- Sentence: a coated wall accelerates particles with k*(1 − Ct*) < 1 and slows those above it; at the neutral value the
  particle and its jump layer leave the gradient undisturbed (R1 = 0), so every wall gives the same velocity at every
  separation (agreement 10⁻¹⁴).
- Evidence: Eq. `eq:iso_R1`, Figs. `fig:kp_ab`, `fig:kp`, the `fig:regime` dashed line, test
  `test_thermally_neutral_particle`; on the bare wall the maximum of U/U0 over k* passes through it at a/b = 0.639
  (Eq. `eq:refl_series`).
- New: the matched-conductivity sphere is classical in conduction (Batchelor & O'Brien 1977), but its consequence for
  wall effects in phoretic motion, and its role as a sharp switch for coated walls, has not been stated.
- Why it matters: from k* alone one can tell whether a deposit speeds up or slows down the deposition of a given
  aerosol.

## 3. A coated wall is one closed-form reflection factor; thin layers add a series resistance, thick ones saturate
- Sentence: the coating enters only through Φ(τ) = [tanh(τd*) − kc*(1 − Ctw*τ)]/[tanh(τd*) + kc*(1 + Ctw*τ)]; a thin
  layer acts as the Kapitza-type resistance d*/kc* added to the temperature jump, the effect saturates once d ≈ a, and
  far from the wall the coating first appears at O((a/b)⁴) through Ce = Ctw* + d*/kc*.
- Evidence: Eqs. `eq:Phi`, `eq:Phi_thin`, `eq:refl_series`; Figs. `fig:d_ab`, `fig:d`, `fig:ctw_ab`, `fig:map`;
  thin-coating check 1.3×10⁻⁷.
- New: earlier plane-wall analyses imposed a fixed wall condition (isothermal, insulated or far-field).
- Why it matters: real deposits are many particle radii thick, so they act through their conductivity and surface
  coefficients alone; a thin fouling layer cannot be told apart from a larger temperature jump.

## 4. Creep along the coating, not the thermal force, controls the motion and reorders the parameters
- Sentence: for k* = 10 at a/b = 0.9 the coating lowers U/U0 from 0.558 to 0.166, about 60% of it through the stronger
  creep along the coating; the particle conductivity becomes the controlling parameter (range 1.07 against 0.14 near a
  bare wall) and the wall temperature jump becomes irrelevant (0.005).
- Evidence: Fig. `fig:separation`, Table `tab:ranges`, Figs. `fig:temperature` and `fig:stream`.
- New: on a bare isothermal wall the creep comes only from the temperature jump and is weak (Chen & Keh 1995).
- Why it matters: models of fouled walls that ignore creep along the deposit misjudge the deposition rate.

## 5. A verified solution: published values, geometric convergence and an independent far field
- Sentence: the Hankel-transform collocation solution reproduces 134 published values to all printed digits, converges
  geometrically with rate c ≈ 1.9(1 − a/b)^{1/2} up to a/b = 0.99 (error below 3×10⁻⁸), and agrees with an
  independent one-reflection far-field solution to O((a/b)⁵).
- Evidence: Tables `tab:valid_02`, `tab:valid_002`, `tab:valid_kc`; Figs. `fig:convergence`, `fig:asymptotic`;
  App. `app:reflections`.
- New: no coated-wall result existed to compare with; the far-field solution supplies an independent check.
- Why it matters: it makes the parametric maps and the arrest positions reliable to the digits shown.
