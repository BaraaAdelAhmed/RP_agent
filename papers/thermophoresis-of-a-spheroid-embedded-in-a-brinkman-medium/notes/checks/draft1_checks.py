"""Independent checks of key equations for the 1st-draft audit (sympy/numpy only, no solver)."""
import sympy as sp
e, z, a, k, Ct, Cm, Ch = sp.symbols('epsilon zeta alpha k C_t C_m C_h')
# eq:surface expansion
r0 = ((1 - z**2) / (1 + e)**2 + z**2) ** sp.Rational(-1, 2)
G2 = (1 - z**2) / 2; G4 = (1 - z**2) * (5 * z**2 - 1) / 8
print("surface O(e^2):", sp.simplify(sp.series(r0, e, 0, 3).removeO() - (1 + 2*e*G2 - sp.Rational(3, 5)*e**2*(G2 + 4*G4))))
# eq:normal (n_theta = sin r0'/r0 n_r, n_r)
dr0 = sp.diff(r0, z); s2 = 1 - z**2
nr = (1 + s2 * dr0**2 / r0**2) ** sp.Rational(-1, 2)
print("n_r O(e^2):", sp.simplify(sp.series(nr, e, 0, 3).removeO() - (1 - 2*e**2*z**2*s2)))
print("n_theta/sin:", sp.simplify(sp.series(dr0 / r0 * nr, e, 0, 3).removeO() + z*(2*e + e**2*(8*G2 - 3))))
print("r0' O(e^2):", sp.simplify(sp.series(dr0, e, 0, 3).removeO() - (-2*e*z - 3*e**2*z*(1 - 2*z**2))))
# eq:U0 limits
D1 = 2 + k + 2*k*Ct
U0 = 18*(1 + a)*(1 + k*Ct - Ch*(1 - k + k*Ct)) / (D1*(a**2 + 9*a + 9 + Cm*(a**3 + 3*a**2 + 18*a + 18)))
print("alpha->0:", sp.simplify(U0.subs(a, 0) - 2*(1 + k*Ct - Ch*(1 - k + k*Ct))/((1 + 2*Cm)*D1)))
N = 1 + k*Ct - Ch*(1 - k + k*Ct)
print("Darcy Cm=0:", sp.limit(U0.subs(Cm, 0) * a, a, sp.oo) - 18*N/D1)
print("Darcy Cm>0:", sp.simplify(sp.limit(U0 * a**2, a, sp.oo) - 18*N/(D1*Cm)))
# eq:U1hook asymptotes
U1 = -36*a**2*(2*a + 3) / (5*(a**2 + 9*a + 9)**2)
print("U1 small:", sp.series(U1, a, 0, 3), " large:", sp.limit(U1*a, a, sp.oo), " U1/U0:", sp.limit(U1/U0.subs({k:0,Ct:0,Cm:0,Ch:0}), a, sp.oo))
# added-mass law for sphere reproduces U0 (hook)
M = 2*sp.pi/3; R = 2*sp.pi/3*(a**2 + 9*a + 9)
print("added-mass sphere:", sp.simplify(1 - a**2*M/R - U0.subs({k:0,Ct:0,Cm:0,Ch:0})))
# a1^(1) for insulating spheroid from Lamb: a1 = (M+V)/(4 pi), prolate/oblate formula derivative at chi=1
import numpy as np
def lamb(chi):
    if chi < 1:
        ee = np.sqrt(1 - chi**2); a0 = 2*(1 - ee**2)/ee**3*(0.5*np.log((1 + ee)/(1 - ee)) - ee)
    else:
        ee = np.sqrt(1 - 1/chi**2); a0 = 2/ee**2*(1 - np.sqrt(1 - ee**2)/ee*np.arcsin(ee))
    V = 4*np.pi/3*chi**2
    return (a0/(2 - a0)*V + V)/(4*np.pi)
h = 1e-3
print("da1/deps (Lamb) =", (lamb(1 + h) - lamb(1 - h))/(2*h), " Eq.(Tcoef) k=0: 6/5 = 1.2")
