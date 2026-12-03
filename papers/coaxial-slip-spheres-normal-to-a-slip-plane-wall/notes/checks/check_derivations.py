"""Symbolic checks of the derivations in Secs. 3-4 and Appendices A, B, E (sympy)."""
import sympy as sp

ok = []
def check(name, expr):
    e = sp.simplify(expr)
    ok.append((name, e == 0)); print(f"{'OK ' if e == 0 else 'BAD'} {name}" + ("" if e == 0 else f": residual {e}"))

# --- Eq. (XY), (sigma): wall conditions g = 0 and dg/dz = (eta/beta_w) d2g/dz2 at w = 0
k, lam, b, d, dp, X, Y, w = sp.symbols('k lambda b d dprime X Y w')
h = (X + Y*k*w)*sp.exp(-k*w)
h1, h2 = sp.diff(h, w).subs(w, 0), sp.diff(h, w, 2).subs(w, 0)
sig = 2/(1 + 2*lam*k)                      # = 2 beta_w/(beta_w + 2 eta k) with lam = eta/beta_w
# B-type profile: g_p' = k b, g_p'' = k^2 b
sol = sp.solve([b + X, k*b + h1 - lam*(k**2*b + h2)], [X, Y], dict=True)[0]
check("X for B term", sol[X] + b); check("Y for B term = -sigma b", sol[Y] + sig*b)
# D-type profile: g_p' = d', g_p'' = 2k d' - k^2 d
sol = sp.solve([d + X, dp + h1 - lam*(2*k*dp - k**2*d + h2)], [X, Y], dict=True)[0]
check("Y for D term = -[d - (1-sigma) d'/k]", sol[Y] + (d - (1 - sig)*dp/k))

# --- Eq. (wall_profiles): d'_jn is the z-derivative of the D profile
n, s, z, hj = sp.symbols('n s z h_j', positive=True)
gD = s*k**(n-3)*((3-n)*(n-1) - (2*n-3)*k*z)*sp.exp(k*z)     # z measured from c_j
check("d_jn on the wall", gD.subs(z, -hj) - s*k**(n-3)*((3-n)*(n-1) + (2*n-3)*k*hj)*sp.exp(-k*hj))
check("d'_jn on the wall", sp.diff(gD, z).subs(z, -hj) - s*k**(n-2)*((2*n-3)*k*hj - n*(n-2))*sp.exp(-k*hj))

# --- Appendix A: velocity and strain of psi = r^m G_n(mu)
r, th = sp.symbols('r theta', positive=True)
for nn in (2, 3, 4, 5):
    mu = sp.cos(th)
    G = (sp.legendre(nn-2, mu) - sp.legendre(nn, mu))/(2*nn - 1)
    Pn1 = sp.legendre(nn-1, mu)
    for m in (1 - nn, 3 - nn):
        psi = r**m*G
        vr = -sp.diff(psi, th)/(r**2*sp.sin(th)); vt = sp.diff(psi, r)/(r*sp.sin(th))
        check(f"v_r n={nn} m={m}", vr + r**(m-2)*Pn1)
        check(f"v_theta n={nn} m={m}", vt - m*r**(m-2)*G/sp.sin(th))
        err = sp.diff(vr, r); ett = sp.diff(vt, th)/r + vr/r
        ert = sp.Rational(1, 2)*(r*sp.diff(vt/r, r) + sp.diff(vr, th)/r)
        check(f"e_rr n={nn} m={m}", err + (m-2)*r**(m-3)*Pn1)
        check(f"e_tt n={nn} m={m}", ett - r**(m-3)*((m-1)*Pn1 - m*mu*G/sp.sin(th)**2))
        check(f"e_rt n={nn} m={m}", ert - sp.Rational(1, 2)*(m*(m-3) + nn*(nn-1))*r**(m-3)*G/sp.sin(th))
        if m == 3 - nn:   # Stokes solution: E^4 psi = 0
            pass

# --- Eq. (rotation): components of a vector and of the strain tensor in the frame of sphere i
ti, tj = sp.symbols('theta_i theta_j')
er = lambda t: sp.Matrix([sp.sin(t), sp.cos(t)]); et = lambda t: sp.Matrix([sp.cos(t), -sp.sin(t)])
vrj, vtj, ERR, ETT, ERT = sp.symbols('v_rj v_tj e_rr e_tt e_rt')
v = vrj*er(tj) + vtj*et(tj)
E = ERR*er(tj)*er(tj).T + ETT*et(tj)*et(tj).T + ERT*(er(tj)*et(tj).T + et(tj)*er(tj).T)
phi = ti - tj
check("v_ri rotation", (er(ti).T*v)[0] - (vrj*sp.cos(phi) + vtj*sp.sin(phi)))
check("v_ti rotation", (et(ti).T*v)[0] - (-vrj*sp.sin(phi) + vtj*sp.cos(phi)))
check("e_rt rotation", sp.expand_trig((er(ti).T*E*et(ti))[0] - (sp.Rational(1, 2)*(ETT - ERR)*sp.sin(2*phi) + ERT*sp.cos(2*phi))))

# --- Appendix E: slip Poiseuille profile and flux factor g(h)
zeta, H, ls, lw, G1 = sp.symbols('zeta h ell_s ell_w Gp', positive=True)
A = -H*(H + 2*ls)/(H + ls + lw); B = lw*A
u = G1/2*(zeta**2 + A*zeta + B)
check("slip at wall", (u - lw*sp.diff(u, zeta)).subs(zeta, 0))
check("slip at sphere", (u + ls*sp.diff(u, zeta)).subs(zeta, H))
q = sp.integrate(u, (zeta, 0, H))
g = (H**2 + 4*H*(ls + lw) + 12*ls*lw)/(H*(H + ls + lw))
check("flux q = -h^3 p' g/12", q + H**3*G1*g/12)

# --- Appendix E: extensional terms
rr, a, U, dl = sp.symbols('r a U delta', positive=True)
hh = dl + rr**2/(2*a); uu = rr*U/(2*hh); up = sp.diff(uu, rr)
check("h(2u'+u/r)", hh*(2*up + uu/rr) - U*(2*dl/hh - sp.Rational(1, 2)))
check("u'-u/r", up - uu/rr + (hh - dl)*U/hh**2)

print(f"\n{sum(o for _, o in ok)}/{len(ok)} checks passed")
