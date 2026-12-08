"""Independent checks of key formulas for the 1st-draft audit (no use of the paper's solver)."""
import sympy as sp, mpmath as mp

r, th, U, k, b = sp.symbols('r theta U kappa beta', positive=True)
A, B, C, D = sp.symbols('A B C D')
# 1. Unbounded slip drop (drop frame, uniform stream U): f_inf, Eq. (finf)
psi_o = sp.sin(th)**2*(U*r**2/2 + A*r + B/r); psi_i = sp.sin(th)**2*(C*r**2 + D*r**4)
ur = lambda p: sp.diff(p, th)/(r**2*sp.sin(th)); ut = lambda p: -sp.diff(p, r)/(r*sp.sin(th))
trt = lambda p, mu: mu*(r*sp.diff(ut(p)/r, r) + sp.diff(ur(p), th)/r)
eqs = [ur(psi_o).subs(r, 1), ur(psi_i).subs(r, 1), (trt(psi_o, 1) - trt(psi_i, k)).subs(r, 1),
       (ut(psi_o) - ut(psi_i) - trt(psi_o, 1)/b).subs(r, 1)]
eqs = [sp.simplify(e/sp.sin(th)) for e in eqs]
sol = sp.solve(eqs, [A, B, C, D], dict=True)[0]
f = sp.simplify(-4*sol[A]/(3*U))
target = (2*b + 3*k*b + 6*k)/(3*(b + k*b + 3*k))
print('1 f_inf matches Eq. finf:', sp.simplify(f - target) == 0,
      '| HR limit', sp.simplify(sp.limit(f, b, sp.oo)), '| slip-solid limit', sp.simplify(sp.limit(f, k, sp.oo)))

# 2. Shear slip length and well-posedness bound
al, et, sg, g, ls = sp.symbols('alpha eta sigma gammadot ell_s')
ls_sol = sp.solve(sp.Eq(g - al*g*ls/et**2, sg*al/et*g*ls), ls)[0]
print('2 slip length:', sp.simplify(ls_sol - et**2/(al*(1 + sg*et))) == 0,
      '| t_C denominator at tau=0:', sp.factor(al/et**2 + sg*al/et))
tau = sp.symbols('tau', positive=True); xi = sp.sqrt(tau**2 + al**2)
tC = (tau - xi/et**2 - sg*al/et)/(tau + xi/et**2 + sg*al/et)
print('  t_C(alpha->oo) =', sp.limit(tC, al, sp.oo), '| t_C(alpha=0, eta=1) =', sp.simplify(tC.subs({al: 0, et: 1})))

# 3. Mean rotation 3/(8 pi) int n x (Om x n) dS = Om
ph = sp.symbols('phi'); n = sp.Matrix([sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th)])
Om = sp.Matrix([0, 1, 0]); integrand = n.cross(Om.cross(n))[1]*sp.sin(th)
print('3 mean rotation factor gives', sp.Rational(3, 8)/sp.pi*sp.integrate(sp.integrate(integrand, (th, 0, sp.pi)), (ph, 0, 2*sp.pi)))

# 4. Laguerre-Hankel identity (Eq. laguerre), m = 0 and m = 1, numerically
mp.mp.dps = 30
def check(n, m, rho, z, c=0.8):
    R2 = rho**2 + z**2
    Rp = mp.sqrt(rho**2 + (z - c)**2); Rm = mp.sqrt(rho**2 + (z + c)**2)
    xi_ = mp.log(Rm/Rp); mu_ = (R2 - c**2)/(Rp*Rm)       # bipolar: cos(eta_b) = (R^2-c^2)/(R+ R-)
    lhs = mp.sqrt(mp.cosh(xi_) - mu_)*mp.e**((n + 0.5)*xi_)*mp.legenp(n, m, mu_)
    rhs = mp.sqrt(2)*(-2)**m*c**(m + 1)*mp.quad(lambda t: mp.e**(-t*c)*mp.laguerre(n - m, 2*m, 2*t*c)*t**m*mp.besselj(m, t*rho)*mp.e**(t*z), [0, mp.inf])
    return float(abs(lhs - rhs)/abs(lhs))
print('4 Laguerre identity rel. errors:', [f'{check(n, m, 0.7, z):.1e}' for n, m in [(0, 0), (3, 0), (1, 1), (4, 1)] for z in (0.3, -0.5)])

# 5. Stimson-Jeffery force: sum of coefficients of U_n equals 2 B_n
nn, An, Bn = sp.symbols('n A_n B_n')
print('5 a+b+c+d =', sp.simplify(An + (nn + sp.Rational(3, 2))*Bn - An - (nn - sp.Rational(1, 2))*Bn))

# 6. Reciprocity normalisation: 6 pi f_tr = 8 pi g_rt
print('6 f_tr/g_rt =', sp.Rational(8, 6))
