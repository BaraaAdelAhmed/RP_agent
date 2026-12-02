"""Independent symbolic check of the isolated-sphere velocity, Eq. (U0), and of the dipole strength sigma."""
import sympy as sp
r, th, a, E, k, ct, cm, Cs, Ch, U, s, R = sp.symbols('r theta a E kstar Ctstar Cmstar C_s C_h U sigma R')
T = -E * sp.sin(th) * (r - s * a**3 / r**2)          # gas temperature disturbance incl. imposed field (cos phi omitted)
Tp = E * sp.sin(th) * R * r
eqs = [sp.Eq(k * sp.diff(Tp, r).subs(r, a), sp.diff(T, r).subs(r, a)),
       sp.Eq((T - Tp).subs(r, a), ct * a * sp.diff(T, r).subs(r, a))]       # T - T_p = C_t l dT/dr
sol = sp.solve([e.subs(th, sp.pi / 2) for e in eqs], [s, R], dict=True)[0]
sig = sp.simplify(sol[s]); print('sigma =', sig)
# tangential creep and thermal-stress slip amplitudes (theta comp, coefficient of cos(theta) cos(phi)), nu/T0 = 1
creep = Cs * sp.diff(T, th).subs(r, a) / a
stress = -cm * a * Ch * sp.diff(sp.diff(T, th) / r, r).subs(r, a)
W = sp.simplify((creep + stress) / sp.cos(th))        # = W_x * (e_x)_theta / cos(theta) -> W_x
# force-free sphere: -U/2 = U + W_x + 3 cm U
Usol = sp.solve(sp.Eq(-U / 2, U + W + 3 * cm * U), U)[0]
Uexp = 2 * E * (Cs * (1 + ct * k) + cm * Ch * (1 + ct * k - k)) / ((1 + 2 * cm) * (2 + k + 2 * ct * k))
print('U0 check (should be 0):', sp.simplify((Usol - Uexp).subs(s, sig)))
