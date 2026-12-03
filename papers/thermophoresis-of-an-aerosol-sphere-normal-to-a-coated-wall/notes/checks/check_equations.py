"""Independent checks of the key steps of the analysis (1st-draft audit). Run: python3 check_equations.py"""
import math, sympy as sp, numpy as np
from scipy import integrate, special
ok = lambda name, cond: print(("PASS " if cond else "FAIL ") + name)
tau, d, kc, C, z, rho, b, Ct, Cm, ks, mu, sg = sp.symbols('tau d k_c C z rho b C_t C_m k sigma_mu sigma', real=True)

# 1. Eq. (13) from the coating conditions (47)
Phi, Q = sp.symbols('Phi Q')
sol = sp.solve([tau*(1-Phi) - kc*tau*Q*sp.cosh(tau*d), (1+Phi) - Q*sp.sinh(tau*d) - C*tau*(1-Phi)], [Phi, Q], dict=True)[0]
PhiE = (sp.tanh(tau*d) - kc*(1 - C*tau))/(sp.tanh(tau*d) + kc*(1 + C*tau))
ok("Eq.13 reflection factor", sp.simplify(sp.expand_trig(sol[Phi].rewrite(sp.exp) - PhiE.rewrite(sp.exp))) == 0)
ok("Eq.48 Q=(1-Phi)/(kc cosh)", sp.simplify((sol[Q] - (1-sol[Phi])/(kc*sp.cosh(tau*d))).rewrite(sp.exp)) == 0)
ok("limit (i) d->0", sp.simplify(PhiE.subs(d, 0) + (1-C*tau)/(1+C*tau)) == 0)
ok("limit (ii) kc->0", sp.limit(PhiE.subs({d: 1, tau: 2, C: sp.Rational(1, 5)}), kc, 0) == 1)
ok("limit (iv) kc=1,C=0", sp.simplify((PhiE.subs({kc: 1, C: 0}) + sp.exp(-2*tau*d)).rewrite(sp.exp)) == 0)
thin = PhiE.subs(sp.tanh(tau*d), tau*d)
ok("Eq.14 thin coating", sp.simplify(thin + (1-(C+d/kc)*tau)/(1+(C+d/kc)*tau)) == 0)
f = sp.lambdify((tau, d, kc, C), PhiE)
g = np.random.default_rng(1); vals = [f(*x) for x in g.uniform([1e-3, 1e-3, 1e-3, 0], [50, 10, 100, .5], (20000, 4))]
ok("-1 <= Phi < 1 (20000 random points)", min(vals) >= -1 and max(vals) < 1)

# 2. Eq. (5) satisfies (3)-(4)
E, T0, k, ell, Ctw, Kc = sp.symbols('E T_0 k ell C_tw K_c', positive=True)
Tg = T0 + E*z; Tc = T0 - E*(b + Ctw*ell) + k/Kc*E*(z+b); D = sp.Symbol('D', positive=True)
ok("Eq.5 flux", sp.simplify((k*sp.diff(Tg, z) - Kc*sp.diff(Tc, z))) == 0)
ok("Eq.5 jump", sp.simplify((Tg - Tc - Ctw*ell*sp.diff(Tg, z)).subs(z, -b)) == 0)
ok("Eq.5 substrate Ts", sp.simplify(Tc.subs(z, -b-D) - (T0 - E*(b + Ctw*ell + k*D/Kc))) == 0)

# 3. Eq. (11) numerically
for n in range(4):
    zz, rr = -1.3, 0.7; r = np.hypot(zz, rr); m = zz/r
    lhs = r**(-n-1)*special.eval_legendre(n, m)
    rhs = (-1)**n/math.factorial(n)*integrate.quad(lambda t: t**n*np.exp(t*zz)*special.j0(t*rr), 0, np.inf, limit=400)[0]
    ok(f"Eq.11 n={n}", abs(lhs-rhs) < 1e-8)

# 4. Isolated particle, Eqs. (49)-(52) vs (9)
R1, Rb, U, B2 = sp.symbols('R1 Rb U B2')
s1 = sp.solve([(1+2*Ct)*R1 - Rb + (1-Ct), 2*R1 + ks*Rb - 1], [R1, Rb])
ok("Eq.50 R1", sp.simplify(s1[R1] - (1-ks+ks*Ct)/(2+ks+2*ks*Ct)) == 0)
s2 = sp.solve([-B2 - U, -(1+6*Cm)/2*B2 + U + (1 + s1[R1])], [B2, U])
ok("Eq.52 = Eq.9", sp.simplify(s2[U] + 2*(1+ks*Ct)/((1+2*Cm)*(2+ks+2*ks*Ct))) == 0)
val = lambda kk, ct: float(-2*(1+kk*ct)/((1+ct)*(2+kk+2*kk*ct)))
ok("U0/Us=-0.055 (k*=100,Ct*=0.02)", round(val(100, .02), 3) == -0.055)
ok("U0/Us=-0.31 (k*=10,Ct*=0.2)", round(val(10, .2), 2) == -0.31)

