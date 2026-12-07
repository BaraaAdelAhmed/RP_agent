# Novelty report: skewed descent of a slip sphere toward a stress-jump porous layer

Date: 2026-12-07. Sources: OpenAlex, arXiv and Semantic Scholar (Semantic Scholar was rate-limited, HTTP 429, on some
queries) through `rp.py search`, and web search for recent work and preprints. The full texts of Faltas et al. (2021)
(the author's own PDF) and Damiano et al. (2004) (the authors' preprint at people.bu.edu) were read.

## 1. The idea in one sentence

We solve, for the first time, the non-axisymmetric (m = 1) problem of a Navier-slip sphere that translates parallel to,
and rotates about an axis parallel to, a planar interface with a semi-infinite Brinkman medium carrying the
Ochoa-Tapia–Whitaker stress-jump condition. We solve it by two independent methods (Lamb series with Hankel transforms
and collocation, and tangential bipolar coordinates). Combined with the known normal-mode resistance (Faltas et al.
2021), this gives the oblique, torque-free descent of a force-driven sphere onto a permeable bed: its path, its induced
rolling, its approach angle and its contact time.

## 2. Search log (2026-12-07)

| # | Query | Source | Relevant hits |
|---|---|---|---|
| 1 | sphere translating parallel to porous medium interface stress jump Brinkman | OA/arXiv/S2 | Richardson & Power 1996; Khabthani et al. 2012 |
| 2 | sphere moving parallel to a permeable wall Brinkman Stokes | OA/arXiv/S2 | Feng, Ganatos & Weinbaum 1998; Chou & Keh 2025 |
| 3 | slip sphere oblique motion porous interface | OA/arXiv/S2 | none relevant |
| 4 | sphere near fluid porous interface translation rotation coupling Beavers-Joseph | OA/arXiv/S2 | Khabthani et al. 2012 |
| 5 | motion of a sphere in a Stokes flow parallel to a Brinkman half space | OA/arXiv/S2 | **Damiano et al. 2004** |
| 6 | spherical particle translating parallel to porous interface stress jump condition | OA/arXiv/S2 | Richardson & Power 1996; Khabthani 2012 |
| 7 | slip sphere parallel to plane interface porous medium collocation | OA/arXiv/S2 | none new |
| 8 | rotation of a sphere about an axis parallel to a porous wall Brinkman | OA/arXiv/S2 | Chou & Keh 2025 (rigid walls) |
| 9 | particle near a permeable membrane hydrodynamic resistance parallel motion | OA/arXiv/S2 | none relevant |
| 10 | sphere settling obliquely toward porous bed trajectory low Reynolds | OA/arXiv/S2 | none relevant |
| 11 | Ochoa-Tapia Whitaker stress jump sphere particle Stokes | OA/arXiv/S2 | stress jump on porous spheres and shells only |
| 12 | nanoparticle motion near glycocalyx endothelial surface layer Brinkman sphere | OA/arXiv/S2 | none new |
| 13 | non-axisymmetric motion of a particle near a Brinkman interface (`--year-from 2023`) | OA/arXiv/S2 | none relevant |
| 14 | sphere translating parallel to porous interface slip (`--year-from 2023`) | OA/arXiv/S2 | none relevant |
| 15 | particle deposition on porous filter cake hydrodynamic resistance sphere approach angle | OA/arXiv/S2 | none relevant |
| 16 | hydrodynamic force resisting the approach of a sphere to a plane permeable wall | OA/arXiv | Goren 1979 |
| 17 | departure of a sphere from contact with a permeable membrane | OA/arXiv | Nir 1981 |
| 18 | slow motion of a sphere parallel to a plane wall (Goldman, Cox & Brenner; O'Neill) | OA/arXiv | GCB 1967 I and II; Lee & Leal 1980 |
| 19 | Migration of a porous spherical particle in the presence of a non-deformable interface | OA | Faltas et al. 2025 |
| 20 | Motion of nanobeads proximate to plasma membranes (Broday) | OA + 2021 reference list | Broday 2002 |
| 21 | momentum transfer at the boundary between a porous medium and a homogeneous fluid | OA | Ochoa-Tapia & Whitaker 1995; Valdés-Parada et al. 2009 |
| W1 | sphere translating parallel to Brinkman porous interface stress jump slip collocation Faltas Sherief | Web (extended) | only the axisymmetric 2021 paper and the 2025 porous-particle paper |
| W2 | "parallel" motion sphere "porous half-space"/"Brinkman half-space" translation rotation 2022–2025 | Web (extended) | Damiano 2004 only |
| W3 | sphere moving parallel to fluid–porous interface, OTW stress jump, translation–rotation coupling, 2024–2026 | Web (extended) | no match |
| W4 | particle trajectory oblique approach permeable wall finite contact time lubrication | Web | Ramon et al. 2013; Rebouças & Loewenberg 2021 (normal approach only) |

## 3. Closest prior work

| Reference | What it does | How this idea differs |
|---|---|---|
| Damiano, Long, El-Khatib & Stace, JFM 500 (2004) `\cite{damiano2004motion}` | **Parallel translation, rotation and shear** of a sphere near a Brinkman half-space. Lamb-type series in the fluid and Hankel transforms in the Brinkman medium. Also covers the free neutrally buoyant sphere. | Continuous stress (no stress jump) and μ_e = μ (no viscosity ratio). No-slip sphere. **Only asymptotically small permeability** (√k/a ≪ 1, from leading-order recursions). No oblique or force-driven trajectory and no approach to contact. We add σ, γ = μ_e/μ, slip, the full permeability range, two exact methods, and the trajectory problem. |
| Faltas, Sherief, Allam & Ahmed, EJMB 90 (2021) `\cite{faltas2021axisymmetric}` | Normal translation and rotation about the normal axis of a slip sphere near a Brinkman stress-jump interface, by collocation. | The axisymmetric (m = 0) part only. We reuse its f_n and add the coupled m = 1 block. |
| Broday, Bull. Math. Biol. 64 (2002) `\cite{broday2002motion}` | Sphere translating parallel to an interface between two Brinkman media, by a boundary integral method. | Normal velocity forced to vanish at the interface (justified only as α → ∞). No stress jump, no slip, no trajectory. |
| Khabthani, Sellier, Elasmi & Feuillebois, JFM 713 (2012) `\cite{khabthani2012motion}` | Solid particle moving in shear flow along a **Darcy** slab with the Beavers–Joseph slip condition. Friction factors computed with an indirect boundary integral method. | Stokes–Darcy with Beavers–Joseph, not Brinkman with a stress jump. No-slip particle. No oblique descent or approach to contact. |
| O'Neill & Bhatt, QJMAM 44 (1991) `\cite{oneill1991slow}` | Sphere near a naturally permeable (Beavers–Joseph) surface at small permeability, bispherical coordinates. | Axisymmetric motions only, Darcy medium, no-slip sphere. |
| Goldman, Cox & Brenner, CES 22 (1967) `\cite{goldman1967slow}` | Exact bipolar solution for a sphere moving parallel to a rigid wall, with lubrication asymptotics. | The impermeable no-slip limit. It is our validation case and the template for our bipolar method. |
| Lee & Leal, JFM 98 (1980) `\cite{lee1980motion}` | Exact bipolar solution for arbitrary motion near a fluid–fluid interface. Rotation reverses for some viscosity ratios. | Fluid–fluid interface only. Motivates the rolling-reversal question for a porous interface. |
| Goren (1979); Nir (1981); Ramon et al., PoF (2013); Rebouças & Loewenberg, JFM (2021) | Normal approach to a permeable wall or membrane. Permeability removes the lubrication singularity, so contact occurs in finite time. | All are **normal approach** with Darcy- or membrane-type permeability. None has a Brinkman layer with a stress jump, tangential motion or an oblique path. **A finite contact time is therefore not new in itself.** What is new is its dependence on (α, γ, σ, slip) and the oblique path into contact. |
| Feng, Ganatos & Weinbaum, JFM 375 (1998); Chou & Keh, Fluids (2025) | Sphere *embedded in* a Brinkman medium near walls; composite sphere parallel to rigid walls. | Different geometry: no fluid–porous interface. |
| Faltas et al., EJMB (2025); Richardson & Power (1996) | Porous particle near a fluid–fluid plane interface. | The particle is porous and the interface is fluid–fluid. |

All of these are in `references.bib`.

## 4. Verdict

**Novel**, with moderate-to-high confidence (about 75–80 %).

- Parallel (m = 1) resistance near a Brinkman half-space with a stress jump, a viscosity ratio and a slip sphere, over
  the full permeability range: no prior solution found. The nearest work (Damiano et al. 2004) is no-slip, has no stress
  jump, sets μ_e = μ and is asymptotic in small permeability.
- Oblique, force-driven descent onto a Brinkman bed, with induced rolling and approach angle: no prior work found, for
  any permeable-wall model.
- Finite contact time near a permeable boundary: **already known** for Darcy and membrane walls in normal approach
  (Goren 1979; Ramon et al. 2013). It must be presented as quantification and extension, not as a discovery. The
  idea doc's "critical permeability" for the switch to finite contact time probably does not exist as a sharp threshold:
  any finite permeability should give finite contact time. The real result is a crossover gap δ*(α, γ, σ) below which the
  permeable-wall scaling takes over, and how the contact time scales with α. This reframing is recommended.

Why not higher confidence: these databases index regional journals (where many stress-jump sphere papers appear)
incompletely, and full texts behind paywalls could not be checked. A 2025 paper by the same group (Faltas et al. 2025) is
axisymmetric as far as its abstract shows; please confirm. Ask co-authors Faltas and Sherief whether any group
member has a parallel-mode stress-jump manuscript in preparation.

## 5. Strong point

**The first exact solution of the coupled translation–rotation problem for a slip sphere near a stress-jump Brinkman
interface, computed by two independent methods, turns the known normal-mode result into a full description of how a
particle settles obliquely onto a permeable bed: where it lands, at what angle, whether it rolls forward or backward,
and how long contact takes.**

Contribution bullets (end of the Introduction):
- Exact resistance coefficients f_tt, f_tr, g_rt and g_rr for a Navier-slip sphere moving parallel to a semi-infinite
  Brinkman medium with the Ochoa-Tapia–Whitaker stress jump. Obtained by Lamb series with Hankel transforms and
  collocation, and independently in tangential bipolar coordinates. Tabulated to four significant figures, checked
  against Goldman, Cox & Brenner (impermeable limit), Damiano et al. (small permeability, σ = 0, γ = 1) and the
  reciprocal theorem.
- Near-contact asymptotics of the tangential block for a stress-jump Brinkman wall. These identify the crossover gap
  where the permeable layer weakens the logarithmic lubrication singularity of sliding and rolling.
- The torque-free oblique descent under a constant force: trajectories, final approach angle, the effective sliding
  friction tan θ_c, and contact time as a function of α, γ, σ and λ.
- A map of the rolling direction (forward or reversed) of the descending sphere on the permeability and stress-jump
  plane.

## 6. Reviewer risks and answers

1. **"Incremental over Damiano et al. (2004)."** Our answer: they treat only √k/a ≪ 1, no stress jump, μ_e = μ and
   no slip. We add four physical ingredients, an exact solution over the full range, and the trajectory problem. Show
   one figure in which Damiano's asymptotics fail at moderate α.
2. **"The stress-jump coefficient is poorly known."** Use the range −1 ≤ σ ≤ 1 (Ochoa-Tapia & Whitaker 1995;
   Valdés-Parada et al. 2009) and show which conclusions are robust to σ.
3. **"Continuum Brinkman breaks down when the gap is smaller than the pore size √k."** State clearly where the model
   is valid (gap ≫ pore scale). Report contact times as times to reach a small cut-off gap, and show how sensitive they
   are to the cut-off.
4. **"Collocation is inaccurate at small gaps."** The independent bipolar solution, convergence tables and
   reciprocity checks answer this.
5. **"Finite contact time near permeable walls is known."** Cite Goren, Nir and Ramon et al. explicitly, and frame the
   result as its extension to stress-jump Brinkman beds and oblique approach.
6. **Neglected effects** (inertia, Brownian motion, interface deformation, particle penetration into the layer, finite
   layer thickness): list them in the limitations and leave finite thickness H to future work.

## Note on notation and sign convention

Adopt the 2021 paper's interface condition τ_zρ − τ′_zρ = (μσ/√K) q_ρ, where σ is the stress-jump coefficient and the
unprimed quantities are on the fluid side. The idea doc wrote the jump with the opposite orientation, so align the sign
with the 2021 paper so that f_n can be reused directly. Slip parameter: β* = aβ/μ, as in the 2021 paper (β* → ∞ is no
slip).

---

## Addendum (2026-12-07): proposed droplet extension, with new search results

### Extra searches
| # | Query | Source | Relevant hits |
|---|---|---|---|
| 22 | viscous droplet moving near a porous medium interface Brinkman | OA/arXiv | none (drops *embedded in* porous media only) |
| 23 | fluid sphere translating toward a permeable wall Stokes flow | OA/arXiv | none |
| 24 | droplet approaching porous surface creeping flow drag | OA/arXiv | none |
| 25 | spherical droplet parallel to a plane interface creeping motion | OA/arXiv | none relevant |
| 26 | fluid sphere near a fluid-porous interface stress jump | OA/arXiv | **Faltas, Ashmawy et al. 2026 (Chin. J. Phys.)** |
| 27 | liquid drop near Brinkman half-space translation | OA/arXiv | none |
| 28 | droplet with slip interface Stokes flow near wall | OA/arXiv | interfacial-slip drops in unbounded flow only |
| 29 | droplet motion near porous wall lubrication finite time drainage (`--year-from 2023`) | OA/arXiv | none |
| W5 | viscous droplet / fluid sphere near Brinkman porous interface stress jump (Faltas, Sherief, Saad) | Web (extended) | only solid or porous particles |
| W6 | "Rectilinear and rotary oscillations of a porous sphere near a Brinkman half-space" | Web | listing says **axisymmetric** oscillations |
| 30–33 | droplet near / parallel to a wall, slip droplet | OA | Shapira & Haber 1990 (drop near a wall, used for validation) |

### New closest work found
- **Faltas, Ashmawy, Mahrous, Ragab et al. (2026), Chin. J. Phys. `\cite{faltas2026rectilinear}`.** Rectilinear and rotary
  oscillations of a porous sphere near a Brinkman half-space with a stress jump. According to the ScienceDirect listing
  the motions are **axisymmetric**, so this is not a parallel-mode solution. It does tighten the normal-mode
  literature, and it must be cited.
- (The author's on-hold project on oscillating soft particles is excluded from this paper at the author's request,
  2026-12-07. If it is published first, revisit the overlap.)

### Droplet: what the search says
No solution was found for a **viscous droplet** (or a bubble) near a fluid–porous (Brinkman, Darcy or stress-jump)
interface, in either the normal or the parallel mode. Replacing the particle with a drop therefore makes **both** modes
new, not just the parallel one.

### Recommended form: a "slip droplet" (a viscous drop with Navier slip at its interface)
Interior viscosity μ_i, viscosity ratio κ = μ_i/μ, interfacial slip coefficient β*. Spherical shape (small capillary
number). One model that contains every classical particle:
- κ → ∞: slip solid sphere (the original idea; recovers Faltas et al. 2021 for the normal mode);
- β* → ∞ (no interfacial slip): clean Hadamard–Rybczynski drop;
- κ → 0: spherical bubble; κ → ∞ with β* → ∞: no-slip solid.

New physics: two separate mechanisms weaken the near-contact (lubrication) resistance, namely **interface mobility**
(the drop) and **wall permeability** (the porous layer). The paper can show which one controls the approach, contact
time and sliding/rolling of the drop, and whether their effects add. A torque-free drop "rolls" through its rigid
internal rotation mode, so the rolling-direction question carries over. Applications become stronger: oil droplets on
oil–water separation membranes, emulsion droplets on filter cakes and porous beds, droplets on mucus or biofilm layers.

New strong point (if adopted): **the first exact resistance of a slip droplet near a stress-jump Brinkman interface, in
both normal and parallel modes, which shows how interface mobility and wall permeability compete in controlling oblique
deposition of drops, bubbles and particles onto porous beds.**

Extra risks:
1. Deformation: a spherical drop needs Ca ≪ δ near contact. State this limit and keep contact-time results above a
   cut-off gap.
2. Workload: interior Lamb coefficients in both modes. The normal mode must now be computed rather than reused. The
   bipolar formulation for a drop (Lee & Leal type with an interior flow) is the heaviest piece.
3. Validation adds Hadamard–Rybczynski (unbounded), Shapira & Haber (1990; drop near a rigid wall), and the
   κ → ∞ reduction to Faltas et al. (2021).

---

## Final decision (2026-12-07, approved by the author: "lets go with the slip droplet")

**Idea (final).** The exact resistance of a spherical **slip droplet** (viscosity ratio κ = μ_i/μ, interfacial Navier
slip β*) moving obliquely near a semi-infinite Brinkman medium with the Ochoa-Tapia–Whitaker stress jump, in both
the normal (m = 0) and the parallel, translation–rotation-coupled (m = 1) modes. Applied to the torque-free oblique
descent of a force-driven drop, bubble or particle onto a permeable bed. Solved by two independent methods over the
**full** parameter range:
(i) Lamb series inside and outside the drop, Hankel transforms and boundary collocation;
(ii) a bipolar-coordinate solution, inside and outside the drop, for the clear-fluid region, coupled to a
Hankel-transform Brinkman field across the plane interface.

**Verdict: Novel** (moderate-to-high confidence, about 80 %). No solution for a droplet or bubble near any fluid–porous
interface was found, in either mode. The slip-solid limit (κ → ∞) of the parallel mode is also new relative to
Damiano et al. (2004).

**Strong point.** The first exact resistance of a slip droplet near a stress-jump Brinkman interface, in both normal and
parallel modes and by two independent methods. It shows how interface mobility and wall permeability compete in
controlling the oblique deposition of drops, bubbles and particles onto porous beds.

Contribution bullets:
- Exact normal and coupled tangential resistance coefficients (f_n, f_tt, f_tr, g_rt, g_rr) of a slip droplet near a
  stress-jump Brinkman half-space for all κ, β*, α, γ, σ. Computed by collocation and by a bipolar–Hankel method that
  agree to four significant figures. Reduce to Faltas et al. (2021) as κ → ∞, to Goldman, Cox & Brenner (1967) for an
  impermeable wall, and to Hadamard–Rybczynski far from the wall.
- Near-contact asymptotics showing how drop mobility and layer permeability each weaken the lubrication singularities,
  and the crossover gap at which each takes over.
- The torque-free oblique descent: trajectories, final approach angle, effective sliding friction and contact time
  across the particle types bubble, drop, slip solid and no-slip solid.
- The rolling direction of the drop's internal rigid-rotation mode, mapped on the permeability–stress-jump plane.
