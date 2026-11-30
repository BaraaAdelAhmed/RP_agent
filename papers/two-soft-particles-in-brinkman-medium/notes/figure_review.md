# Figure and formula review (physics first)

All figures and tables are the author's (from `graphs.zip` and `Main_G3.tex`). I did not have the author's
collocation code, so the review combines (a) independent checks of the closed-form single-particle formulas with my own
scripts in `notes/checks/`, and (b) physics-based expectations compared with the plotted curves.

## 0. Independent formula checks (scripts in `notes/checks/`)

`check_isolated_sphere.py` (output in `check_isolated_sphere_output.txt`):
- The 6×6 isolated-sphere system, transcribed from the manuscript, together with the three drag expressions
  ($F_{z\infty}$ from the exterior coefficients, Method 1, Method 2) gives **identical drag to 8–9 digits** in every case
  tested, for $\xi\neq0$ and $\alpha_3\neq\alpha_k$ as well. The apparent discrepancy ($\tfrac12B_2^{(k)}$ in Method 1 vs $B_2^{(k)}$ in
  Method 2) is not an error: the two formulas are different representations and agree numerically.
- Table 3 (single slip sphere in a Brinkman medium) is reproduced digit for digit ("Present" column), and the no-slip
  values agree with $6\pi(1+\kappa+\kappa^2/9)$ (Brinkman / Happel–Brenner). **Valid.**
- When $\alpha_k=\alpha_3$ and $\phi_k=\phi_3$, the drag does not depend on $\xi$ (exactly), as Eq. (xibar) implies. **Valid.**
- However, the drag in that homogeneous limit is **not** equal to the drag on the bare slip core (−13.05 vs −21.77 in
  the test case). The traction integrated over $r_k=b_k$ differs from the traction over $r_k=a_k$ by the Darcy force
  $\mu_k\alpha_k^2\int u\,dV$ exerted on the shell matrix, because $\nabla\cdot\boldsymbol\tau\neq0$ in a Brinkman medium.
  The manuscript's limiting case 4 ("the outer boundary becomes mechanically transparent and the drag must reproduce that
  of two slip solid spheres of radii $a_k$") is therefore **incorrect as stated**. The draft states the correct
  consequence (the flow field becomes ξ-independent; the drag includes the Darcy load on the shell skeleton).

`check_moving_skeleton.py` (output in `check_moving_skeleton_output.txt`): **important formulation issue.**
- Physics: in the laboratory frame the shell matrix translates with the particle, so the Darcy resistance in the shell
  acts on the velocity **relative to the matrix**: $\mu_k\nabla^2\mathbf u_k-(\mu_f/K_k)(\mathbf u_k-U_k\mathbf e_z)=\nabla p_k$.
  The exterior matrix is at rest, so no single frame removes this term for both particles and the exterior at once.
- Writing $p_k=\tilde p_k+\mu_k\alpha_k^2U_kz_k$, the velocity equations are unchanged, so the stream functions, velocities,
  shear stresses and all velocity/shear boundary conditions of the manuscript remain correct. What changes: the shell
  pressure gains $+\mu_k\alpha_k^2U_kr_k\cos\theta_k$, $\tau_{krr}$ gains $-\mu_k\alpha_k^2U_kr_k\cos\theta_k$, the normal-stress
  condition (E) gains a right-hand side $\eta_k\alpha_k^2b_kU_k/2$ in its $n=2$ component, and Method 1 gains
  $-\tfrac43\pi\mu_k\alpha_k^2b_k^3U_k$.
- Test against an exact classical result (porous sphere in a clear fluid, Neale et al. 1973; tiny perfect-slip core,
  $\alpha_3\to0$): with the equations as written in `Main_G3.tex` (stationary matrix) the drag is wrong by orders of
  magnitude ($0.0003$ instead of $0.434$ at $\beta=2$) and **decreases** as the shell becomes less permeable, which is
  unphysical. With the matrix-velocity term, Neale's values are reproduced to ~1e-4 for $\beta\ge2$ (small-$\beta$
  deviations come from conditioning of the tiny core, not the model). Method 1 (corrected) = Method 2 = $F_{z\infty}$ to 8 digits.
