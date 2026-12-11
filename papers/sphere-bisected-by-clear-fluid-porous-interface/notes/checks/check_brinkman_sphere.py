"""Independent derivation of the force and torque on a no-slip sphere in an unbounded Brinkman medium (eq:brinkman_sphere):
traction integral only, from the Stokes-stream-function solution; compare with 6 pi lam (1 + a + a^2/9) and
8 pi lam (a^2 + 3a + 3) / (3 (1 + a))."""
import sympy as sp
r, th, a, lam = sp.symbols('r theta alpha lambda', positive=True)
A, B = sp.symbols('A B')
g = A / r + B * (1 + a * r) * sp.exp(-a * r) / r
sol = sp.solve([sp.Eq(g.subs(r, 1), sp.Rational(1, 2)), sp.Eq(sp.diff(g, r).subs(r, 1), 1)], [A, B])
g = g.subs(sol)
psi = sp.sin(th)**2 * g
ur = sp.diff(psi, th) / (r**2 * sp.sin(th)); ut = -sp.diff(psi, r) / (r * sp.sin(th))
p = lam * a**2 * sol[A] * sp.cos(th) / r**2
# check momentum (r component) of Brinkman: dp/dr = lam (lap u - a^2 u)_r
lapr = (sp.diff(r**2 * sp.diff(ur, r), r) / r**2 + sp.diff(sp.sin(th) * sp.diff(ur, th), th) / (r**2 * sp.sin(th))
        - 2 * ur / r**2 - 2 * sp.diff(ut * sp.sin(th), th) / (r**2 * sp.sin(th)))
res = sp.simplify((sp.diff(p, r) - lam * (lapr - a**2 * ur)).subs({r: sp.Rational(3, 2), th: sp.Rational(1, 3), a: sp.Rational(7, 5)}))
print("momentum residual:", sp.N(res))
srr = -p + 2 * lam * sp.diff(ur, r)
srt = lam * (r * sp.diff(ut / r, r) + sp.diff(ur, th) / r)
fz = (srr * sp.cos(th) - srt * sp.sin(th)).subs(r, 1)
F = sp.simplify(sp.integrate(fz * 2 * sp.pi * sp.sin(th), (th, 0, sp.pi)))
print("traction force / (6 pi lam):", sp.simplify(sp.expand(-F / (6 * sp.pi * lam))))
# rotation: u_phi = Omega sin(theta) h(r), h decaying, h(1) = 1
h = (1 + a * r) * sp.exp(-a * r) / r**2
h = h / h.subs(r, 1)
uph = sp.sin(th) * h
srp = lam * r * sp.diff(uph / r, r)
T = sp.simplify(sp.integrate((srp.subs(r, 1)) * sp.sin(th) * 2 * sp.pi * sp.sin(th), (th, 0, sp.pi)))
print("torque / (8 pi lam / 3):", sp.factor(sp.simplify(-T / (8 * sp.pi * lam / 3))))
