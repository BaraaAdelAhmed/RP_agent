# Figure review (physical validity first)

Baseline: silica particle in a water-saturated gel, kappa = 2.3, gamma = alpha_p/alpha_e = 6.1, m* eps = 2.1,
P = M^2/Omega_T^2 = 1/(Pr eps eta) = 1/7 (Pr = 7, eps = eta = 1). Time factor e^{-i omega t}; a positive phase is a
lag behind the heating. U > 0 means motion toward the cap for mu_T > 0. Expected behaviour was written from the
equations before the plots were examined; the comparison and verdict follow each entry.

## Correction found during the review (affects every frequency-dependent figure)

The first set of figures used P = Pr/(eps eta) = 7. The definition M^2 = omega a^2 rho/(eps mu_tilde) and
Omega_T^2 = omega a^2/alpha_e give M^2/Omega_T^2 = alpha_e/(eps eta nu) = 1/(Pr eps eta), so the fluid inertia was
overstated by a factor Pr^2 = 49. With the wrong value the stresslet of a silica particle was amplified up to 3.9 times
its steady value and the stress dipole reversed in part of each cycle; with the correct value the silica stresslet is
attenuated (max |S_w|/S_s = 1.001) and amplification appears only for conducting particles (kappa >~ 6 at
lambda = 0). All figures, numbers and the regime map were regenerated with P = 1/7; the story of the paper changed
accordingly (stirring outlives swimming; amplification and reversal of the stress dipole only for conducting
particles). Verdict for the old figures: invalid, replaced.

## Fig. 1 schematic
Expected: geometry, cap, beam with modulated intensity, U(t), medium parameters; no BCs or equations.
Observed: as expected. Verdict: valid.

## Fig. 2 validation
Expected: (a) rigid-sphere force by traction quadrature equals Brinkman's 1 + lambda + lambda^2/9 in steady flow and
the Stokes-Basset-added-mass force (Landau-Lifshitz) for lambda = 0 in oscillation; |F| grows as lambda^2/9 and M^2/9
at large arguments. (b) U_s equals the Nganguia-Pak squirmer speed 6(1+lambda)B_1/(9+9lambda+lambda^2) with B_1 = c_1;
decreases with lambda, ~6/lambda for lambda >> 1. (c) |c_n^w|/c_n^s -> 1 at small Omega_T, -> q_n/|sigma_e (1 +
kappa/sqrt(gamma))| ~ Omega_T^{-1} at large Omega_T; mpmath reference agrees.
Observed: all three agree to plotting accuracy (tests agree to 1e-8 to 1e-13); slope -1 in (c); 6/lambda tail in (b).
Verdict: valid.

## Fig. 3 drift U_s vs lambda (kappa = 0.2, 2.3, 20, 300)
Expected: U_s = (1+lambda)/(3(kappa+2)(1+lambda+lambda^2/9)); lambda -> 0: 1/(3(kappa+2)) (Anderson; Bickel et al.);
monotone decrease in lambda (the guide's "Leshansky-type rise" is wrong for tangential slip; agrees with Nganguia & Pak
2018); large lambda: 3/((kappa+2) lambda); kappa only rescales the curve by 1/(kappa+2).
Observed: monotone decrease, same shape for every kappa, ratio U_s(0.2)/U_s(300) = 137 = 302/2.2. Verdict: valid.

