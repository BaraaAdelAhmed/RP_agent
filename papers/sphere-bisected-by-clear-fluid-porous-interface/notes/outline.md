# Outline: sphere bisected by a permeable clear-fluid/porous interface

## Dimensionless parameters (with planned ranges)
- alpha = a / sqrt(K mu_e / mu): permeability (Brinkman) parameter. Range 0.01–100 (Stokes-like to Darcy-like).
- lambda = mu_e / mu: ratio of effective to fluid viscosity. Range 0.5–5; lambda = 1 is the classical choice.
  Breugem (2007) gives lambda < 1 for low porosity, and the 1/phi estimate gives lambda > 1.
- beta = beta_hat a / mu: dimensionless Basset slip coefficient. The dimensional coefficient beta_hat is the same on
  both halves, so in porous-medium stress units it is beta/lambda. Range 0.1–1000 plus the no-slip limit
  beta -> infinity, and beta = 0 for perfect slip.
- beta_s: Ochoa-Tapia–Whitaker stress-jump coefficient. Range -1 to 1, with beta_s = 0 meaning continuity of
  tangential stress.
Coordinates: origin at the sphere centre, z-axis normal to the interface, pointing into the porous medium (z > 0);
the clear fluid occupies z < 0.

## Section structure (at most three subsections each)

### Abstract (guide bullets plus a commented draft paragraph)

### 1. Introduction (guide points only, written by the authors)
1.1 Particles at fluid–porous boundaries: motivation. Colloids, drug carriers and bacteria entering gels, biofilms,
    mucus, tissue, sediment beds and filter cakes; the Brinkman description and its interface conditions
    (Brinkman 1949; Ochoa-Tapia & Whitaker 1995).
1.2 Related work, grouped by theme:
    (i) spheres straddling free surfaces and fluid–fluid interfaces (O'Neill et al. 1986; Danov et al. 2000;
        Pozrikidis 2007; Dörr et al. 2016; Zhou et al. 2022);
    (ii) the author group's straddling-sphere series (Saad & Faltas 2020; Faltas et al. 2021 JFE; Faltas et al.
         2026);
    (iii) spheres near porous half-spaces and slabs (Damiano et al. 2004; Khabthani et al. 2012; Faltas et al.
          2021 EJMB; Faltas et al. 2025).
    Gap: no study of a particle crossing a permeable fluid–porous interface.
1.3 Contributions (the bullets from the novelty report) and the paper's organisation.

### 2. Problem Formulation: a Slip Sphere Bisected by a Stokes–Brinkman Interface
2.1 Geometry, media and governing equations
    - Half-immersed sphere; Stokes equations in z < 0; Brinkman equations (with mu_e) in z > 0.
    - Assumptions stated in prose with justifications: low Reynolds number; quasi-steady motion; rigid, isotropic and
      homogeneous matrix; sqrt(K) much smaller than a; flat interface through the centre, which a rigid matrix makes
      exact for a non-material interface; the particle is not obstructed by the matrix (as in Faltas et al. 2021).
    - Nondimensionalisation and a table of notation.
2.2 Boundary conditions on the sphere and interface conditions
    - Impenetrability and Basset slip on both hemispheres, with the same beta_hat.
    - On z = 0, r > 1: continuity of all three velocity components; continuity of normal stress; the OTW tangential
      stress jump.
    - Decay at infinity. Discussion of the contact circle: there is no fluid–fluid contact line, and the local corner
      (wedge) analysis of the two-medium corner on the sphere gives a finite force for any beta.
2.3 Resistance matrix, symmetries and the four canonical problems
    - Transverse isotropy about the interface normal leads to five scalars:
      K_n^t (translation normal to the interface), K_p^t (translation parallel), K_n^r (rotation about the normal),
      K_p^r (rotation about an in-plane axis), K^c (the translation–rotation coupling).
    - Symmetry and positive definiteness of the matrix (Lorentz reciprocal theorem); mobilities; generalised
      Stokes–Einstein relation.
    - Why the problem is hard: separation of variables fails on z = 0 because r^n and k_n(alpha r) modes cannot be
      matched term by term. This leads into the hybrid method.

### 3. Analysis: Hybrid Spherical–Hankel Representation and Collocation
3.1 General solutions in the two half-spaces
    - Clear fluid: Lamb's general solution (spherical singular harmonics) plus a Hankel-transform (cylindrical)
      solution that is regular in z < 0.
    - Porous medium: the Brinkman analogue (modified spherical Bessel functions k_n(alpha r)) plus a Hankel-transform
      Brinkman solution.
    - Axisymmetric problems (normal translation, swirl rotation) in stream-function and swirl form; asymmetric
      problems with the cos(phi) and sin(phi) dependence of O'Neill et al.
3.2 Exact satisfaction of the interface conditions
    - The Hankel transforms of the spherical modes on z = 0 are written in closed form.
    - The interface conditions give the transform amplitudes as linear functionals of the series coefficients, so
      every mode then satisfies the interface conditions identically.
    - Full derivation in Appendix A.
3.3 Collocation on the bisected sphere, forces, torques and the algorithm
    - Collocation points on both hemispheres (avoiding the equator); the linear system; force and torque from the
      Stokeslet and rotlet coefficients of each medium (the contribution of each half is reported separately).
    - Algorithm environment; cost; convergence in the truncation N.
    - Independent check: a least-squares variant (interface imposed by collocation on a mapped ray) for the
      axisymmetric cases.
    - Limiting regimes:
      - alpha -> 0 with lambda = 1 and beta_s = 0 gives the unbounded slip sphere (Basset);
      - both sides porous gives the unbounded Brinkman sphere, F = 6 pi lambda (1 + alpha + alpha^2/3) for no slip;
      - alpha >> 1 gives a Darcy-limit asymptotic estimate built from Brinkman boundary layers of thickness 1/alpha;
      - beta -> 0 gives perfect slip.

