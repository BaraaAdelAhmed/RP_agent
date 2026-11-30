"""Independent boundary-collocation solver for two coaxial soft particles (slip core + Brinkman shell) in an
unbounded Brinkman medium with the Brinkman-Brinkman stress jump (Ahmadi et al.).

Dimensionless: lengths scaled by b1, velocities by U1, mu_3 = 1.  O1 at z=0, O2 at z=h (above).
moving=True  : shell Darcy term acts on u - U_k e_z (translating shell matrix; reproduces Neale et al. 1973).
moving=False : shell Darcy term acts on u (matrix at rest), as in the source manuscript.
Neighbour fields are rotated into the local frame (velocity and full stress tensor, incl. tau_thetatheta).
"""
import numpy as np
from scipy.special import kve, ive, eval_legendre

def G(n, z):
    return (eval_legendre(n-2, z) - eval_legendre(n, z))/(2*n-1)

def mode(kind, n, r, al, rref):
    """f, f', f'' and pressure coefficient pc (p = mu*al^2*pc*P_{n-1}) for one radial function.
    kind: 'rn','r1n','K','I'.  Bessel functions exponentially scaled relative to radius rref."""
    if kind == 'rn':
        return r**n, n*r**(n-1), n*(n-1)*r**(n-2), r**(n-1)/(n-1)
    if kind == 'r1n':
        return r**(1-n), (1-n)*r**(-n), n*(n-1)*r**(-n-1), -r**(-n)/n
    nu = n-0.5
    if kind == 'K':
        sc = np.exp(-al*(r-rref))/kve(nu, al*rref)
        Kn, Kp = kve(nu, al*r)*sc, kve(nu+1, al*r)*sc
        f = np.sqrt(r)*Kn; fp = (n*Kn - al*r*Kp)/np.sqrt(r)
    else:
        sc = np.exp(al*(r-rref))/ive(nu, al*rref)
        In, Ip = ive(nu, al*r)*sc, ive(nu+1, al*r)*sc
        f = np.sqrt(r)*In; fp = (n*In + al*r*Ip)/np.sqrt(r)
    fpp = (n*(n-1)/r**2 + al**2)*f
    return f, fp, fpp, 0.0

def fields(kind, n, r, th, al, mu, rref):
    """u_r, u_th, tau_rr, tau_rth, tau_thth for psi = f(r) G_n(cos th)."""
    f, fp, fpp, pc = mode(kind, n, r, al, rref)
    z = np.cos(th); s = np.sin(th)
    P = eval_legendre(n-1, z); g = G(n, z)
    p = mu*al**2*pc*P
    ur = -f*P/r**2
    ut = fp*g/(r*s)
    trt = mu*g/(r*s)*(fpp - 2*fp/r + n*(n-1)*f/r**2)
    trr = -p - 2*mu*(fp/r**2 - 2*f/r**3)*P
    ttt = -p + 2*mu/r**2*(fp*(P - z*g/(1-z**2)) - f*P/r)
    return np.array([ur, ut, trr, trt, ttt])

def rotate(F, c, s):
    ur, ut, trr, trt, ttt = F
    return np.array([c*ur + s*ut, -s*ur + c*ut,
                     c*c*trr + 2*c*s*trt + s*s*ttt,
                     c*s*(ttt - trr) + (c*c - s*s)*trt])

