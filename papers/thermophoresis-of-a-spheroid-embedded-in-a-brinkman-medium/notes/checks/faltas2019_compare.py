"""Sphere limit vs Faltas & Ragab (2019), Eur. Phys. J. Plus 134:475, eq. (36). Symbolic, instant.
Their thermal-stress term: + Cm~ Ch (1 + k(Ct~ - 1)) beside Cs(1 + k Ct~); our Ch* = Cm Ch l/(Cs b) (same convention)."""
import sympy as sp
a, k, ct, cm, ch = sp.symbols("alpha k Ct Cm Ch", nonnegative=True)
D1 = 2 + k + 2*k*ct
ours = 18*(1+a)*(1 + k*ct + ch*(1 - k + k*ct)) / (D1*(a**2+9*a+9 + cm*(a**3+3*a**2+18*a+18)))   # eq:U0
theirs = 18*(a+1)*((1+k*ct) + ch*(1+k*(ct-1))) / ((a**2+9*a+9 + (3*a**2+a**3+18*a+18)*cm)*(k+2*(1+k*ct)))
print("difference simplifies to:", sp.simplify(ours - theirs))
print("reversal (sphere):", sp.solve(sp.Eq(1 + k*ct + ch*(1 - k + k*ct), 0), ch), "-> k=10, Ct=0.1:",
      sp.solve(sp.Eq(1 + 10*sp.Rational(1,10) + ch*(1 - 10 + 1), 0), ch))
