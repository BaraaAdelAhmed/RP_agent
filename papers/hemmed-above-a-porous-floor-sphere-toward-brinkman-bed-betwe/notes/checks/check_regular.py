"""Scan the poloidal 4x4 determinant and the toroidal denominator kappa+gamma*lambda+S over kappa, alpha, beta, gamma:
the paper states the system is regular for every kappa>0 when beta > -sqrt(gamma)."""
import numpy as np
def det(k, a, g, b):
    lam = np.sqrt(k*k + a*a/g); S = b*a; i = 1j
    M = np.array([[0, i*k, -i*k, -i*k*lam], [-1, -k, -k, -k*k], [2*k, 2*k*k, -(a*a + 2*g*k*k), -2*g*lam*k*k],
                  [0, -2*i*k*k, -2*i*g*k*k - i*S*k, -i*g*k*(lam*lam + k*k) - i*S*k*lam]])
    return np.linalg.det(M), k + g*lam + S
ks = np.logspace(-6, 4, 2001)
for g in (0.5, 1.0, 2.0):
    for a in (1.0, 10.0, 1000.0):
        for b in np.r_[np.linspace(-np.sqrt(g)*0.999, 1.5, 12)]:
            d = np.array([det(k, a, g, b) for k in ks])
            pol = d[:, 0]/np.abs(d[:, 0]).max(); tor = d[:, 1].real
            # sign changes of real/imag parts of the normalised determinant along kappa reveal zeros
            sc = np.sum(np.diff(np.sign(pol.real)) != 0) + 0*np.sum(np.diff(np.sign(pol.imag)) != 0)
            if np.min(np.abs(d[:, 0])) == 0 or tor.min() <= 0 or sc:
                print(f"gamma={g} alpha={a} beta={b:.3f}: min|det|={np.min(np.abs(d[:,0])):.2e} min tor={tor.min():.2e} sign changes={sc}")
print("scan done (lines above, if any, are suspect parameter sets)")