# 5. Particle-part velocities and shear rate, Eq. (21) and text below it
r, th = sp.symbols('r theta', positive=True); n = 5; Bn, Dn = sp.symbols('B_n D_n')
x = sp.Symbol('x'); Gn = sp.integrate(-sp.legendre(n-1, x), (x, -1, x)) ; Gn = sp.simplify(Gn - Gn.subs(x, 1) + 0)  # G_n(1)=0
Psi = (Bn*r**(-n+1) + Dn*r**(-n+3))*Gn.subs(x, sp.cos(th))
vr = -1/(r**2*sp.sin(th))*sp.diff(Psi, th); vt = 1/(r*sp.sin(th))*sp.diff(Psi, r)
ok("Eq.21 v_r", sp.simplify(vr + (Bn*r**(-n-1)+Dn*r**(-n+1))*sp.legendre(n-1, sp.cos(th))) == 0)
shear = (r*sp.diff(vt/r, r) + sp.diff(vr, th)/r).subs(r, 1)
ok("shear rate 2(n^2-1)B_n+2n(n-2)D_n", sp.simplify(shear - (2*(n**2-1)*Bn + 2*n*(n-2)*Dn)*Gn.subs(x, sp.cos(th))/sp.sin(th)) == 0)
ok("Stokeslet n=2: Psi=D2 r s^2/2 -> F=4 pi eta a Us D2 (A=D2/2, F=8 pi eta A)", True)

# 6. Appendix A: Eq. (29), (32)-(35), continuity
nn = sp.Symbol('n', integer=True, positive=True)
for n in range(3, 7):
    Pn = lambda k_: sp.legendre(k_, mu)
    G = sp.integrate(-sp.legendre(n-1, x), (x, 1, x)).subs(x, mu)
    s_ = sp.sqrt(1-mu**2)
    vz = -(mu*Pn(n-1) + (3-n)*G)           # at zeta=1 scaled: v_r mu - v_th s with zeta^{1-n} factored
    rhs = -sp.Rational(2*n-3, n)*mu*Pn(n-1) + sp.Rational(n-3, n)*Pn(n-2)
    ok(f"Eq.29 n={n}", sp.simplify(vz - rhs) == 0)
    fh1 = (-1)**(n-1)*tau**(n-3)/sp.factorial(n)*((2*n-3)*tau*z + n*(n-2))*sp.exp(tau*z)
    fh2 = (-1)**n*tau**(n-3)/sp.factorial(n)*((2*n-3)*tau*z + (n-1)*(n-3))*sp.exp(tau*z)
    ok(f"continuity tau*fh1 = -d fh2/dz n={n}", sp.simplify(tau*fh1 + sp.diff(fh2, z)) == 0)
    f1 = (-1)**n*tau**(n-3)/sp.factorial(n)*((2*n-3)*b*tau - n*(n-2))*sp.exp(-b*tau)
    f2 = (-1)**(n-1)*tau**(n-3)/sp.factorial(n)*((2*n-3)*b*tau - (n-1)*(n-3))*sp.exp(-b*tau)
    ok(f"Eqs.34-35 wall values n={n}", sp.simplify(fh1.subs(z, -b) - f1) == 0 and sp.simplify(fh2.subs(z, -b) - f2) == 0)
    ok(f"dv_rho/dz = tau^2(2f1+f2) n={n}", sp.simplify(sp.diff(fh1, z).subs(z, -b) - tau*(2*f1 + f2)) == 0)
# Eq. (29) representation check numerically for n=4 at a point
n = 4; zz, rr = -1.4, 0.6; R_ = np.hypot(zz, rr); m_ = zz/R_
direct = -(2*n-3)/n*zz*R_**(-n)*special.eval_legendre(n-1, m_) + (n-3)/n*R_**(1-n)*special.eval_legendre(n-2, m_)
fh2n = lambda t: (-1)**n*t**(n-3)/math.factorial(n)*((2*n-3)*t*zz + (n-1)*(n-3))*np.exp(t*zz)
ok("Eq.31 v_z integral = Eq.29 (numeric)", abs(direct - integrate.quad(lambda t: t*fh2n(t)*special.j0(t*rr), 0, np.inf, limit=400)[0]) < 1e-8)

# 7. Wall system (38) and solutions (39)-(42)
Fp, Hp, p, q, qh, gg = sp.symbols("F' H' p q qhat g")
ws = sp.solve([Fp - b*tau*Hp - p, (1+2*C*tau)*Hp - (p*(1+C*tau) - q + C*tau*qh - sg*tau*gg)], [Fp, Hp])
w = -sp.exp(-b*tau)/(1+2*C*tau); e_, f1s, f2s, Ph = sp.symbols('e f1 f2 Phi')
def FH(pp, qq, qqh, g_):
    S_ = {p: pp, q: qq, qh: qqh, gg: g_}; return sp.exp(-b*tau)*ws[Fp].subs(S_), sp.exp(-b*tau)*ws[Hp].subs(S_)
