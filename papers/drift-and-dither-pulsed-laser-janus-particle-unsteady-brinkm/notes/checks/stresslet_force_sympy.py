"""Independent sympy re-derivation of the mode-2 stresslet and of E_2 (Appendix A.2).
Already run in Stage 4 (not rerun in the 1st-draft pass); recorded output:
  S = 8*pi*c*(Gamma**2 + 3*Gamma + 3)/(3*(Gamma + 1)),  E_2 = c*(Gamma**2+3*Gamma+3)/(Gamma**2*(Gamma+1)),
  S/c -> 8*pi as Gamma -> 0; agreement with the solver quadrature to 1e-14 at three (lam, Om_T) points;
  intermediate: S = 8pi/15 a_r - 8pi/5 a_t + 32pi/5 f + 16pi/5 f' = (16pi/15) Gamma^2 E - (8pi/5) Gamma^2 F g.
The force F_z = -6 pi U (1+G+G^2/9) + 4 pi (1+G) c1 is checked by tests/test_solver.py (traction quadrature)."""
import sympy as sp
r, G, c, mu = sp.symbols('r Gamma c mu', positive=True)
E, F = sp.symbols('E F')
g = r*sp.exp(-G*r)*(G**2*r**2+3*G*r+3)/(G*r)**3
f = E*r**-2 + F*g
sol = sp.solve([f.subs(r, 1), sp.diff(f, r).subs(r, 1)-c], [E, F])
f = f.subs(sol)
f1, df, d2f = [sp.simplify(sp.diff(f, r, k).subs(r, 1)) for k in (0, 1, 2)]
a_r = 2*G**2*sol[E] - 12*(df-2*f1); a_t = d2f - 2*df + 6*f1
s = sp.sqrt(1-mu**2); P2 = (3*mu**2-1)/2; dP2 = 3*mu
tz = a_r*P2*mu - a_t*s*dP2*s; uz = -6*f1*P2*mu - df*s*dP2*s
S = sp.simplify(2*sp.pi*sp.integrate(sp.expand(mu*tz - a_r*P2/3 - 2*uz*mu), (mu, -1, 1)))
print(sp.factor(S))
