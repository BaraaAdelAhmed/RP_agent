"""Boundary-collocation solver for two coaxial soft particles (slip core + Brinkman shell) translating along their
line of centres in an unbounded Brinkman medium, with the Brinkman-Brinkman stress jump of Ahmadi et al. (2017) at
the shell surfaces and the shell matrix translating with its core (Darcy term on u - U_k e_z).

Dimensionless: lengths scaled by b1, velocities by U1, mu_3 = 1.  O1 at z = 0, O2 at z = h = (b1+b2)/delta (above).
Unknowns per particle k: shell A,B,C,D (frame k) and exterior A3,B3 (frame k), n = 2..N+1  ->  12N unknowns.
Conditions per particle at each collocation angle: core u_r, core slip; shell-surface u_r, u_theta, tau_rr, jump.
The neighbour's exterior field is rotated into the local frame (velocity and full stress tensor).
Collocation angles theta_m = (m - 1/2) pi / M_pts with M_pts >= N; the system is solved in the least-squares sense
when M_pts > N (overdetermined collocation).

Used to generate every parametric figure and Table (convergence) of the paper; validated in notes/checks.
"""
import numpy as np
from scipy.special import kve, ive, kv, iv, eval_legendre
from scipy.linalg import lstsq as _lstsq

SHELL = ('rn', 'r1n', 'K', 'I')
EXT = ('r1n', 'K')
EXT_STOKES = ('r1n', 'r3n')      # clear exterior fluid (alpha_3 = 0)
STOKES_SIGN = -1.0   # Stokes pressure of the r^(3-n) mode in this stream-function convention (verified: Stimson-Jeffery, Neale)


def _logK(nmax, x):
    """log K_{nu}(x) for nu = 1/2, 3/2, ..., nmax+1/2 by stable upward recurrence (no overflow)."""
    out = np.empty(nmax+1)
    k0 = 0.5*np.log(np.pi/(2*x)) - x            # log K_{1/2}
    k1 = k0 + np.log1p(1.0/x)                   # log K_{3/2}
    out[0], out[1] = k0, k1
    for m in range(1, nmax):                    # K_{m+3/2} = K_{m-1/2} + (2m+1)/x K_{m+1/2}
        out[m+1] = out[m] + np.log((2*m+1)/x + np.exp(out[m-1]-out[m]))
    return out


def _logI(nmax, x):
    """log I_{nu}(x), nu = 1/2..nmax+1/2: ive where representable, two-term small-x series otherwise."""
    nu = np.arange(nmax+1) + 0.5
    with np.errstate(divide="ignore"):
        v = np.log(ive(nu, x)) + x
    bad = ~np.isfinite(v) | (ive(nu, x) < 1e-280)
    if bad.any():
        from scipy.special import gammaln
        nb = nu[bad]
        v[bad] = nb*np.log(x/2) - gammaln(nb+1) + np.log1p(x*x/(4*(nb+1)))
    return v


def _modes(kind, n, r, al, rref):
    """f, f', f'', pressure coefficient pc (p = mu al^2 pc P_{n-1}); n is an array. Bessel modes divided by
    their value at rref (K and I of order n-1/2), computed in log space."""
    if kind == 'rn':                                   # (r/rref)^n
        q = r/rref
        return q**n, n*q**(n-1)/rref, n*(n-1)*q**(n-2)/rref**2, q**(n-1)/((n-1)*rref)
    if kind == 'r3n':                                  # Stokes mode (r/rref)^(3-n); pressure p = mu*pc*P_{n-1}
        q = r/rref
        return (q**(3.0-n), (3.0-n)*q**(2.0-n)/rref, (3.0-n)*(2.0-n)*q**(1.0-n)/rref**2,
                STOKES_SIGN*2*(2*n-3)/n*q**(-n)/rref**3)
    if kind == 'r1n':                                  # (r/rref)^(1-n)
        q = r/rref
        return q**(1.0-n), (1.0-n)*q**(-n)/rref, n*(n-1)*q**(-n-1)/rref**2, -q**(-n)/(n*rref)
    ni = n.astype(int); nmax = ni.max() + 1
    L = _logK if kind == 'K' else _logI
    lr, l0 = L(nmax, al*r), L(nmax, al*rref)
    A = np.exp(lr[ni-1] - l0[ni-1])             # B_{n-1/2}(al r)/B_{n-1/2}(al rref)
    Ap = np.exp(lr[ni] - l0[ni-1])              # B_{n+1/2}(al r)/B_{n-1/2}(al rref)
    sgn = -1.0 if kind == 'K' else 1.0
    f = np.sqrt(r)*A; fp = (n*A + sgn*al*r*Ap)/np.sqrt(r)
    return f, fp, (n*(n-1)/r**2 + al**2)*f, np.zeros_like(n, dtype=float)


