# Key findings (revised in the second draft)

Main points of Sections 5–6, in the order the reader meets them. Each blue `\finding{}` in the text is listed with its evidence, the check that it is not a numerical artefact, and the supporting reference.

## Main points

1. Normal and parallel translation: there is a two-liquid plateau at small α and Darcy growth λα² at large α. The change happens at α ~ 1 (Fig. p1; FnZero*, FnTen*).
2. Slip reduces the drag most at α ≈ 3 (Fig. p2; SlipNt*). **Finding 1.**
3. Stress jump:
   - it acts mainly on the parallel drag, from −36% to +15% (Fig. p3);
   - the resistance matrix stays positive definite over |βs| ≤ 1 (PosDefMin, DiagMin).
4. Rotation:
   - rotation is limited by slip: the coefficients tend to β/3 as β → 0 (Figs. p4 and p5);
   - g_n = (1+λ)/2 exactly as α → 0 (GnZeroErr).
5. Half-sum estimate:
   - in normal translation the deviation is positive, in parallel translation negative, up to 32% (Fig. halfsum; Half*);
   - the interface acts as a partially resisting wall. **Finding 2.**
6. Rolling:
   - the sphere rolls along the more resistive medium;
   - the sense reverses for λ = 0.5 at α = 3.3 (Fig. p6; Roll*, CrossHalf). **Finding 3.**
7. Diffusion is anisotropic:
   - D_n/D_p goes down to 0.647;
   - with βs = 1 it reverses to 1.11 (Fig. p7; Anis*). **Finding 4.**
8. Load sharing (Fig. p8; Share*): the porous half carries up to 0.97 of the force.
9. Exchange eddy and dissipation budget (Figs. streamlines and creative; Collar*, Budget*, DarcyShare*):
   - a closed eddy forms in the clear liquid;
   - the reversal radius ρ_* moves in to 1.17 at α = 10;
   - Darcy friction takes about 0.6–0.66 of the work at α = 10. **Finding 5.**

## Findings

### 1. Slip is most effective at intermediate screening (α ≈ 3)

- **Evidence:** fig_p2. The ratio of the drag at β = 0.01 to the drag with no slip is:
  - 0.653 at α = 0.1;
  - 0.559 at α = 1;
  - 0.487 at α = 3;
  - 0.557 at α = 10.

  These values are recorded by derived.py.
- **Artefact check:**
  - The α = 0.1 value is close to the unbounded limit 2/3.
  - Each β-curve is converged: set C uses N_r = 16, and case F is the worst convergence case at α = 10, with f_p changing in the 3rd digit.
  - The non-monotonic trend is 7–15%, far above the error.
  - The mechanism agrees with the sympy-verified Brinkman-sphere traction. In 6πλ(1+α+α²/9), the term in α is shear and the term in α² is pressure.
  - Only 4 values of α were swept, so the location of the maximum is approximate. The text says so.
- **Reference:** brinkman1949calculation (Brinkman 1949, Appl. Sci. Res. A1, 27). This is the classical drag of a sphere in a Brinkman medium; its terms in α and α² separate shear from pressure.

### 2. The interaction across the interface has two origins (revised in draft 2)

- **Revision (draft 2):** the draft-1 wording ("partially resisting wall") was replaced. The Darcy limit
  (code/asymptotics.py, notes/checks/check_darcy_limit.py) shows that the interface is not a wall at large α:
  Darcy flow crosses it at O(U). In normal translation f_n → λα²/18, exactly the half-sum, so the excess
  (HalfNtPeak per λ: 22.6, 14.9, 8.7, 3.2 % for λ = 0.5, 1, 2, 5) is an O(1/α) Brinkman-layer effect. In parallel
  translation the clear liquid relieves the Darcy pressure on the interface; the deficit begins at α = 3.42
  (HalfPtCross, after a +6.2 % maximum near α = 1.1) and grows to 45 % (DarcyDeficit) as α → ∞.
- Draft-1 notes follow, kept for the record.


- **Evidence:** fig_halfsum.
  - HalfNtDev +14.9% at α = 2.9.
  - HalfPtDev −17.4% at α = 10.
  - HalfMaxDev 32.3%.
- **Artefact check:**
  - The deviation is zero where the estimate is exact: g_n at α → 0 matches to 3e-5.
  - The deviation is far larger than the convergence error (0.23%).
  - The signs are the same for all λ.
- **References:**
  - brenner1961slow (Brenner 1961): a sphere approaching a wall has increased normal resistance.
  - goldman1967slow (Goldman, Cox & Brenner 1967): a sphere translating parallel to a wall has a smaller increase in resistance.

  Together they support the analogy that a boundary hinders normal motion more than parallel motion.

### 3. Rolling along the more resistive medium, with a reversal

- **Evidence:** fig_p6.
  - RollOne −0.326; RollFive −0.594.
  - The sign change for λ = 0.5 is at α = 3.30 (1.10 for β = 1).
- **Artefact check:**
  - The coupling satisfies reciprocity to 0.005% of K_p^t.
  - The duality K^c(λ) = −λK^c(1/λ) holds at α = 0 (ValDual 7e-9). It gives the correct antisymmetric sign at α → 0.
  - The coupling error is ConvCoupErr 0.02%.
- **Reference:** goldman1967slow (Goldman, Cox & Brenner 1967). A torque-free sphere translating parallel to a plane wall rotates in the sense of rolling along the wall.

### 4. Anisotropic diffusion, reversed by a positive stress jump

- **Evidence:** fig_p7.
  - AnisMin 0.647.
  - AnisTenOne 0.724.
  - AnisBsPlusMax 1.110 at α = 0.51.
- **Artefact check:**
  - The ratio is ≈ 1 at α → 0 for λ = 1, as symmetry requires.
  - The mobilities follow from converged coefficients.
  - The positive-definite block guarantees positive mobilities.
- **References:**
  - brenner1961slow: the theory of hindered normal mobility near a wall.
  - faucheux1994confined (Faucheux & Libchaber 1994, Phys. Rev. E 49, 5158): measured anisotropic Brownian diffusion near a wall.

### 5. The exchange flow closes into an eddy in the clear liquid

- **Evidence:**
  - fig_streamlines shows the eddy for α = 3 and α = 10.
  - fig_creative(c) gives CollarRTen 1.17 and CollarQMin 2.33.
- **Artefact check:**
  - The eddy location agrees with the reversal radius ρ_* ≈ 1.6 at α ≈ 3. That radius was computed independently from the interface normal velocity.
  - At α ≥ 1 the dissipation budget closes to within 2.1% of the work, so the computed flow field is consistent with the computed loads.
- **Reference:** beavers1967boundary (Beavers & Joseph 1967, J. Fluid Mech. 30, 197). It is the classical demonstration that liquid is exchanged across a permeable boundary, which causes the slip of the clear flow.
- **Status (draft 2):** text weakened to "suggests … contributes"; the excess is now attributed mainly to the Brinkman layers (finding 2). Draft-1 status: the link "closed circulation → excess drag over the half-sum" is an interpretation supported by the coincidence in α. It is worded as a mechanism, not proved; a referee may ask for a direct check, for example the half-sum deviation against the collar flux.

## Switch-off

To print all findings in black for submission, set `\showfindingsfalse` in main.tex.