## Fig. 4 dither vs Omega_T for lambda = 0, 2, 6, 30 (Omega_T from 0.1)
Expected: |U_w|/U_s -> 1 as Omega_T -> 0 (quasi-steady); never above 1 (no resonance: the response is a product of a
diffusive thermal factor and a dissipative mechanical admittance, both of which only attenuate for this damped system;
checked numerically over four materials, max 1.0000); large Omega_T: thermal factor ~ Omega_T^{-1}, mechanical factor
|1+Gamma|/|6(1+Gamma+Gamma^2/9) - i(4/3) m* eps M^2| ~ M^{-1}, so |U_w| ~ Omega_T^{-2}; phase -> 45 deg (thermal) +
45 deg (Gamma ~ e^{-i pi/4} M) = 90 deg at lambda = 0. Brinkman screening raises the quasi-steady drag (lambda^2 term)
so fluid inertia matters only once M^2 ~ lambda^2: the corner moves to higher Omega_T as lambda grows and the
hydrodynamic part of the phase is delayed.
Observed: all of the above; corner (|U_w|/U_s = 0.5) at Omega_T = 3.44 for lambda = 0 and 4.8 for lambda = 30;
slope ~ -2 at the right end; phase -> ~90 deg for lambda <= 6, still rising for lambda = 30 within Omega_T <= 30 (its
M^2 = 128 < lambda^2 = 900, so the hydrodynamic lag has not developed). The slight overshoot of the phase above 90
deg for lambda = 6 near Omega_T ~ 20-30 persists under refinement and comes from the transition of Gamma from ~lambda
to ~e^{-i pi/4} M (arg of 1+Gamma and of the denominator do not cross at the same Omega_T). Mean-separation warnings
of rp.py curves come from the common quasi-steady limit (all curves equal 1 and 0 deg at small Omega_T); the curves
separate clearly beyond Omega_T ~ 1. Verdict: valid.

## Fig. 5 dither and particle inertia (m* eps = 1, 2.1, 5, 18, lambda = 1)
Expected: heavier particle -> lower corner, larger phase; the thermal lag alone (arg c_1) tends to 45 deg; at the
highest frequencies the total tends to 90 deg (Eq. Uwhigh). For a heavy particle the inertia term -i(2/3)m* eps M^2
dominates the denominator while |Gamma| is still O(1), so the mechanical lag approaches 90 deg before the lead of
(1+Gamma) develops; the total can then exceed 90 deg transiently.
Observed: corner ordered by m* eps; gold overshoots to ~97 deg near Omega_T ~ 8 and returns toward 90 deg; the
thermal-lag curve saturates at 45 deg. Overshoot persists under refinement (400 points, smooth). Mean-separation
warning for m* eps = 1 vs 2.1 in (a): both curves share the quasi-steady plateau and differ by ~20 % in the corner;
visually distinct. Verdict: valid.

## Fig. 6 dither vs kappa (lambda = 1)
Expected: kappa enters U_w/U_s only through c_1^w/c_1^s: a better-conducting particle keeps its surface temperature
quasi-steady to higher frequency (internal relaxation through gamma), so |U_w|/U_s decays more slowly and the phase
lags less at high Omega_T for large kappa; small kappa: interior insulating, thermal lag from the medium only.
Observed: tails ordered kappa = 300 > 20 > 2.3 > 0.2 on the log axis; phase smaller for large kappa. Verdict: valid.

## Fig. 7 stresslet vs Omega_T for silica (lambda = 0, 2, 6, 30)
Expected from S = (8 pi/3) c_2 (Gamma^2+3Gamma+3)/(1+Gamma): quasi-steady limit 1; at large Omega_T, lambda = 0:
c_2 ~ Omega_T^{-1}, hydrodynamic factor ~ Gamma ~ M ~ Omega_T, so |S_w|/S_s tends to a constant and the phase tends to
45 - 45 = 0 deg; with lambda >> M the hydrodynamic factor stays ~ lambda and |S_w|/S_s ~ c_2 ratio ~ Omega_T^{-1}, phase
-> 45 deg; curves for large lambda bunch together (saturation of the screening factor).
Observed: lambda = 0 flattens near 0.6 with phase peaking at ~12 deg and returning toward 0; lambda = 30 decays to
0.13 at Omega_T = 30 with phase -> 43 deg. Max over the plotted lambda: 1.001 (a 0.1 % overshoot near Omega_T ~ 1,
smooth, persists under refinement, irrelevant physically). Mean-separation warnings: common quasi-steady limit.
Verdict: valid.

## Fig. 8 stresslet vs kappa (lambda = 1)
Expected: for kappa large, c_2 stays quasi-steady up to Omega_T of order kappa/sqrt(gamma)-type scales while the
hydrodynamic factor grows with |Gamma|; the product exceeds 1 (amplification by fluid inertia: the oscillating
Stokes layer is thinner than a, steepening the surface shear) and the phase is a lead (arg of the hydrodynamic factor
-> -45 deg). Small kappa: attenuation, lag.
Observed: kappa = 300 reaches 3.5 at Omega_T = 30 with a 32 deg lead; kappa = 20 peaks at 1.64; kappa = 0.2, 2.3
attenuated with lag. Verdict: valid.