def _fields(kind, n, r, th, al, mu, rref):
    """Rows (5, len(n)): u_r, u_th, tau_rr, tau_rth, tau_thth for psi = f(r) G_n(cos th)."""
    f, fp, fpp, pc = _modes(kind, n, r, al, rref)
    z, s = np.cos(th), np.sin(th)
    P = eval_legendre(n-1, z)
    g = (eval_legendre(n-2, z) - eval_legendre(n, z))/(2*n-1)
    p = mu*pc*P if kind == 'r3n' else mu*al**2*pc*P
    return np.array([-f*P/r**2,
                     fp*g/(r*s),
                     -p - 2*mu*(fp/r**2 - 2*f/r**3)*P,
                     mu*g/(r*s)*(fpp - 2*fp/r + n*(n-1)*f/r**2),
                     -p + 2*mu/r**2*(fp*(P - z*g/(1-z**2)) - f*P/r)])


def _rotate(F, c, s):
    ur, ut, trr, trt, ttt = F
    return np.array([c*ur + s*ut, -s*ur + c*ut,
                     c*c*trr + 2*c*s*trt + s*s*ttt,
                     c*s*(ttt - trr) + (c*c - s*s)*trt])


class Params:
    def __init__(self, a1, b2, a2, al1, al2, al3, lam1, lam2, xi, Ur, gamma=0.05, phi1=None):
        self.a = [a1, a2]; self.b = [1.0, b2]; self.al = [al1, al2]; self.al3 = al3
        self.lam = [lam1, lam2]; self.xi = xi; self.U = [1.0, Ur]
        p1 = 1/(1+gamma*al1) if phi1 is None else phi1
        self.phi = [p1, 1/(1+gamma*al2), 1/(1+gamma*al3)]
        p3 = self.phi[2]
        self.eta = [p3/self.phi[0], p3/self.phi[1]]
        self.muf = p3
        self.J = [self.muf*xi*(self.al[k]/np.sqrt(self.phi[k]) - al3/np.sqrt(p3)) for k in range(2)]


def _rref(kind, k, P):
    # each shell mode is normalised where it is largest in the shell: decaying modes at the core, growing ones at b_k
    return P.a[k] if kind in ('r1n', 'K') else P.b[k]


