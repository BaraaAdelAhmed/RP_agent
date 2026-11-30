"""Does the shell Darcy term need the skeleton velocity?  In the laboratory frame the shell skeleton
translates with U_k, so the physically correct shell momentum equation is
    mu_k lap(u) - (mu_f/K_k)(u - U_k e_z) = grad p   ->  mu_k (lap - alpha_k^2) u = grad(p - mu_k alpha_k^2 U_k z).
Velocity solution is unchanged; shell pressure gains + mu_k alpha_k^2 U_k r cos(theta).
Test: porous sphere (tiny slip core) in a clear fluid against the exact result of Neale et al. (1973):
    F/(6 pi mu a U) = 2 beta^2 (1 - tanh(beta)/beta) / (2 beta^2 + 3 (1 - tanh(beta)/beta)),  beta = a/sqrt(K)."""
import numpy as np
from scipy.special import iv, kv
K = kv; I = iv

def iso(a, b, al, a3, eta, lam, xib, moving):
    U = 1.0; x, y, z3 = al*a, al*b, a3*b
    A = np.zeros((6, 6)); r = np.zeros(6)
    A[0] = [1, a**-3, a**-1.5*K(1.5, x), a**-1.5*I(1.5, x), 0, 0]; r[0] = -U
    A[1] = [2, -a**-3*(1+6*lam), a**-1.5*((2-lam*x**2)*K(1.5, x)-(1+2*lam)*x*K(2.5, x)),
            a**-1.5*((2-lam*x**2)*I(1.5, x)+(1+2*lam)*x*I(2.5, x)), 0, 0]; r[1] = -2*U
    A[2] = [1, b**-3, b**-1.5*K(1.5, y), b**-1.5*I(1.5, y), -b**-3, -b**-1.5*K(1.5, z3)]
    A[3] = [2, -b**-3, b**-1.5*(2*K(1.5, y)-y*K(2.5, y)), b**-1.5*(2*I(1.5, y)+y*I(2.5, y)),
            b**-3, -b**-1.5*(2*K(1.5, z3)-z3*K(2.5, z3))]
    A[4] = [eta*(-al**2*b/2), eta*(3+y**2/4)*b**-4, eta*al*b**-1.5*K(2.5, y), -eta*al*b**-1.5*I(2.5, y),
            -(3+z3**2/4)*b**-4, -a3*b**-1.5*K(2.5, z3)]
    if moving: r[4] = eta*al**2*b*U/2
    A[5] = [eta*(-2*xib), eta*(3+xib*b)*b**-4,
            eta*b**-2.5*((0.5*y**2-2*xib*b)*K(1.5, y)+(1+xib*b)*y*K(2.5, y)),
            eta*b**-2.5*((0.5*y**2-2*xib*b)*I(1.5, y)-(1+xib*b)*y*I(2.5, y)),
            -3*b**-4, -b**-2.5*(0.5*z3**2*K(1.5, z3)+z3*K(2.5, z3))]
    A2, B2, C2, D2, A3, B3 = np.linalg.solve(A, r)
    return 4/3*np.pi*a3**2*(0.5*A3 - b**1.5*K(1.5, z3)*B3)

def neale(beta):
    t = 1 - np.tanh(beta)/beta
    return 2*beta**2*t/(2*beta**2 + 3*t)

print(" beta   Neale-exact   stationary-skeleton   moving-skeleton   (F/(6 pi mu b U))")
for beta in [0.5, 1, 2, 5, 10, 20]:
    f0 = abs(iso(1e-3, 1.0, beta, 1e-4, 1.0, 1e9, 0.0, False))/(6*np.pi)
    f1 = abs(iso(1e-3, 1.0, beta, 1e-4, 1.0, 1e9, 0.0, True))/(6*np.pi)
    print(f"{beta:5}   {neale(beta):.6f}      {f0:.6f}             {f1:.6f}")

