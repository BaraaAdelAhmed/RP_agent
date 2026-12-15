"""Checks of the Brinkmanlet (eq:brinkmanlet) and of the modal equations (eq:modes, eq:tractions)."""
import sympy as sp

x, y, z, al, lam = sp.symbols('x y z alpha lambda', positive=True)
X = sp.Matrix([x, y, z]); R = sp.sqrt(x**2 + y**2 + z**2); s = sp.Symbol('s', positive=True)
phi = (1 - sp.exp(-s)) / s
d1, d2 = sp.diff(phi, s), sp.diff(phi, s, 2)
A = (d2 - d1 / s).subs(s, al * R); Bc = (d2 + d1 / s).subs(s, al * R)
G = al / (4 * sp.pi * lam) * (A * X * X.T / R**2 - Bc * sp.eye(3))
F = sp.Matrix([0, 0, 1]); u = G * F; p = (F.T * X)[0] / (4 * sp.pi * R**3)
pt = {x: sp.Rational(3, 10), y: sp.Rational(-7, 10), z: sp.Rational(11, 10), al: sp.Rational(13, 10), lam: sp.Rational(17, 10)}
div = sum(sp.diff(u[i], v) for i, v in enumerate((x, y, z)))
print("div u      :", sp.N(div.subs(pt), 12))
for i, v in enumerate((x, y, z)):
    lap = sum(sp.diff(u[i], w, 2) for w in (x, y, z))
    res = sp.diff(p, v) - lam * (lap - al**2 * u[i])
    print(f"momentum {v} :", sp.N(res.subs(pt), 12))
# alpha -> 0: Stokeslet / lambda
G0 = sp.simplify(sp.limit(G[0, 2].subs({y: 0}), al, 0))
St = (x * z / R**3 / (8 * sp.pi * lam)).subs(y, 0)
print("alpha->0 xz:", sp.simplify(G0 - St))
G0 = sp.simplify(sp.limit(G[2, 2].subs({y: 0}), al, 0))
St = ((1 / R + z**2 / R**3) / (8 * sp.pi * lam)).subs(y, 0)
print("alpha->0 zz:", sp.simplify(G0 - St))
# far field ~ R^-3
far = sp.limit((G[2, 2] * R**3).subs({x: 0, y: 0}), z, sp.oo)
print("far field zz * R^3 on axis:", sp.simplify(far))

# Modal equations: poloidal flow u = f S e_z + f'/k^2 grad_h S, S = J0(k rho), check momentum residual
k, zz, rho = sp.symbols('k zeta rho', positive=True)
f = sp.Function('f')(zz)
S = sp.besselj(0, k * rho)
ur = sp.diff(f, zz) / k**2 * sp.diff(S, rho); uz = f * S
sj = sp.sqrt(k**2 + al**2)
P = lam / k**2 * (sp.diff(f, zz, 3) - sj**2 * sp.diff(f, zz)) * S
lap_s = lambda g: sp.diff(rho * sp.diff(g, rho), rho) / rho + sp.diff(g, zz, 2)
mom_z = sp.diff(P, zz) - lam * (lap_s(uz) - al**2 * uz)
mom_r = sp.diff(P, rho) - lam * (lap_s(ur) - ur / rho**2 - al**2 * ur)
ode = (sp.diff(f, zz, 4) - (k**2 + sj**2) * sp.diff(f, zz, 2) + k**2 * sj**2 * f)
for name, m in (("z", mom_z), ("rho", mom_r)):
    m = sp.expand(m)
    # remove the ODE: substitute f'''' from the ODE
    m = m.subs(sp.diff(f, zz, 4), (k**2 + sj**2) * sp.diff(f, zz, 2) - k**2 * sj**2 * f)
    m = m.subs(sp.diff(f, zz, 5), sp.diff((k**2 + sj**2) * sp.diff(f, zz, 2) - k**2 * sj**2 * f, zz))
    m = sp.simplify(m.subs({rho: sp.Rational(7, 10), k: sp.Rational(13, 10), al: sp.Rational(9, 10), lam: 2}).doit())
    print("modal momentum", name, ":", m)
cont = sp.simplify(sp.diff(rho * ur, rho) / rho + sp.diff(uz, zz))
print("modal continuity:", sp.simplify(cont.subs({rho: sp.Rational(7, 10), k: sp.Rational(13, 10)})))
# traction amplitudes: sigma_rz = lam (d ur/dz + d uz/drho) -> T_A * dS/drho
TA = sp.simplify((lam * (sp.diff(ur, zz) + sp.diff(uz, rho))) / sp.diff(S, rho))
print("T_A - lam(f''/k^2 + f):", sp.simplify(TA - lam * (sp.diff(f, zz, 2) / k**2 + f)))
TW = sp.simplify((-P + 2 * lam * sp.diff(uz, zz)) / S)
print("T_W - [-lam/k^2 (f''' - s^2 f') + 2 lam f']:", sp.simplify(TW - (-lam / k**2 * (sp.diff(f, zz, 3) - sj**2 * sp.diff(f, zz)) + 2 * lam * sp.diff(f, zz))))