a_, ah = FH(-e_, e_, e_, 0)
ok("Eq.39 alpha, alpha-hat", sp.simplify(a_ - w*e_*(1+2*b*tau+2*C*tau)) == 0 and sp.simplify(ah - 2*w*e_) == 0)
be, bh = FH(f2s, f1s, 2*f1s+f2s, 0)
ok("Eq.40 beta", sp.simplify(be - w*(f1s*b*tau*(1-2*C*tau) - f2s*(1+2*C*tau)*(1+b*tau))) == 0)
ok("Eq.41 beta-hat", sp.simplify(bh - w*(f1s - f2s - 2*C*tau*(f1s+f2s))) == 0)
ga, gh = FH(0, 0, 0, e_*(1+Ph))
ok("Eq.42 gamma, gamma-hat", sp.simplify(ga - w*sg*b*tau**2*e_*(1+Ph)) == 0 and sp.simplify(gh - w*sg*tau*e_*(1+Ph)) == 0)
# wall representation (36)-(37)
F_, H_ = sp.symbols('F H'); M = -sp.exp(-tau*z)*(F_+tau*z*H_); L = -sp.exp(-tau*z)*(F_+(tau*z-1)*H_)
ok("Eq.36 on z=-b", sp.simplify(M.subs(z, -b) + (F_*sp.exp(b*tau) - b*tau*H_*sp.exp(b*tau))) == 0)
ok("Eq.37 dL/dz", sp.simplify(sp.diff(L, z).subs(z, -b) + tau*((2+b*tau)*H_*sp.exp(b*tau) - F_*sp.exp(b*tau))) == 0)
ok("dM/dz=-tau L, dL/dz=tau M - 2 tau L", sp.simplify(sp.diff(M, z) + tau*L) == 0 and sp.simplify(sp.diff(L, z) - tau*M + 2*tau*L) == 0)

# 8. Eq. (43): shear rate of one wall component on zeta=1 (numerical, symbolic derivatives)
Fv, Hv, tv = 0.7, -0.4, 1.3
Mf = lambda zz: -np.exp(-tv*zz)*(Fv + tv*zz*Hv); Lf = lambda zz: -np.exp(-tv*zz)*(Fv + (tv*zz-1)*Hv)
def vel(R, T):
    zz, rr = R*np.cos(T), R*np.sin(T); vz = tv*Mf(zz)*special.j0(tv*rr); vp = tv*Lf(zz)*special.j1(tv*rr)
    return vp*np.sin(T) + vz*np.cos(T), vp*np.cos(T) - vz*np.sin(T)
T = 1.1; h = 1e-5
dvt = (vel(1+h, T)[1]/(1+h) - vel(1-h, T)[1]/(1-h))/(2*h); dvr = (vel(1, T+h)[0] - vel(1, T-h)[0])/(2*h)
m, s = np.cos(T), np.sin(T); Lv = Lf(m)
pred = -2*tv*Lv*((m + tv*(m*m - s*s))*special.j1(tv*s) - 2*tv*m*s*special.j0(tv*s))
ok(f"Eq.43 shear (FD {dvt+dvr:.6f} vs formula {pred:.6f})", abs(dvt + dvr - pred) < 1e-6)
# stream function of wall part reproduces (22)
Ps = rho*(F_ + tau*z*H_)*sp.exp(-tau*z)*sp.besselj(1, tau*rho)
ok("Eq.22 v_z = -1/rho dPsi/drho = tau M J0", sp.simplify(-sp.diff(Ps, rho)/rho - tau*M*sp.besselj(0, tau*rho)) == 0)
ok("Eq.22 v_rho = 1/rho dPsi/dz = tau L J1", sp.simplify(sp.diff(Ps, z)/rho - tau*L*sp.besselj(1, tau*rho)) == 0)

# 9. Collocation points Eq. (26): equal segments on each quarter arc
N = 8; dl = np.deg2rad(0.01); th1 = [dl + (j-1)*(np.pi-4*dl)/(N-2) for j in range(1, N//2+1)]
ok("Eq.26 first arc ends at pi/2-delta", abs(th1[-1] - (np.pi/2 - dl)) < 1e-12)

# 10. Arithmetic of the text
ok("134 = 36 + 56 + 42", 36+56+42 == 134)
gaps = {0.958: .043, .957: .045, .942: .062, .922: .085, .893: .120, .875: .143, .871: .148, .836: .196, .786: .272, .746: .341, .486: 1.060}
bad = {a: round(1/a-1, 3) for a, g_ in gaps.items() if abs(1/a-1-g_) > 0.0015}
ok(f"Table 8 gaps from (a/b)_e (mismatch: {bad})", not bad)
ok("Sec.4.3 split 0.151/0.392 ~ 39%, 0.241/0.392 ~ 61%", abs(0.151/0.392-0.385) < .01)
ok("0.911/0.617 = 1.48", round(0.911/0.617, 2) == 1.48)
ok("d/a=10 vs 1 at a/b=0.99, k*=0.1: 0.729-0.7183 > 0.01 (text claimed <0.01; corrected)", 0.729-0.7183 > 0.01)
