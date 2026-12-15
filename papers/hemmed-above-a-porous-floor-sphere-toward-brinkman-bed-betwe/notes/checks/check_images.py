"""Independent checks of Appendix A.
1. The incident-spectra table: the Hankel synthesis of each tabulated spectrum must reproduce the generator
   G^phi, G^z, G^d of Eq. (eq:generators) evaluated directly (sympy derivatives), at points below the source.
2. The poloidal 4x4 system and the toroidal closed form, derived symbolically from the representations
   (eq:refl), (eq:trans) and the bed conditions (eq:bed)."""
import numpy as np, sympy as sp
from scipy.integrate import quad
from scipy.special import jv

x, y, z = sp.symbols('x y z', real=True)
h = 2.0
X = sp.Matrix([x, y, z - h]); R = sp.sqrt(X.dot(X))
D = lambda f: sp.diff(f, x) + sp.I*sp.diff(f, y)
def Dm(f, m):
    for _ in range(m): f = D(f)
    return f
def Dz(f, j): return sp.diff(f, z, j) if j else f
def stokeslet(fvec): return fvec/R + (fvec.dot(X))*X/R**3
ez = sp.Matrix([0, 0, 1]); ed = sp.Matrix([1, sp.I, 0])
def gen(kind, m, j):
    if kind == 'phi':
        H = Dz(Dm(1/R, m), j); return sp.Matrix([sp.diff(H, v) for v in (x, y, z)])
    if kind == 'z':
        S = stokeslet(ez); return S.applyfunc(lambda c: Dz(Dm(c, m), j))
    S = stokeslet(ed); return S.applyfunc(lambda c: Dz(Dm(c, m - 1), j))
def coeffs(kind, j, k, zz):
    s = zz - h
    if kind == 'phi': return 1j*k, 0, k
    if kind == 'z': return -1j*j - 1j*k*s, 0, 1 - j - k*s
    return -1j*(j + 1)/k - 1j*s, 2/k, -j/k - s
def synth(kind, m, j, px, py, pz):
    rho, ph = np.hypot(px, py), np.arctan2(py, px)
    c = lambda k: (1j**m)*k**(m + j - 1)*np.exp(k*(pz - h))/(2*np.pi)
    def integ(nu, fn):
        re = quad(lambda k: (fn(k)*c(k)*k*jv(nu, k*rho)).real, 0, np.inf, limit=400)[0]
        im = quad(lambda k: (fn(k)*c(k)*k*jv(nu, k*rho)).imag, 0, np.inf, limit=400)[0]
        return 2*np.pi*(1j**nu)*np.exp(1j*nu*ph)*(re + 1j*im)
    l = lambda k: coeffs(kind, j, k, pz)[0]; t = lambda k: coeffs(kind, j, k, pz)[1]; w = lambda k: coeffs(kind, j, k, pz)[2]
    vz = integ(m, w)
    vp = integ(m + 1, lambda k: l(k) + 1j*t(k))     # v_x + i v_y
    vm = integ(m - 1, lambda k: l(k) - 1j*t(k))     # v_x - i v_y
    return np.array([(vp + vm)/2, (vp - vm)/(2j), vz])
pt = (0.7, -0.4, 0.6)
worst = 0
for kind, ms in (('phi', range(0, 3)), ('z', range(0, 3)), ('d', range(1, 4))):
    for m in ms:
        for j in range(0, 3):
            exact = np.array([complex(sp.N(c.subs({x: pt[0], y: pt[1], z: pt[2]}))) for c in gen(kind, m, j)])
            num = synth(kind, m, j, *pt)
            err = np.max(np.abs(num - exact))/np.max(np.abs(exact))
            worst = max(worst, err)
            print(f"G^{kind}_{m}{j}: rel. error {err:.1e}")
print("worst spectral-table error:", f"{worst:.1e}")

# ---- 2. symbolic derivation of the bed conditions
k, a, g, S, C, zz = sp.symbols('kappa alpha gamma S C z', positive=True)
lam = sp.sqrt(k**2 + a**2/g)
Psi, F, P, G, W, Q = sp.symbols('Psi F P G W Q')
l0, w0, p0, t0, l0p, w0p, t0p, T0 = sp.symbols('l0 w0 p0 t0 l0p w0p t0p T0')
E = sp.exp(-k*zz)
lg = sp.I*k*(zz*Psi + F)*E; wg = -(Psi + k*F + k*zz*Psi)*E; pg = -2*k*Psi*E; tg = -sp.I*k*W*E
lb = sp.I*k*P*sp.exp(k*zz) + sp.I*k*lam*G*sp.exp(lam*zz); wb = k*P*sp.exp(k*zz) + k**2*G*sp.exp(lam*zz)
pb = -a**2*P*sp.exp(k*zz); tb = -sp.I*k*Q*sp.exp(lam*zz)
at0 = lambda e: sp.simplify(e.subs(zz, 0))
# incident values enter linearly through l0, w0, p0 and derivatives l0p, w0p
row1 = at0(l0 + lg - lb)
row2 = at0(w0 + wg - wb)
row3 = at0((-p0 + 2*w0p) + (-pg + 2*sp.diff(wg, zz)) - (-pb + 2*g*sp.diff(wb, zz)))
taug = (l0p + sp.I*k*w0) + sp.diff(lg, zz) + sp.I*k*wg
taub = sp.diff(lb, zz) + sp.I*k*wb
row4 = at0(taug - g*taub - S*(lb - C*sp.I*k*T0))
Mpaper = sp.Matrix([[0, sp.I*k, -sp.I*k, -sp.I*k*lam], [-1, -k, -k, -k**2],
                    [2*k, 2*k**2, -(a**2 + 2*g*k**2), -2*g*lam*k**2],
                    [0, -2*sp.I*k**2, -2*sp.I*g*k**2 - sp.I*S*k, -sp.I*g*k*(lam**2 + k**2) - sp.I*S*k*lam]])
rhs = -sp.Matrix([l0, w0, 2*w0p - p0, l0p + sp.I*k*w0 + sp.I*k*S*C*T0])
paper_rows = Mpaper*sp.Matrix([Psi, F, P, G]) - rhs
for i, rw in enumerate((row1, row2, row3, row4)):
    print(f"poloidal row {i+1}: derived - paper = {sp.simplify(sp.expand(rw - paper_rows[i]))}")
c1 = at0(t0 + tg - tb)
c2 = at0((t0p + sp.diff(tg, zz)) - g*sp.diff(tb, zz) - S*tb)
sol = sp.solve([c1, c2], [W, Q], dict=True)[0]
print("toroidal Q:", sp.simplify(sol[Q] - (-(k*t0 + t0p)/(sp.I*k*(k + g*lam + S)))))
print("toroidal W:", sp.simplify(sol[W] - (sol[Q] + t0/(sp.I*k))))
print("long-wave friction kappa+gamma*lambda+S at kappa->0:", sp.simplify(sp.limit(k + g*lam + S, k, 0)), "(S=beta*alpha)")