- The streamline figures show dense, almost rigid-body interior streamlines in shells with large $\alpha_k$ (e.g.
  $\alpha_1=15$), which is what the corrected model predicts (fluid carried with the matrix) and not what the stationary
  model predicts (flow screened out of the shell). **So the author's code very probably already contains the term and
  only the write-up omits it.** The draft writes the corrected equations (marked with `\TODO` for the author to confirm
  against the code). **Author action: confirm.** If the code does not contain the term, every figure must be recomputed.

## 1. Fig. W vs δ (λ₁, α₁), co/counter
Expected: $W\to1$ as $\delta\to0$ (normalisation); co-directional $W<1$ decreasing with δ (shielding/drafting),
counter-directional $W>1$ increasing; slip on the core reduces the core's grip, so slip curves sit closer to 1; at large
$\alpha_1$ the shell is nearly impermeable and the core slip is hidden, so the $\lambda_1$ curves should merge as $\alpha_1$ grows.
Observed: all hold; curves for $\alpha_1=5,10$ almost coincide and slip separation is largest for $\alpha_1=1$. Finite
values at $\delta\to1$ (no lubrication singularity) are expected because the shells are permeable. **Verdict: valid.**

## 2. Fig. W vs α₃ (δ, ξ)
Expected: $W\to1$ as $\alpha_3\to\infty$ for any δ, because the exterior disturbance decays like $e^{-\alpha_3 r}$ (Brinkman
screening, cf. El-Sapa et al. 2018); clear-fluid plateau at $\alpha_3\to0$; δ=0.001 gives W=1. ξ has **no effect where the
shell and exterior media coincide**, i.e. where $\alpha_k/\sqrt{\phi_k}=\alpha_3/\sqrt{\phi_3}$; with $\alpha_1=\alpha_2=5$ and the
Kozeny–Carman closure this occurs exactly at $\alpha_3=5$; the ordering of the ξ curves must reverse there.
Additional check (`check_two_solid_spheres.py`, own collocation code for two solid no-slip spheres, reproduces
Stimson–Jeffery to ~1e-3): for **solid** spheres W does **not** tend to 1 as α₃→∞; it tends to the Darcy-dipole value
$1-3U_r(b/h)^3$ (δ=0.5: 0.955 vs predicted 0.953), because only the vortical part of the disturbance is screened and the
potential (Darcy) dipole decays like $r^{-3}$. For the **soft** particle of this figure ($\alpha_1=\alpha_2=5$, σ=2) the far-field
harmonic dipole computed from the isolated-sphere system falls from $-4.74\,b^3U$ (α₃=1) to $-0.0018\,b^3U$ (α₃=100): the
permeable shell lets the fluid displaced by the core recirculate inside the shell, so no long-range Darcy dipole is
emitted and W→1 is physically right here. This is a new physical point for the discussion.
Observed: screening, plateaus and δ=0.001 line all correct. The ξ curves do cross and reverse order, **but the crossing
is at $\alpha_3\approx2.5$–3, not at 5** (checked on a 250-dpi render). **Verdict: unresolved** — likely a length-scale
mismatch between $\hat\alpha_k$ and $\hat\alpha_3$ in the code (e.g. one scaled with $a_1$, the other with $b_1$; here $a_1/b_1=0.5$,
which would move the crossing from 5 to 2.5). Author must check; the discussion is written with `\TODO`.

## 3. Fig. W vs ξ (α₃, α₁)
Expected: for $\alpha_3\to0$ the effective jump $\propto\xi\sqrt{\eta_1}\alpha_1>0$; in the Brinkman cases the sign of the
effective jump is the sign of $\xi(\sqrt{\eta_1}\alpha_1-\alpha_3)$ (Eq. xistar), so the slope $dW/d\xi$ reverses when $\alpha_1$
crosses the matched value. **Exactly at $\alpha_1=\alpha_2=\alpha_3=5$ (dotted black) W must be independent of ξ.**
Observed: slope reversal between $\alpha_1=1$ and $\alpha_1=20$ is present, but the dotted black curve ($\alpha_1=5$, $\alpha_3=5$)
**varies** (≈0.92→0.88 in (a)), while the dotted red curve ($\alpha_1=20$) is flat. **Verdict: unresolved** — same likely cause
as Fig. 2. Author must check the code before this figure is discussed as a result.

