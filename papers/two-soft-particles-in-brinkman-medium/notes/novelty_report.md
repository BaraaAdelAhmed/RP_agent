# Novelty report

Project: `two-soft-particles-in-brinkman-medium`
Date of search: 2026-11-30
Source material: author's manuscript `inputs/Main_G3.tex` (= `inputs/2026_Two_Soft_in_Porous_AS.pdf`), 11 figures in `figures/`, `inputs/ref_user.bib`.

## 1. The idea in one sentence

An exact semi-analytical (separation of variables + boundary collocation) solution for the steady axisymmetric
creeping translation of two coaxial soft particles (impermeable hydrophobic slip core + Brinkman porous shell) embedded in an
unbounded Brinkman porous medium, with the Brinkman–Brinkman tangential stress jump of Ahmadi, Cortez and Fujioka (2017)
at each porous–porous shell interface, together with two exact closed-form drag formulas (one from the shell
coefficients, one from a new Brinkman drag theorem for a two-particle system) and the drag on an isolated soft sphere
as normalisation.

## 2. Search log (2026-11-30)

`rp.py search` (OpenAlex + arXiv; Semantic Scholar was rate-limited, HTTP 429) and WebSearch. Raw outputs in `notes/search/q*.txt`.

| # | Query | Source | Filter |
|---|---|---|---|
| 1 | two coaxial soft spherical particles Brinkman porous medium | OpenAlex, arXiv | – |
| 2 | composite sphere solid core porous shell embedded in porous medium creeping flow | OpenAlex, arXiv | – |
| 3 | stress jump condition interface between two porous media Brinkman | OpenAlex, arXiv | – |
| 4 | two spheres translating in Brinkman medium slip collocation | OpenAlex, arXiv | – |
| 5 | porous sphere embedded in another porous medium Brinkman flow | OpenAlex, arXiv | – |
| 6 | soft particle hydrophobic core stress jump drag | OpenAlex, arXiv | – |
| 7 | hydrodynamic interaction two porous spheres boundary collocation axisymmetric | OpenAlex, arXiv | – |
| 8 | spherical particle with slip in Brinkman porous medium drag | OpenAlex, arXiv | – |
| 9 | Ahmadi Cortez Fujioka boundary integral interface two porous media | OpenAlex, arXiv | – |
| 10 | swarm soft particles cell model stress jump Brinkman | OpenAlex, arXiv | – |
| 11 | soft particle Brinkman porous medium stress jump | OpenAlex, arXiv | year ≥ 2023 |
| 12 | two soft spheres hydrophobic core clear fluid stress jump | OpenAlex, arXiv | year ≥ 2023 |
| 13 | Boundary integral formulation for flows containing an interface between two porous media | OpenAlex | – |
| 14 | motion of two composite spheres translating axisymmetric soft particles Keh | OpenAlex, arXiv | – |
| 15 | Stimson Jeffery motion of two spheres in a viscous fluid | OpenAlex, arXiv | – |
| 16 | hydrogel colloid pair hydrodynamic interaction porous shell particles in a gel | OpenAlex, arXiv | year ≥ 2023 |
| 17 | soft particle translating in porous medium Brinkman exterior drag | OpenAlex, arXiv | year ≥ 2022 |
| 18 | Kozeny Carman permeability porosity relation | OpenAlex, arXiv | – |
| W1 | two soft spherical particles porous medium Brinkman stress jump hydrophobic core 2026 | WebSearch (extended) | – |
| W2 | composite spheres solid core porous layer translating in Brinkman medium interaction collocation stress jump porous-porous interface | WebSearch | – |

## 3. Closest prior work

| Citation (key) | What it does | Precise difference from this work |
|---|---|---|
| Aamer et al. 2025, Phys. Fluids 37, 113117 (`aamer2025hydrophobic`) | Two coaxial soft particles with hydrophobic slip cores, Ochoa-Tapia–Whitaker stress jump, in a **clear Stokes fluid**; collocation | Exterior is Stokes ($E^4\psi=0$, algebraic modes); here exterior is Brinkman ($E^2(E^2-\alpha_3^2)\psi=0$, modified-Bessel modes), the interface condition is Brinkman–Brinkman (Ahmadi et al.), the drag formula $F=4\pi\mu B$ no longer holds and is replaced by new exact formulas. The 2025 paper is recovered as $\alpha_3\to0$. |
| El-Sapa, Saad & Faltas 2018, Eur. J. Mech. B 67 (`elsapa2018axisymmetric`) | Two coaxial **solid slip spheres** in a Brinkman medium; collocation | No porous shells, no interfaces, no stress jump; recovered here as $b_k\to a_k$ (or homogeneous limit). |
| Grosan, Postelnicu & Pop 2009, TiPM (`grosan2009brinkman`); Deo & Gupta 2010 (`deo2010drag`); Yadav & Deo 2012 (`yadav2012stokes`) | **Single** porous sphere (or spheroid) embedded in another porous medium, continuous velocity and stress | Single particle, no core, no stress jump, no interaction; recovered here as $\delta\to0$, $a_k\to0$, $\xi=0$. |
| Ahmadi, Cortez & Fujioka 2017, JFM 816 (`ahmadi2017boundary`) | Derives Brinkman–Brinkman stress-jump condition; boundary-integral method for planar/general interfaces | Supplies the interface condition; does not treat spherical soft particles, slip cores, or two-particle interaction. |
| Chen 1998, Phys. Fluids 10 (`chen1998axisymmetric`) | Axisymmetric motion of multiple composite spheres (core + permeable shell) in a **clear fluid** | Clear exterior, no slip core, no stress jump. |
| Chou & Keh 2024, Molecules (`chou2024axisymmetric`) | **Rotation** of coaxial soft spheres in clear fluid; collocation | Rotation, clear fluid, continuous stress. |
| Saad & Faltas 2025, ZAMP (`saad2025two`) | Two rigid spheres in a Brinkman **micropolar** medium | Rigid no-slip particles, no shells, no interfaces. |
| El-Sapa 2026, Mathematics (`elsapa2026slow`) | **Single** soft sphere in unbounded micropolar fluid with stress jump | Single particle, clear (micropolar) exterior. |
| Faltas et al. 2021, Eur. J. Mech. B (`faltas2021axisymmetric`) | Slip sphere near a planar Brinkman interface with stress jump | Solid sphere and planar interface, not soft particles in a Brinkman medium. |
| Yadav et al. 2010, Acta Mech. (`yadav2010hydrodynamic`) | Cell model of core–shell particles with stress jump | Cell model (no pair interaction), clear-fluid/porous jump. |