def solve(delta, Ur, a1, a2, b2, al1, al2, al3, lam1, lam2, xi, gamma=0.05, phi=None, N=24, moving=True):
    b = [1.0, b2]; a = [a1, a2]; al = [al1, al2]; lam = [lam1, lam2]; U = [1.0, Ur]
    if phi is None:
        phi = [1/(1+gamma*al1), 1/(1+gamma*al2), 1/(1+gamma*al3)]
    p3 = phi[2]; eta = [p3/phi[0], p3/phi[1]]; muf = p3       # mu_3 = 1 -> mu_f = phi_3
    J = [muf*xi*(al[k]/np.sqrt(phi[k]) - al3/np.sqrt(p3)) for k in range(2)]
    h = (b[0]+b[1])/delta
    th = np.pi*(np.arange(1, N+1)-0.5)/N
    # unknowns: for particle k: shell A,B,C,D (4N) then exterior A3,B3 (2N); block offset 6N*k
    nU = 12*N; M = np.zeros((nU, nU)); R = np.zeros(nU)
    def idx(k, t, n): return 6*N*k + t*N + (n-2)
    shell_kinds = ['rn', 'r1n', 'K', 'I']; ext_kinds = ['r1n', 'K']
    row = 0
    for k in range(2):
        j = 1-k; zk = 0.0 if k == 0 else h; zj = h if k == 0 else 0.0
        mk = eta[k]
        for t in th:
            ct, st = np.cos(t), np.sin(t)
            # ---- core r=a_k: u_r = U cos ; u_th - (lam a/mu_k) tau_rth = -U sin
            for ti, kd in enumerate(shell_kinds):
                rref = b[k] if kd == 'K' else a[k] if kd == 'I' else 1.0
                for n in range(2, N+2):
                    F = fields(kd, n, a[k], t, al[k], mk, rref)
                    M[row, idx(k, ti, n)] = F[0]
                    M[row+1, idx(k, ti, n)] = F[1] - lam[k]*a[k]/mk*F[3]
            R[row] = U[k]*ct; R[row+1] = -U[k]*st
            row += 2
            # ---- interface r=b_k
            x = b[k]*st; zg = zk + b[k]*ct
            rj = np.hypot(x, zg-zj); tj = np.arctan2(x, zg-zj)
            c, s = np.cos(t-tj), np.sin(t-tj)
            for ti, kd in enumerate(shell_kinds):
                rref = b[k] if kd == 'K' else a[k] if kd == 'I' else 1.0
                for n in range(2, N+2):
                    F = fields(kd, n, b[k], t, al[k], mk, rref)
                    col = idx(k, ti, n)
                    M[row, col] += F[0]; M[row+1, col] += F[1]
                    M[row+2, col] += F[2]; M[row+3, col] += F[3] - J[k]*F[1]
            for ti, kd in enumerate(ext_kinds):
                for n in range(2, N+2):
                    F = fields(kd, n, b[k], t, al3, 1.0, b[k])          # self exterior
                    col = idx(k, 4+ti, n)
                    M[row, col] -= F[0]; M[row+1, col] -= F[1]; M[row+2, col] -= F[2]; M[row+3, col] -= F[3]
                    Fo = rotate(fields(kd, n, rj, tj, al3, 1.0, b[j]), c, s)  # neighbour exterior
                    col = idx(j, 4+ti, n)
                    M[row, col] -= Fo[0]; M[row+1, col] -= Fo[1]; M[row+2, col] -= Fo[2]; M[row+3, col] -= Fo[3]
            if moving:   # tau_krr gains -mu_k al_k^2 U_k r cos -> RHS of normal-stress condition
                R[row+2] = mk*al[k]**2*U[k]*b[k]*ct
            row += 4
    sol = np.linalg.solve(M, R)
    # unscale coefficients needed for drag on particle 1 (Method 2)
    n = 2; k = 0
    A2 = sol[idx(k, 0, n)]; B2 = sol[idx(k, 1, n)]
    C2 = sol[idx(k, 2, n)]/kve(1.5, al[0]*b[0])*np.exp(al[0]*b[0])     # coefficient of sqrt(r) K(al r)
    D2 = sol[idx(k, 3, n)]/ive(1.5, al[0]*a[0])*np.exp(-al[0]*a[0])
    A3 = sol[idx(k, 4, n)]
    from scipy.special import kv, iv
    bk = b[0]
    F2 = 2*np.pi*al3**2*A3 - 4/3*np.pi*al3**2*(bk**3*A2 + B2 + bk**1.5*(C2*kv(1.5, al[0]*bk) + D2*iv(1.5, al[0]*bk)))
    return F2

def W(delta, Ur, **kw):
    N = kw.pop('N', 24)
    return solve(delta, Ur, N=N, **kw)/solve(1e-5, Ur, N=6, **kw)

if __name__ == "__main__":
    base = dict(a1=0.5, a2=1.0, b2=2.0, al1=10, al2=5, al3=1, lam1=1, lam2=1, xi=-0.1)
    print("Table 4 (author): delta=0.4,0.6,0.8 co: 0.945791 0.838294 0.699489 ; counter: 1.056373 1.192489 1.497079")
    for mv in [True, False]:
        co = [W(d, 1, moving=mv, N=32, **base) for d in [0.4, 0.6, 0.8]]
        cn = [W(d, -1, moving=mv, N=32, **base) for d in [0.4, 0.6, 0.8]]
        print(f"  moving={mv}:", " ".join("%.6f" % v for v in co), " ; ", " ".join("%.6f" % v for v in cn))