## 4. Fig. W vs a₁/b₁ (α₃, ξ)
Expected: a larger core makes the particle more solid-like; W(a₁/b₁) smooth from the porous-sphere limit
to the solid-sphere limit; screening by α₃ moves curves toward 1. Observed: consistent. Note: the ξ curves need NOT converge as $a_1/b_1\to1$, because the jump acts on the tangential
velocity at $r=b_1$, which tends to the (non-zero, λ₁=1) core slip velocity; the jump then acts as an extra slip
resistance. The figure shows a persistent spread in the clear fluid and a shrinking spread for α₃=1, 5 — physically
reasonable. **Verdict: valid**, subject to the scaling issue of §2 for the sign of ξ effects.

## 5. Fig. W vs b₂/b₁ (α₃, ξ)
Expected: $W\to1$ for $b_2/b_1\to0$ (a vanishing neighbour); for $b_2/b_1\to\infty$ at fixed δ the neighbour becomes a
large body whose surface approaches... with fixed $\delta=(b_1+b_2)/h$ the gap grows with $b_2$, so W should return toward a
finite limit; a non-monotonic extremum at $b_2/b_1=O(1$–$10)$ is plausible (clear-fluid behaviour in Aamer et al. 2025).
Screening (large α₃) reduces the interaction. Observed: consistent; extremum near $b_2/b_1\approx5$ for α₃=0.1.
Slight waviness in the α₃=0.1 curves near $b_2/b_1\approx10$–100 suggests insufficient N or resolution at extreme size ratios.
**Verdict: valid; recommend re-running the extreme size ratios with larger N.**

## 6. Fig. W vs λ₁ (a₁/b₁, α₃)
Expected: sigmoidal transition between no-slip and perfect-slip plateaus near $\lambda_1=O(0.1$–$1)$; bigger cores feel slip more;
screening reduces all effects. Observed: consistent. **Verdict: valid.**

## 7. Fig. W vs η₁ (α₃, ξ)
Expected: η₁ multiplies the shell stresses (Eq. E, F); as η₁→∞ the shell becomes very viscous, so curves saturate.
ξ effects again sign-controlled by $\sqrt{\eta_1}\alpha_1-\alpha_3$. Observed: saturation present. Crossing of ξ curves
for α₃=5 at $\eta_1\approx10$–15: matched value $\sqrt{\eta_1}\cdot2=5$ gives $\eta_1=6.25$; for α₃=1: $\sqrt{\eta_1}\,2=1$ is impossible
for η₁≥1, so the α₃=1 curves should never cross, but they do (near η₁≈3 in (a)). **Verdict: unresolved, same cause as §2.**

## 8. Error analysis figure and Table 4 (convergence)
Expected: exponential (spectral) convergence of collocation, slower as δ→1. Observed: yes; round-off floor ~1e-15.
Table 4 and the figure are consistent (six digits by N≈20 at δ=0.8, N≈56 at δ=0.999). **Verdict: valid.**

## 9. Tables 2 and 3 (validation)
Table 3 reproduced independently (see §0). Table 2: clear-fluid two-sphere limit; not reproduced here (needs the full
code), values consistent with the literature magnitude. **Verdict: valid (Table 3 verified; Table 2 accepted).**

## 10. Streamlines (P: co-directional; N: counter-directional) and speed contours
Expected: co-directional: single family of open streamlines (ψ<0) with interior near-rigid-body lines; counter-directional:
dividing streamline ψ=0 between the particles. Observed: as expected. Caption corrections made in the draft:
the N figure is counter-directional ($U_r=-1,-2,-4$); panel (a) of both figures has $(a_1,b_1)=(0.7,1.5)$, $\alpha_1=15$ (as annotated
in the panels), not the values in the old caption; the speed-contour figure is counter-directional (panels show
$U_r=-1,-2,-4$). **Verdict: valid (captions fixed).**

## 11. Schematic
Shows "stress jump at r=b" and "slip cores at r=a" labels, which the paper standard (§5) excludes from the schematic.
**Author action:** remove those two labels from the schematic source.