def iso_full(a, b, al, a3, phi_k, phi_3, lam, xi, moving=True):
    """Returns Finf (exterior), Method 1 (shell coefficients, corrected pressure), Method 2."""
    eta = phi_3/phi_k; U = 1.0; mu3 = 1.0; muk = eta; muf = phi_3
    xib = (phi_k*xi/2)*(al/np.sqrt(phi_k) - a3/np.sqrt(phi_3))
    x, y, z3 = al*a, al*b, a3*b
    A = np.zeros((6, 6)); r = np.zeros(6)
    A[0] = [1, a**-3, a**-1.5*K(1.5, x), a**-1.5*I(1.5, x), 0, 0]; r[0] = -U
    A[1] = [2, -a**-3*(1+6*lam), a**-1.5*((2-lam*x**2)*K(1.5, x)-(1+2*lam)*x*K(2.5, x)),
            a**-1.5*((2-lam*x**2)*I(1.5, x)+(1+2*lam)*x*I(2.5, x)), 0, 0]; r[1] = -2*U
    A[2] = [1, b**-3, b**-1.5*K(1.5, y), b**-1.5*I(1.5, y), -b**-3, -b**-1.5*K(1.5, z3)]
    A[3] = [2, -b**-3, b**-1.5*(2*K(1.5, y)-y*K(2.5, y)), b**-1.5*(2*I(1.5, y)+y*I(2.5, y)),
            b**-3, -b**-1.5*(2*K(1.5, z3)-z3*K(2.5, z3))]
    A[4] = [eta*(-al**2*b/2), eta*(3+y**2/4)*b**-4, eta*al*b**-1.5*K(2.5, y), -eta*al*b**-1.5*I(2.5, y),
            -(3+z3**2/4)*b**-4, -a3*b**-1.5*K(2.5, z3)]
    if moving: r[4] = eta*al**2*b*U/2
    A[5] = [eta*(-2*xib), eta*(3+xib*b)*b**-4,
            eta*b**-2.5*((0.5*y**2-2*xib*b)*K(1.5, y)+(1+xib*b)*y*K(2.5, y)),
            eta*b**-2.5*((0.5*y**2-2*xib*b)*I(1.5, y)-(1+xib*b)*y*I(2.5, y)),
            -3*b**-4, -b**-2.5*(0.5*z3**2*K(1.5, z3)+z3*K(2.5, z3))]
    A2, B2, C2, D2, A3, B3 = np.linalg.solve(A, r)
    Finf = 4/3*np.pi*mu3*a3**2*(0.5*A3 - b**1.5*K(1.5, z3)*B3)
    jump = muf*xi*(al/np.sqrt(phi_k) - a3/np.sqrt(phi_3))
    F1 = (4/3*np.pi*muk*al**2*(-b**3*A2 + 0.5*B2 - b**1.5*(C2*K(1.5, y)+D2*I(1.5, y)))
          + 4/3*np.pi*b**2*jump*(2*A2 - b**-3*B2 + b**-1.5*(2*K(1.5, y)-y*K(2.5, y))*C2
                                 + b**-1.5*(2*I(1.5, y)+y*I(2.5, y))*D2))
    if moving: F1 -= 4/3*np.pi*muk*al**2*b**3*U
    F2 = 2*np.pi*mu3*a3**2*A3 - 4/3*np.pi*mu3*a3**2*(b**3*A2 + B2 + b**1.5*(C2*K(1.5, y)+D2*I(1.5, y)))
    return Finf, F1, F2

if __name__ == "__main__":
    print("\nCorrected model: Method 1 (with -4/3 pi mu_k alpha_k^2 b^3 U) vs Method 2 vs Finf")
    for (al, a3, xi) in [(2, 1, -0.5), (2, 1, 0.5), (10, 5, 0.3), (5, 5, 0.5)]:
        pk, p3 = 1/(1+0.05*al), 1/(1+0.05*a3)
        print(f"  alpha_k={al}, alpha3={a3}, xi={xi:+}:", ["%.8f" % v for v in iso_full(0.5, 1, al, a3, pk, p3, 1, xi)])
    print("Effect of the correction on F_inf (a/b=0.5, lam=1, xi=0, KC phi):  stationary  moving")
    for (al, a3) in [(1, 1), (5, 1), (5, 5), (10, 1), (20, 5)]:
        pk, p3 = 1/(1+0.05*al), 1/(1+0.05*a3)
        f0 = iso_full(0.5, 1, al, a3, pk, p3, 1, 0, False)[0]; f1 = iso_full(0.5, 1, al, a3, pk, p3, 1, 0, True)[0]
        print(f"  alpha_k={al:3}, alpha3={a3}:  {f0:.5f}  {f1:.5f}")