## Fig. 9 reach of the oscillating mode-2 flow (equator, lambda = 0 and 3)
Expected: lambda = 0: steady mode-2 flow decays algebraically, oscillating one exponentially beyond the viscous depth
1/Re Gamma, so the ratio decreases with r, faster at higher frequency; lambda = 3: both screened, Re Gamma ~ lambda
while M^2 < lambda^2, ratio nearly independent of r beyond r ~ 1.5. Ratio <= 1 at the surface for silica (c_2 ratio
<= 1).
Observed: as expected; max ratio 1.000. Verdict: valid.

## Fig. 10 excess heating on the axis (kappa = 2.3 and 0.2)
Expected: |Theta_w|/Theta_s at the pole -> 1 for Omega_T -> 0 and decreases with Omega_T; away from the particle the
oscillating part decays as e^{-Omega_T (d-a)/sqrt 2} relative to the steady 1/d decay, i.e. within delta_T; kappa
changes the surface value only.
Observed: straight lines on the log axis with slope ~ -Omega_T/sqrt 2 per unit d; 0.40 at the surface and 0.055 at
d = 2a for Omega_T = 3. Verdict: valid.

## Fig. 11 regime map (Omega_T, kappa), gamma = 2.6 kappa, lambda = 0 and 3
Expected: amplification (|S_w| > S_s) at large kappa and large Omega_T, shrinking with lambda; dither contours
independent of kappa at low Omega_T.
Observed: black contour |S_w|/S_s = 1.1 bounds a region above kappa = 6 (lambda = 0) and kappa = 20 (lambda = 3);
dither contours as expected. Verdict: valid.

## Fig. 12 streamlines (lambda = 1, Omega_T = 2), lab frame
Expected: steady pattern = force-free self-propelled particle (mode-1 potential dipole plus mode-2 stirring); at
omega t = 0 (maximum heating) the flow is about twice as strong; near omega t = pi (no heating) the flow nearly
vanishes, not exactly, because of the lag.
Observed: as expected. Verdict: valid.

## Fig. 13 temperature amplitude fields
Expected: steady field ~ 1/r far away, oscillating field confined to a shell of thickness ~ sqrt 2/Omega_T around the
cap, hottest at the cap pole.
Observed: as expected. Verdict: valid.

## Remaining rp.py curves warnings (accepted)
dither_lambda a/b (lambda = 0 vs 2) and stresslet_lambda a (lambda = 6 vs 30): mean separation 1.8-1.9 % because
the lambda dependence is weak for lambda <~ 2 (Darcy drag only starts to matter) and saturates for lambda >> M
(stresslet follows the thermal factor alone). Both are physical results stated in the text; maximum separations are
well above the tolerance and the curves are distinguishable in the rendered figures.

## 2nd draft (2026-12-07): validity bound M ≲ λ
Expected: the Brinkman drag holds while the viscous depth exceeds the pore size, ωK/ν = εM²/λ² ≪ 1. Observed in the
1st-draft figures: λ = 1 curves to Ω_T = 30 (εM²/λ² up to 130); the amplification at λ = 1 (κ = 300) appears only
beyond M = λ. Verdict: gel curves beyond M = λ are formal continuations. Action: Figs. 5, 6, 8 regenerated at λ = 0
(liquid, valid at all Ω_T): same qualitative shape, corner of Fig. 5 ordered by m*ε, gold phase peaks at 96° at
Ω_T = 10.2 and returns toward 90°; Fig. 8: κ = 300 rises to 4.1 at Ω_T = 30 with a 32° lead, κ = 20 peaks at 1.91,
κ = 0.2, 2.3 attenuated with lag — valid. Figs. 4, 7: open circles at M = λ and dotted high-frequency limits (Uwhigh
slope −2 matches λ = 0 tail; Sinf = 0.50 matches λ = 0 plateau) — valid. Fig. 9: replotted from stored data with the
M = λ line and shading in panel (b); the amplified region lies entirely to its right — valid, interpreted accordingly.