## Update (1st-draft pass, independent solver `notes/checks/soft_pair_solver.py`)
- Solver reproduces Table 2 exactly and Neale's porous sphere; it implements the corrected (moving-matrix) model with
  full rotation of the neighbour's velocity and stress.
- Fig. ξ: matched media (α₁=α₂=α₃=5) → W = 0.9132 for ξ = −0.6, 0, 0.6 (flat). α₁=1: 0.979/0.881/0.828 (author ≈ 0.98/0.88/0.80);
  α₁=20: 0.919/0.929/0.943 rising (author: flat). **Author's figure confirmed inconsistent (critical).**
- Fig. α₃ (δ=0.9): ξ curves cross exactly at α₃ = 5 (W = 0.9206). At α₃ = 0.01: 0.684/0.696/0.715; α₃ = 1: 0.802/0.813/0.828;
  α₃ = 100: 0.9991. **Author's crossing at 2.5–3 confirmed wrong (critical).**
- Table 4: corrected model agrees with author to 3e-4 at δ = 0.4, differs by 1.8% (co) and 4.6% (counter) at δ = 0.8 —
  unresolved; the stationary-matrix model is far off, so the author's code uses the moving matrix.

## Final verdicts after regeneration (1st draft, `figures/make_figures.py` + `figures/soft_pair.py`)

All parametric figures were recomputed with the validated solver (shell matrix translating with the core, shell
pressure constants c_k, rotated neighbour field, overdetermined collocation, adaptive N, exact Stokes exterior for
α₃→0). 200+ points per curve, no failed points, second differences < 1e-4 (smooth).

| Figure | Physics checks | Verdict |
|---|---|---|
| W vs δ | W→1 at δ→0; co < 1, counter > 1; finite at contact; slip only for α₁=1 | valid |
| W vs α₃ | ξ curves meet exactly at α₃=5 (W=0.8700/0.9770), order reverses; W→1 as α₃→∞ (soft particles) | valid (was critical) |
| W vs ξ | matched media α₁=α₂=α₃=5 exactly flat (0.9097/1.0906); W-ratio trends explained by F and F∞ | valid (was critical) |
| W vs a₁/b₁ | monotone clear-fluid trend for ξ=0; jump persists as shell vanishes (acts on slip velocity) | valid |
| W vs b₂/b₁ | W→1 for small neighbour; extremum for α₃=0.1; plateau for dense media (Darcy dipole); matched α₃=5 ξ-independent | valid |
| W vs λ₁ | sigmoid between plateaus; largest effect for big core, clear fluid | valid |
| W vs η₁ | α₃=5 curves meet exactly at η₁=6.25 where K₁=K₃ | valid (was critical) |
| Error figure / Table 4 | exponential convergence; round-off ~1e-13 | valid |
| Darcy table | W→1−3U_r(b/h)³ for solid spheres | valid (new) |
| Streamlines / speed contours | from the authors' earlier code (moving matrix, no c_k); qualitative only | keep; regenerate in 2nd draft |
| Schematic | redrawn: no BC labels; axis through particles; leader lines | valid |

## 2nd-draft figures
| Figure | Expected from physics | Observed | Verdict |
|---|---|---|---|
| Regime map | decoupling where shells more permeable than matrix and matrix dense; solid-like coupling for dense shells approaching the Darcy-dipole level 3(b/h)³ = 0.081; crossover near matched media | 1−W < 1e-3 at α₃=100 for α_s ≤ 10; α_s=100 follows solid spheres up to α₃≈30 (0.056 at 100); contours bend along the matched line | valid |
| Darcy asymptote | solid spheres → 1 ∓ 3(δ/2)³ as α₃ → ∞; soft (α_s=2) → 1 | 0.954 vs 0.953 (δ=0.5); 0.828 vs 0.808 (δ=0.8, finite size); soft → 1.0000 | valid |
| 4-panel streamlines | clear fluid: slow decay, similar pairs; dense matrix: solid → dipole loops outside a thin layer, speed ~0.1 U at 2 radii; soft → exterior nearly at rest, circulation through shells | as expected; common log colour scale | valid |
