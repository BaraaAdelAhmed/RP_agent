"""Independent check of the isolated-soft-sphere 6x6 system (Appendix D), the drag formula F_inf,
Method 1 and Method 2, against (i) El-Sapa et al. closed forms (Table 3 of the paper),
(ii) the homogeneous-medium (transparency) limit, which must be independent of xi.
Lengths in units of a (or b where stated), U=1, mu3=1."""
import numpy as np
from scipy.special import iv, kv

def solve(a, b, al, a3, phi_k, phi_3, lam, xi):
    eta = phi_3/phi_k
    xib = (phi_k*xi/2)*(al/np.sqrt(phi_k) - a3/np.sqrt(phi_3))   # Eq. (xibar_def), mu_f-scaled
    K = lambda nu, z: kv(nu, z); I = lambda nu, z: iv(nu, z)
    A = np.zeros((6, 6)); r = np.zeros(6); U = 1.0
    x, y, z3 = al*a, al*b, a3*b
    A[0] = [1, a**-3, a**-1.5*K(1.5, x), a**-1.5*I(1.5, x), 0, 0]; r[0] = -U
    A[1] = [2, -a**-3*(1+6*lam),
            a**-1.5*((2-lam*x**2)*K(1.5, x) - (1+2*lam)*x*K(2.5, x)),
            a**-1.5*((2-lam*x**2)*I(1.5, x) + (1+2*lam)*x*I(2.5, x)), 0, 0]; r[1] = -2*U
    A[2] = [1, b**-3, b**-1.5*K(1.5, y), b**-1.5*I(1.5, y), -b**-3, -b**-1.5*K(1.5, z3)]
    A[3] = [2, -b**-3, b**-1.5*(2*K(1.5, y)-y*K(2.5, y)), b**-1.5*(2*I(1.5, y)+y*I(2.5, y)),
            b**-3, -b**-1.5*(2*K(1.5, z3)-z3*K(2.5, z3))]
    A[4] = [eta*(-al**2*b/2), eta*(3+y**2/4)*b**-4, eta*al*b**-1.5*K(2.5, y), -eta*al*b**-1.5*I(2.5, y),
            -(3+z3**2/4)*b**-4, -a3*b**-1.5*K(2.5, z3)]
    A[5] = [eta*(-2*xib), eta*(3+xib*b)*b**-4,
            eta*b**-2.5*((0.5*y**2-2*xib*b)*K(1.5, y) + (1+xib*b)*y*K(2.5, y)),
            eta*b**-2.5*((0.5*y**2-2*xib*b)*I(1.5, y) - (1+xib*b)*y*I(2.5, y)),
            -3*b**-4, -b**-2.5*(0.5*z3**2*K(1.5, z3) + z3*K(2.5, z3))]
    c = np.linalg.solve(A, r)
    A2, B2, C2, D2, A3, B3 = c
    mu3 = 1.0; muk = eta*mu3; muf = phi_3*mu3
    Finf = 4/3*np.pi*mu3*a3**2*(0.5*A3 - b**1.5*K(1.5, z3)*B3)
    jump = muf*xi*(al/np.sqrt(phi_k) - a3/np.sqrt(phi_3))
    F1 = (4/3*np.pi*muk*al**2*(-b**3*A2 + 0.5*B2 - b**1.5*(C2*K(1.5, y)+D2*I(1.5, y)))
          + 4/3*np.pi*b**2*jump*(2*A2 - b**-3*B2 + b**-1.5*(2*K(1.5, y)-y*K(2.5, y))*C2
                                 + b**-1.5*(2*I(1.5, y)+y*I(2.5, y))*D2))
    F2 = 2*np.pi*mu3*a3**2*A3 - 4/3*np.pi*mu3*a3**2*(b**3*A2 + B2 + b**1.5*(C2*K(1.5, y)+D2*I(1.5, y)))
    return Finf, F1, F2

def elsapa(k, lam):  # solid slip sphere in Brinkman medium, radius 1 (Happel-Brenner/El-Sapa forms)
    # no-slip: 6 pi (1+k+k^2/9); general slip: derive from 6x6 with b->a, used only for no-slip check
    return 6*np.pi*(1+k+k**2/9)

print("(i) solid no-slip sphere, b=a(1+1e-7), phi=1, xi=0:  |F|/(mu a U) vs 6pi(1+k+k^2/9)")
for k in [0.1, 1, 5, 10]:
    F, F1, F2 = solve(1, 1+1e-7, 1.0, k, 1, 1, 0.0, 0.0)
    print(f"  alpha3={k:5}: Finf={abs(F):.6f}  M1={abs(F1):.6f}  M2={abs(F2):.6f}  exact={elsapa(k,0):.6f}")
print("(i') slip sphere lambda=1 and lambda=1e7 (Table 3 values 24.713862 / 20.943951 at alpha3=1)")
for lam in [1, 1e7]:
    for k in [0.1, 1, 5, 10]:
        F, F1, F2 = solve(1, 1+1e-7, 1.0, k, 1, 1, lam, 0.0)
        print(f"  lam={lam:g} alpha3={k:5}: Finf={abs(F):.6f}  M1={abs(F1):.6f}  M2={abs(F2):.6f}")
print("(ii) homogeneous limit alpha_k=alpha3=5, phi_k=phi3=0.8, a=0.5, b=1, lam=1: must not depend on xi")
for xi in [-0.5, 0, 0.5]:
    F, F1, F2 = solve(0.5, 1, 5, 5, 0.8, 0.8, 1, xi)
    print(f"  xi={xi:+}: Finf={F:.8f}  M1={F1:.8f}  M2={F2:.8f}")
F, _, _ = solve(0.5, 0.5*(1+1e-8), 5, 5, 0.8, 0.8, 1, 0)
print(f"  slip solid sphere radius 0.5 in same medium: {F:.8f}")
print("(iii) generic case alpha1=2, alpha3=1 (KC phi), a=0.5,b=1, lam=1: M1 vs M2 vs Finf")
for xi in [-0.5, 0, 0.5]:
    F, F1, F2 = solve(0.5, 1, 2, 1, 1/(1+0.1), 1/(1+0.05), 1, xi)
    print(f"  xi={xi:+}: Finf={F:.8f}  M1={F1:.8f}  M2={F2:.8f}")