def solve_pair(P, delta, N=32, oversample=1.0):
    """Returns (F1 Method 2, F1 Method 1, coefficient vector). Drag on particle 1 (mu_3 = 1, U_1 = 1, b_1 = 1)."""
    M = max(int(np.ceil(oversample*N)), N+1)       # 12M >= 12N + 2 unknowns
    n = np.arange(2, N+2, dtype=float)
    th = np.pi*(np.arange(1, M+1)-0.5)/M
    h = (P.b[0]+P.b[1])/delta
    A = np.zeros((12*M, 12*N+2)); R = np.zeros(12*M)   # last two columns: pressure constants c_1, c_2 in the shells
    col = lambda k, t: slice(6*N*k + t*N, 6*N*k + (t+1)*N)
    row = 0
    for k in range(2):
        j = 1-k; zk = 0.0 if k == 0 else h; zj = h - zk
        mk, ak, bk, alk = P.eta[k], P.a[k], P.b[k], P.al[k]
        for t in th:
            ct, st = np.cos(t), np.sin(t)
            for ti, kd in enumerate(SHELL):
                F = _fields(kd, n, ak, t, alk, mk, _rref(kd, k, P))
                A[row, col(k, ti)] = F[0]
                A[row+1, col(k, ti)] = F[1] - P.lam[k]*ak/mk*F[3]
            R[row] = P.U[k]*ct; R[row+1] = -P.U[k]*st
            x = bk*st; zg = zk + bk*ct
            rj = np.hypot(x, zg-zj); tj = np.arctan2(x, zg-zj)
            c, s = np.cos(t-tj), np.sin(t-tj)
            for ti, kd in enumerate(SHELL):
                F = _fields(kd, n, bk, t, alk, mk, _rref(kd, k, P))
                A[row+2, col(k, ti)] += F[0]; A[row+3, col(k, ti)] += F[1]
                A[row+4, col(k, ti)] += F[2]; A[row+5, col(k, ti)] += F[3] - P.J[k]*F[1]
            for ti, kd in enumerate(EXT_STOKES if P.al3 == 0 else EXT):
                F = _fields(kd, n, bk, t, P.al3, 1.0, bk)
                Fo = _rotate(_fields(kd, n, rj, tj, P.al3, 1.0, P.b[j]), c, s)
                for q in range(4):
                    A[row+2+q, col(k, 4+ti)] -= F[q]
                    A[row+2+q, col(j, 4+ti)] -= Fo[q]
            A[row+4, 12*N+k] = -1.0                    # tau_krr contains -c_k (shell pressure constant)
            R[row+4] = mk*alk**2*P.U[k]*bk*ct          # translating shell matrix
            row += 6
    # row and column equilibration, then least squares (overdetermined collocation)
    rs = np.linalg.norm(A, axis=1); rs[rs == 0] = 1.0
    A = A/rs[:, None]; R = R/rs
    sc = np.linalg.norm(A, axis=0); sc[sc == 0] = 1.0
    x = _lstsq(A/sc, R, lapack_driver='gelsy', check_finite=False)[0]/sc
    k = 0; b1 = P.b[0]; al1 = P.al[0]
    A2, B2 = x[0]/P.b[0]**2, x[N]*P.a[0]
    a1 = P.a[0]
    C2 = x[2*N]/kv(1.5, al1*a1)
    D2 = x[3*N]/iv(1.5, al1*b1)
    A3 = x[4*N]
    K32, I32 = kv(1.5, al1*b1), iv(1.5, al1*b1)
    F2 = 2*np.pi*P.al3**2*A3 - 4/3*np.pi*P.al3**2*(b1**3*A2 + B2 + b1**1.5*(C2*K32 + D2*I32))
    mk = P.eta[0]
    F1 = (4/3*np.pi*mk*al1**2*(-b1**3*A2 + 0.5*B2 - b1**1.5*(C2*K32 + D2*I32)) - 4/3*np.pi*mk*al1**2*b1**3
          + 4/3*np.pi*b1**2*P.J[0]*(2*A2 - b1**-3*B2 + b1**-1.5*(2*K32 - al1*b1*kv(2.5, al1*b1))*C2
                                    + b1**-1.5*(2*I32 + al1*b1*iv(2.5, al1*b1))*D2))
    return F2, F1, x


