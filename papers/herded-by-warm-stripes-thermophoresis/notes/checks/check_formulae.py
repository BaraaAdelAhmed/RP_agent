"""Independent symbolic checks of the closed forms of Sections 2-3 and Appendix A (draft-1 audit)."""
import sympy as sp

Z, X, b, F, G, k, z, x, U = sp.symbols("Z X beta F G k z x U", real=True)
kap, Ct, lam, Cs, Ch, l = sp.symbols("kappa Ct lambda C_s C_h l", positive=True)
ok = lambda e: sp.simplify(e) == 0

# creep cell (eq:creep_psi, eq:creep_cell): biharmonic, wall values, velocity components
psi = b * U * z * sp.exp(-k * z) * sp.cos(k * x)
lap = lambda f: sp.diff(f, x, 2) + sp.diff(f, z, 2)
u, w = sp.diff(psi, z), -sp.diff(psi, x)
print("creep biharmonic       ", ok(lap(lap(psi))))
print("creep u on wall        ", ok(u.subs(z, 0) - b * U * sp.cos(k * x)), " w on wall", ok(w.subs(z, 0)))
print("creep components       ", ok(u - b * U * sp.exp(-k * z) * (1 - k * z) * sp.cos(k * x)),
      ok(w - b * U * sp.exp(-k * z) * k * z * sp.sin(k * x)))

# point mobilities (eq:point_mobility) and Hamiltonian (eq:point_psi)
fx = sp.exp(-Z) * (b * (1 - Z) - F); fz = sp.exp(-Z) * (b * Z + F)
Psi = sp.exp(-Z) * sp.cos(X) * (b * Z + F) + G * X
print("dfz/dZ = fx            ", ok(sp.diff(fz, Z) - fx))
print("Hamiltonian X', Z'     ", ok(sp.diff(Psi, Z) - fx * sp.cos(X)), ok(-sp.diff(Psi, X) - (fz * sp.sin(X) - G)))
Zc = sp.solve(sp.Eq(fx, 0), Z)[0]
print("Z_c = 1 - F/beta       ", ok(Zc - (1 - F / b)))
print("G_c^pt                  ", ok(fz.subs(Z, Zc) - b * sp.exp(F / b - 1)))
det = -fz.subs(Z, Zc) * sp.diff(fx, Z).subs(Z, Zc)
print("det = beta^2 e^{-2Zc}  ", ok(det - b**2 * sp.exp(-2 * Zc)))

# exact structure: trace (eq:trace) for general f_x, f_z, m at the focus
fxf, fzf, mf = sp.Function("fx")(Z), sp.Function("fz")(Z), sp.Function("m")(Z)
Xs = sp.Symbol("Xs")
J = sp.Matrix([[-fxf * sp.sin(Xs), sp.diff(fxf, Z) * sp.cos(Xs)],
               [fzf * sp.cos(Xs), sp.diff(fzf, Z) * sp.sin(Xs) - G * sp.diff(mf, Z)]])
tr = J.trace().subs(sp.sin(Xs), G * mf / fzf)
tr = tr.subs(fxf, 0)                                      # at Z* f_x = 0
target = G * mf * sp.diff(sp.log(fzf / mf), Z)
print("trace formula          ", ok(sp.expand(tr - target)))
dfx = sp.Symbol("dfx")                                     # f_x'(Z*), kept apart from f_x(Z*) = 0
detJ = J.det().subs(sp.diff(fxf, Z), dfx).subs(fxf, 0)
print("det at focus           ", ok(detJ + sp.cos(Xs)**2 * fzf * dfx))
# hot line X = pi/2: diagonal Jacobian, eigenvalues -f_x and m (f_z/m)'
Jh = J.subs(Xs, sp.pi / 2)
print("hot-line diagonal      ", ok(Jh[0, 1]), ok(Jh[1, 0]), ok(Jh[0, 0] + fxf),
      ok(sp.expand(Jh[1, 1].subs(G, fzf / mf) - mf * sp.diff(fzf / mf, Z))))

# reflection ratio (eq:reflection_ratio) from the jump and flux conditions (eq:app_jump, eq:app_flux)
al, bl, al_p = sp.symbols("alpha b a_p")
sol = sp.solve([al + bl - al_p - Ct * (l * al - (l + 1) * bl), l * al - (l + 1) * bl - kap * l * al_p], [bl, al_p], dict=True)[0]
R = l * (1 - kap + kap * Ct * l) / (kap * l + l + 1 + kap * Ct * l * (l + 1))
print("R_l                    ", ok(sol[bl] / al - R))
R1 = R.subs(l, 1)
print("1+R_1                  ", ok(1 + R1 - 3 * (1 + kap * Ct) / (2 + kap + 2 * kap * Ct)))
# isolated velocity (eq:app_uiso) from w = [Cs(1+R1) + 3 lam Ch R1] (I-nn).G and U = -2/3 B/(1+2 lam)
Uiso = -sp.Rational(2, 3) * (Cs * (1 + R1) + 3 * lam * Ch * R1) / (1 + 2 * lam)
Fbrock = 2 * ((1 + Ct * kap) + (lam * Ch / Cs) * (1 + Ct * kap - kap)) / ((1 + 2 * lam) * (2 + kap + 2 * Ct * kap))
print("Brock F (eq:brock)     ", ok(Uiso + Cs * Fbrock))
# l = 1 coefficient of the curvature term: (l-1) - (l+2) R_l at l = 1 is -3 R_1
print("stress-slip l=1 coeff   ", ok(((l - 1) - (l + 2) * R).subs(l, 1) + 3 * R1))
