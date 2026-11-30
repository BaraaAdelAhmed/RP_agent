"""Independent collocation for two coaxial no-slip solid spheres in a Brinkman medium (El-Sapa et al. limit).
Purpose: test whether W -> 1 as alpha3 -> infinity (exponential screening) or whether a finite interaction
remains (Darcy potential dipole ~ r^-3).  Darcy-limit prediction (equal spheres, radius b): W = 1 - 3 U_r (b/h)^3.
Clear-fluid check: Stimson-Jeffery (Table 2 of the paper)."""
import numpy as np
from scipy.special import kve, eval_legendre

def G(n, z):
    return (eval_legendre(n-2, z) - eval_legendre(n, z))/(2*n-1)

def mode_vel(n, r, th, al, rb):
    """velocity (u_r, u_th) per unit coefficient of A r^{1-n} G_n and B sqrt(r) K_{n-1/2}(al r) G_n,
    B column scaled by 1/K_{n-1/2}(al*rb) (exponentially scaled)."""
    z = np.cos(th); s = np.sin(th)
    P = eval_legendre(n-1, z); g = G(n, z)/s
    sc = np.exp(-al*(r-rb))/kve(n-0.5, al*rb)
    Kn, Kn1 = kve(n-0.5, al*r)*sc, kve(n+0.5, al*r)*sc
    urA = -r**(-n-1)*P; utA = -(n-1)*r**(-n-1)*g
    urB = -r**-1.5*Kn*P; utB = r**-1.5*(n*Kn - al*r*Kn1)*g
    return urA, utA, urB, utB

def solve(delta, Ur, al, b1=1.0, b2=1.0, N=30):
    h = (b1+b2)/delta
    th = np.pi*(np.arange(1, N+1)-0.5)/N          # avoids 0, pi; N even avoids pi/2
    M = np.zeros((4*N, 4*N)); rhs = np.zeros(4*N)
    # unknown ordering: A1n, B1n, A2n, B2n (n=2..N+1)
    col = lambda j, typ, n: (2*j + typ)*N + (n-2)
    row = 0
    for k, (bk, Uk) in enumerate([(b1, 1.0), (b2, Ur)]):
        for t in th:
            x, zk = bk*np.sin(t), bk*np.cos(t)
            zz = zk if k == 0 else zk + h                 # global z (O1 at 0, O2 at h)
            pts = [(np.hypot(x, zz), np.arctan2(x, zz)), (np.hypot(x, zz-h), np.arctan2(x, zz-h))]
            for j in range(2):
                rj, tj = pts[j]
                c, s = np.cos(t - tj), np.sin(t - tj)
                rb = b1 if j == 0 else b2
                for n in range(2, N+2):
                    urA, utA, urB, utB = mode_vel(n, rj, tj, al, rb)
                    M[row, col(j, 0, n)] += c*urA + s*utA
                    M[row, col(j, 1, n)] += c*urB + s*utB
                    M[row+1, col(j, 0, n)] += -s*urA + c*utA
                    M[row+1, col(j, 1, n)] += -s*urB + c*utB
            rhs[row] = Uk*np.cos(t); rhs[row+1] = -Uk*np.sin(t)
            row += 2
    sol = np.linalg.solve(M, rhs)
    A12 = sol[col(0, 0, 2)]
    return 2*np.pi*al**2*(2/3*b1**3*1.0 + A12)        # El-Sapa: F = 2 pi mu alpha^2 (2/3 a^3 U + A_2)

def W(delta, Ur, al, N=30):
    return solve(delta, Ur, al, N=N)/solve(1e-4, Ur, al, N=8)

if __name__ == "__main__":
    print("clear-fluid check (alpha3=1e-3) vs Stimson-Jeffery (paper Table 2: 0.9304,0.8198,0.7423,0.6913,0.6578)")
    print("  ", ["%.4f" % W(d, 1, 1e-3) for d in [0.1, 0.3, 0.5, 0.7, 0.9]])
    print("delta=0.9, equal spheres: W(U_r=+1), W(U_r=-1) vs alpha3; Darcy prediction 1-+3(b/h)^3 =",
          "%.4f / %.4f" % (1-3*(0.45)**3, 1+3*(0.45)**3))
    for al in [0.01, 0.1, 1, 3, 10, 30, 100]:
        print(f"  alpha3={al:6}:  {W(0.9, 1, al, N=40):.5f}  {W(0.9, -1, al, N=40):.5f}")
    print("delta=0.5: Darcy prediction %.4f / %.4f" % (1-3*0.25**3, 1+3*0.25**3))
    for al in [0.1, 1, 10, 100]:
        print(f"  alpha3={al:6}:  {W(0.5, 1, al):.5f}  {W(0.5, -1, al):.5f}")