def F_isolated(P, k=0):
    """Exact drag on isolated particle k from the 6x6 system (Appendix D), mu_3 = 1."""
    a, b, al, a3 = P.a[k], P.b[k], P.al[k], P.al3
    eta, lam, U = P.eta[k], P.lam[k], P.U[k]
    xib = P.J[k]/(2*eta)                                  # \bar xi_k = J_k/(2 mu_3 eta_k)
    x, y, z3 = al*a, al*b, a3*b
    Kf, If = kv, iv
    M = np.zeros((6, 6)); r = np.zeros(6)
    M[0] = [1, a**-3, a**-1.5*Kf(1.5, x), a**-1.5*If(1.5, x), 0, 0]; r[0] = -U
    M[1] = [2, -a**-3*(1+6*lam), a**-1.5*((2-lam*x**2)*Kf(1.5, x)-(1+2*lam)*x*Kf(2.5, x)),
            a**-1.5*((2-lam*x**2)*If(1.5, x)+(1+2*lam)*x*If(2.5, x)), 0, 0]; r[1] = -2*U
    M[2] = [1, b**-3, b**-1.5*Kf(1.5, y), b**-1.5*If(1.5, y), -b**-3, -b**-1.5*Kf(1.5, z3)]
    M[3] = [2, -b**-3, b**-1.5*(2*Kf(1.5, y)-y*Kf(2.5, y)), b**-1.5*(2*If(1.5, y)+y*If(2.5, y)),
            b**-3, -b**-1.5*(2*Kf(1.5, z3)-z3*Kf(2.5, z3))]
    M[4] = [eta*(-al**2*b/2), eta*(3+y**2/4)*b**-4, eta*al*b**-1.5*Kf(2.5, y), -eta*al*b**-1.5*If(2.5, y),
            -(3+z3**2/4)*b**-4, -a3*b**-1.5*Kf(2.5, z3)]; r[4] = eta*al**2*b*U/2
    M[5] = [eta*(-2*xib), eta*(3+xib*b)*b**-4,
            eta*b**-2.5*((0.5*y**2-2*xib*b)*Kf(1.5, y)+(1+xib*b)*y*Kf(2.5, y)),
            eta*b**-2.5*((0.5*y**2-2*xib*b)*If(1.5, y)-(1+xib*b)*y*If(2.5, y)),
            -3*b**-4, -b**-2.5*(0.5*z3**2*Kf(1.5, z3)+z3*Kf(2.5, z3))]
    c = np.linalg.solve(M, r)
    return 4/3*np.pi*a3**2*(0.5*c[4] - b**1.5*Kf(1.5, z3)*c[5])


def drag1(P, delta, N):
    """Drag on particle 1: Method 2 (exterior drag theorem) in a Brinkman medium; Method 1 (shell coefficients)
    in a clear exterior fluid, where Method 2 degenerates (alpha_3^2 times diverging coefficients)."""
    F2, F1, _ = solve_pair(P, delta, N=N)
    return F1 if P.al3 == 0 else F2


def F_ref(P):
    """Drag on particle 1 translating alone: exact 6x6 system (Brinkman exterior) or the pair solver at
    negligible interaction (clear exterior)."""
    return drag1(P, 1e-4, 8) if P.al3 == 0 else F_isolated(P)


NSEQ = (12, 16, 24, 32, 40, 48, 56, 64, 80)


def W(delta, N=None, tol=1e-4, info=False, **kw):
    """Normalised drag W = F_{z,1}/F_{z,inf,1}. With N=None the truncation N runs through NSEQ and the value at
    which two successive truncations agree best is returned (the converged plateau, before round-off growth at
    large N); nan if the best agreement is worse than tol (relative)."""
    P = Params(**kw)
    Fr = F_ref(P)
    if N is not None:
        return drag1(P, delta, N)/Fr
    w, d = [], []
    for n in NSEQ:
        w.append(drag1(P, delta, n)/Fr)
        if len(w) > 1:
            dd = abs(w[-1]-w[-2])/max(1.0, abs(w[-1]))
            d.append(dd if np.isfinite(dd) else np.inf)
            if d[-1] < 1e-8:
                break
    d = np.array(d); i = int(np.argmin(d))
    val = w[i+1] if d[i] <= tol else np.nan
    return (val, NSEQ[i+1], d[i]) if info else val
