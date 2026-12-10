"""Checks of Hobson's formula (eq:hobson), the thermal reflection factor (eq:RT) and the far-field image estimate
AR/(4h^3) of the Results."""
import sympy as sp
x, y, z, kb, A, R = sp.symbols('x y z k_b A R', real=True); hh = sp.Symbol('h', positive=True)
r = sp.sqrt(x**2 + y**2 + z**2)
D = lambda f: sp.diff(f, x) + sp.I*sp.diff(f, y)
th, ph, rr = sp.symbols('theta phi r', positive=True)
sub = {x: rr*sp.sin(th)*sp.cos(ph), y: rr*sp.sin(th)*sp.sin(ph), z: rr*sp.cos(th)}
def Ptilde(n, m):  # associated Legendre without Condon-Shortley phase
    return sp.simplify((-1)**m*sp.assoc_legendre(n, m, sp.cos(th)))
bad = 0
for m in range(0, 4):
    for j in range(0, 4):
        n = m + j; f = 1/r
        for _ in range(m): f = D(f)
        f = sp.diff(f, z, j)
        lhs = f.subs(sub)
        rhs = (-1)**n*sp.factorial(j)*Ptilde(n, m)*sp.exp(sp.I*m*ph)/rr**(n + 1)
        val = complex(sp.N((lhs - rhs).subs({rr: 1.3, th: 0.7, ph: 0.4})))
        bad += abs(val) > 1e-10
print("Hobson formula, m,j = 0..3: failures =", bad)
# reflection factor: gas H(z-h) + R H(-z-h), bed (1+R) H(z-h), conditions T=T_b, dT/dz = k_b dT_b/dz at z=0
H = lambda zz: 1/sp.sqrt(x**2 + y**2 + zz**2)
Tg = H(z - hh) + R*H(-z - hh); Tb = (1 + R)*H(z - hh)
c1 = sp.simplify((Tg - Tb).subs(z, 0)); c2 = sp.simplify((sp.diff(Tg, z) - kb*sp.diff(Tb, z)).subs(z, 0))
print("temperature continuity residual:", c1, "| R from flux:", sp.solve(c2, R))
# far field: dipole A (z-h)/r^3 at height h, image R*A*(-z-h)/r_I^3; vertical gradient change at the centre
phiI = R*A*(-z - hh)/((x**2 + y**2 + (z + hh)**2)**sp.Rational(3, 2))
dg = sp.simplify(sp.diff(phiI, z).subs({x: 0, y: 0, z: hh}))
print("gradient change at centre:", dg, "| paper: A R/(4 h^3):", sp.simplify(dg - A*R/(4*hh**3)) == 0)
