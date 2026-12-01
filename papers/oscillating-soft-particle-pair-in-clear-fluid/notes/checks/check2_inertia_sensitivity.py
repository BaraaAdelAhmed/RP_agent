"""Sensitivity of the impedance to the pore-fluid inertia coefficient: model rho/eps (f=1) vs rho (f=eps) vs rho*eps (f=eps^2)."""
import sys, numpy as np
sys.path.insert(0, '../../figures')
from osc_pair import impedance, single_Z
eps = 0.9
base = dict(a1=0.5, a2=0.5, b2=1.0, alD1=10.0, alD2=10.0, phi1=eps, phi2=eps)
C = lambda z, w: -9 * z.imag / w**2
print('Wo  f   ReZinf  Cinf    -ReZ12  C12')
for Wo in [1, 3, 6]:
    for f in [1.0, eps, eps**2]:
        Z = impedance(Wo, 0.8, N=20, finert=f, **base)
        Zi = single_Z(Wo, a1=0.5, alD1=10.0, phi1=eps, finert=f)
        print('%g %.2f  %.4f  %.4f  %.4f  %.5f' % (Wo, f, Zi.real, C(Zi, Wo), -Z[0, 1].real, C(Z[0, 1], Wo)))