Further background added: Brinkman 1949, Ochoa-Tapia & Whitaker 1995 I & II, Chandesris & Jamet 2006, Stimson & Jeffery 1926,
Gluckman et al. 1971, Ganatos et al. 1980, Happel & Brenner, Payne & Pell 1960, Nield & Bejan 2017, Carman (reprint 1997),
Tan & Pillai 2009, Albalawi et al. 2023, Algatheem et al. 2025, Yao et al. 2018, Chen & Keh 2024, Chou & Keh 2025.

## 4. Verdict

**Novel**, confidence moderate-to-high (about 85%). No published work was found that treats two (or more) soft particles
(core + shell) embedded in a Brinkman medium, nor any that applies the Ahmadi et al. Brinkman–Brinkman stress jump to
spherical soft particles; WebSearch W2 independently reached the same conclusion. The configuration is a direct
extension of the authors' own clear-fluid paper (Aamer et al. 2025), so a reviewer will judge whether the extension
brings new physics, not only new algebra (see §6). Residual risk: theses or conference papers in Arabic/Chinese-language
venues, and papers in press, are not well indexed.

## 5. The strong point

The work gives the first exact treatment of hydrodynamic interaction between two soft particles inside a porous
matrix, where the matrix permeability screens the interaction through Bessel-decaying modes, and the porous–porous
stress jump changes sign with the permeability contrast; it also supplies an exact Brinkman drag theorem that makes the
drag independent of cross-term series.

Contribution bullets:
- A complete semi-analytical solution (separation of variables in two spherical frames + boundary collocation,
  $12N\times12N$ system) for two coaxial soft particles with hydrophobic slip cores in an unbounded Brinkman medium, with the
  Brinkman–Brinkman stress jump of Ahmadi et al. at both shell interfaces.
- Two exact, independent closed-form drag expressions: one from the $n=2$ shell coefficients alone, and one from a new
  Brinkman drag theorem for a two-particle system that reduces to El-Sapa et al.'s solid-sphere result; together they give
  an internal check of the code. Plus the closed-form $6\times6$ drag of an isolated soft sphere used for normalisation.
- Validation against Stimson–Jeffery, El-Sapa et al., and the clear-fluid limit of Aamer et al., with a documented
  convergence study up to $\delta=0.999$.
- A parametric study of separation, exterior permeability, stress-jump coefficient, core size, size ratio, core slip and
  viscosity ratio, with Kozeny–Carman porosity closure, for co- and counter-directional motion, and the flow structure
  (streamlines, speed contours).

## 6. Reviewer risks and answers

1. "Incremental over Aamer et al. 2025." Answer: the exterior operator, the decaying modes, the pressure field, the
   interface law, and the drag formula all change; new physics is the screening of interaction by $\alpha_3$ and the sign
   change of the effective jump with permeability contrast ($\xi_k^*\propto\sqrt{\eta_k}\hat\alpha_k-\hat\alpha_3$). The
   discussion must foreground these.
2. "$\xi$ is uncalibrated." Answer: treated parametrically within $O(1)$ ranges as in Ahmadi et al.; the admissible
   interval (positive drag, well-conditioned system) is stated.
3. "Effective viscosity $\mu_k=\mu_f/\phi_k$ is one of several choices." Answer: adopted following Ahmadi et al. and
   Chandesris & Jamet; state as assumption with justification.
4. "Kozeny–Carman closure with $\gamma_{KC}=0.05$ is arbitrary." Answer: justify the porosity range it produces; note η₁ is
   varied independently in one figure.
5. "Convergence near contact." Answer: Table of convergence to $\delta=0.999$ and error figure.
6. Consistency issues spotted in the manuscript that must be checked in the drafting stage (not novelty issues):
   Method 1 vs Method 2 drag formulas use $\tfrac12 B_2^{(k)}$ vs $B_2^{(k)}$ and should be reconciled numerically;
   the captions of the two streamline figures (P and N) are identical although N should be counter-directional;
   the velocity-contour caption refers to `fig:streamlines_geometry` (undefined label) and lists a geometry for panel (a)
   that differs from the streamline figure.
