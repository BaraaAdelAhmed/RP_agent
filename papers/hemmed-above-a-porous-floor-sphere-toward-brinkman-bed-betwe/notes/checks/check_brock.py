"""Independent check of Brock's unbounded thermophoretic velocity, Eq. (eq:brock), and of the dipole strength A.
Axisymmetric sphere r=1 in unbounded gas, T_inf = z (gradient 1), slip conditions of Eq. (eq:vsphere):
  v.n = U.n,  v_t - Cm*Kn*tau_rt = U_t + Cs*(1/r) dT/dtheta  (on r=1),  tau = grad v + grad v^T.
Unknown U from force-free condition. Uses the general axisymmetric Stokes solution with stream function."""
import sympy as sp
r, th = sp.symbols('r theta', positive=True)
U, ks, ct, cm, cs = sp.symbols('U kstar CtKn CmKn Cs')
# --- temperature: T = r cos th + A cos th / r^2 outside, Tp = B r cos th inside
A, B = sp.symbols('A B')
T = (r + A/r**2)*sp.cos(th); Tp = B*r*sp.cos(th)
eqs = [sp.Eq((T - Tp - ct*sp.diff(T, r)).subs(r, 1), 0), sp.Eq((sp.diff(T, r) - ks*sp.diff(Tp, r)).subs(r, 1), 0)]
sol = sp.solve(eqs, [A, B], dict=True)[0]
Aval = sp.simplify(sol[A]); print('A =', Aval)
print('paper A = (1/k*-1+CtKn)/(1+2CtKn+2/k*):', sp.simplify(Aval - (1/ks - 1 + ct)/(1 + 2*ct + 2/ks)))
Ts = sp.simplify(T.subs(sol))
# --- flow in lab frame, sphere moving with U e_z; stream function psi = (c1/r + c2 r) sin^2 th  (decaying Stokes solutions)
c1, c2 = sp.symbols('c1 c2')
psi = (c1/r + c2*r)*sp.sin(th)**2
vr = sp.diff(psi, th)/(r**2*sp.sin(th)); vt = -sp.diff(psi, r)/(r*sp.sin(th))
# strain-rate tensor component tau_rtheta = r d/dr(vt/r) + (1/r) dvr/dth   (tau = grad v + grad v^T)
trt = r*sp.diff(vt/r, r) + sp.diff(vr, th)/r
Ur, Ut = U*sp.cos(th), -U*sp.sin(th)
creep = cs*sp.diff(Ts, th)/r
e1 = sp.simplify((vr - Ur).subs(r, 1)/sp.cos(th))
e2 = sp.simplify((vt - cm*trt - Ut - creep).subs(r, 1)/sp.sin(th))
s = sp.solve([e1, e2], [c1, c2], dict=True)[0]
# force-free: the Stokeslet (r sin^2 term, c2) must vanish  -> F = -8 pi c2 (up to sign)
Usol = sp.solve(sp.Eq(s[c2], 0), U)[0]
Ustar = sp.simplify(-Usol)
print('U0 (computed) =', sp.factor(Ustar))
paper = 2*cs*(1 + ct*ks)/((1 + 2*cm)*(2 + ks + 2*ct*ks))
brock3 = 2*cs*(1 + ct*ks)/((1 + 3*cm)*(2 + ks + 2*ct*ks))
print('computed - paper(1+2Cm):', sp.simplify(Ustar - paper))
print('computed - Brock(1+3Cm):', sp.simplify(Ustar - brock3))
# Basset drag with slip length l: should be (1+2l)/(1+3l) with the same tau definition