### 4. Results and Discussion
4.1 Numerical setup, convergence and validation
    - Parameter table (booktabs).
    - Convergence table in N for all five coefficients.
    - Validation table against the exact limits (4–6 digits).
    - Comparison figure against the impermeable free-surface results (O'Neill et al. 1986; Faltas et al. 2021),
      showing what interface permeability changes. The baselines are fair because they share the geometry and slip
      law.
4.2 Resistance coefficients: effects of permeability, viscosity ratio, slip and stress jump (parametric figures
    P1–P6 below).
4.3 Translation–rotation coupling, mobilities, flow structure and physical insights
    - Coupling and mobility figures; streamlines; energy budget; half-sum rule; limitations (flat interface, 90 deg
      immersion only, the Brinkman model at pore scale) and sensitivity to beta_s.

### 5. Conclusion (guide bullets)

### Appendices
- A: Hankel transforms of the spherical Stokes and Brinkman modes; the interface algebra.
- B: Force and torque formulae.
- C: Local corner analysis at the contact circle.

## Figures and tables

Non-parametric figures:
- **F1 Schematic.** A cut-away isometric view of a sphere half in clear fluid and half in a textured porous bed; the
  translation and rotation vectors; labels for a, K and mu_e. No boundary conditions shown.
- **F2 Validation.** K_n^t and K_p^t against alpha. Overlays the unbounded Stokes sphere (lambda = 1, alpha -> 0),
  the unbounded Brinkman sphere, the large-alpha asymptotic estimate, and markers for the impermeable free-surface
  results (O'Neill et al. 1986; Faltas et al. 2021).
  Claim: the solver reproduces the exact limits, and permeability of the interface changes the drag by a
  quantifiable amount.
- **F3 Streamlines.** Normal translation (axisymmetric), four panels: alpha = 0.1, 1, 5, 20 (lambda = 1, beta = 10,
  beta_s = 0); the interface is marked and the fluid crossing it is visible.
  Claim: the porous side confines the disturbance to a layer of thickness about 1/alpha, which drives the fluid
  through the interface.
- **T1** Parameters. **T2** Convergence. **T3** Limits. **T4** Resistance and mobility values for selected
  (alpha, beta) pairs, in the style of O'Neill et al. Table II.

Parametric figures. Curves are chosen to stay distinct and are checked with `rp.py curves`. Each figure has two
panels, (a) no-slip and (b) beta = 1, unless stated otherwise.
- **P1** K_n^t against alpha (0.01–100, log scale), curves lambda = 0.5, 1, 2, 5; beta_s = 0.
  Claim: the drag rises from Stokes to Darcy scaling (alpha^2), and lambda controls the porous half's share.
- **P2** K_n^t and K_p^t against beta (0.1–1000, log scale), curves alpha = 0.1, 1, 3, 10.
  Claim: the limit beta -> infinity stays finite, unlike O'Neill's logarithmic divergence.
- **P3** K_p^t against alpha, curves beta_s = -1, -0.5, 0, 0.5, 1.
  Claim: the stress jump matters at moderate alpha and fades at both ends.
- **P4** K_p^r (in-plane rotation) against alpha, curves lambda = 0.5, 1, 2, 5.
- **P5** K_n^r (rotation about the normal) against beta, curves alpha = 0.1, 1, 3, 10.
  Claim: compares with the exact half-sum of the Stokes and Brinkman rotlets.
- **P6** Coupling K^c against alpha, curves lambda = 0.5, 1, 2, 5, panels for beta_s.
  Claim: the coupling is zero at alpha -> 0 with lambda = 1, peaks at an intermediate alpha, and may change sign.
- **P7** Mobilities: the diffusivity anisotropy D_n/D_p against alpha, curves beta = 0.1, 1, 10, infinity.
  Claim: permeability makes crossing (normal) diffusion relatively harder or easier.
- **P8** The fraction of the force carried by the porous hemisphere against alpha, curves lambda.

## Creative angles (§5b), for approval
1. **Half-sum rule and correction.** Test the simple estimate
   K ~ (1/2)(K_Stokes,unbounded + K_Brinkman,unbounded) for each coefficient. Map its error over (alpha, lambda) and
   derive the leading correction from the interface coupling. If the correction collapses on a similarity variable
   (for example alpha/(1 + alpha) or lambda alpha), the result is a closed-form engineering formula with a stated
   accuracy.
2. **Dissipation budget.** By the reciprocal theorem, force times velocity equals total dissipation. Split it into
   viscous dissipation in the clear fluid, viscous dissipation (mu_e) and Darcy dissipation in the porous medium, and
   slip dissipation on the surface. Plot the shares against alpha to explain where the drag comes from and why the
   coupling peaks.
3. **Interface flux and flow topology; a design question.** Compute the volume flux that crosses the interface in
   each motion (the leakage induced by rotation, and the recirculation for normal translation), and track the
   stagnation points as alpha varies. Answer the inverse question: which alpha maximises |K^c| (the strongest
   rolling tendency of a particle dragged along a porous bed), and why.
