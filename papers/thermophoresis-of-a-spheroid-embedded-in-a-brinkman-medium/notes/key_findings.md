# Key findings (1st draft) — shown in blue via \finding

1. **Darcy-limit exponent change** (analysis, eq:Darcy). U0 ~ 1/α without frictional slip, ~ 1/(Cm α²) with it.
   Evidence: closed form eq:U0, sympy check notes/checks/draft1_checks.py. Reference: derived here; Brinkman/Darcy limit standard.
2. **Shape effect is an added-mass effect; invariance at α=0** (analysis eq:addedmass; results). U* = 1 − α²M/R.
   Evidence: a1^(1)=6/5 equals Lamb added-mass dipole change (draft1_checks.py). References: Morrison 1970 (shape invariance
   of free-particle phoretic velocity), Batchelor 2000 (added mass / dipole). TODO: cite Lamb directly.
3. **Most of the effect is shape, not size** (results). Evidence: fig07/fig09 at fixed volume. Uncited — derived here.
4. **Highly conducting particles are most shape-selective** (results). Evidence: k*=10 curves. TODO: supporting reference (Keh & Ou to check).
5. **Free-particle drag −6πU(1+α+α²/9), not the fixed-sphere 1+α+α²/3** (appendix eq:app-drag).
   Evidence: notes/checks/sphere_drag.py. Reference: Neale et al. 1973 (fixed-sphere value).
