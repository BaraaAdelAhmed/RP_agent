"""Symbolic checks for the 1st-draft audit."""
import sympy as sp
W = sp.symbols('W', positive=True); r, q, b = sp.symbols('r q b', positive=True)
k = sp.exp(-sp.I*sp.pi/4)*W
# 1. far-field crossover polynomial: Im[(1+k+k^2/3)(1+3/k+3/k^2)]
P = sp.expand((1+k+k**2/3)*(1+3/k+3/k**2))
ImP = sp.simplify(sp.im(sp.expand_complex(P)))
print('Im P =', sp.simplify(ImP), ' at W=sqrt3:', sp.simplify(ImP.subs(W, sp.sqrt(3))))
print('claimed form - Im P:', sp.simplify(ImP - (-sp.sqrt(2)*W + 3*sp.sqrt(2)/W + 3/W**2 - W**2/3)))
# 2. Stokes rigid sphere: A = -b^3(1+3/(qb)+3/(qb)^2); F = mu q^2 (2 pi A + 4/3 pi b^3) == -6 pi mu b (1+qb+q^2b^2/9)
mu=sp.symbols('mu',positive=True)
A = -b**3*(1+3/(q*b)+3/(q*b)**2)
print('Stokes force check:', sp.simplify(mu*q**2*(2*sp.pi*A+sp.Rational(4,3)*sp.pi*b**3) + 6*sp.pi*mu*b*(1+q*b+q**2*b**2/9)))
# 3. ambient force on rigid sphere equals -2 pi mu q^2 A V
print('ambient force check:', sp.simplify(-2*sp.pi*mu*q**2*A - 6*sp.pi*mu*b*(1+q*b+q**2*b**2/3)))
# 4. sqrt(r) K_{n-1/2}(qr) = sqrt(2q/pi) r k_{n-1}(qr) (modified spherical Bessel, k_n(z)=sqrt(pi/2z)K_{n+1/2}(z))
n=3; z=q*r
lhs = sp.sqrt(r)*sp.besselk(n-sp.Rational(1,2), z)
rhs = sp.sqrt(2*q/sp.pi)*r*sp.sqrt(sp.pi/(2*z))*sp.besselk(n-1+sp.Rational(1,2), z)
print('spherical-Bessel identity (n=3):', sp.simplify(lhs-rhs))
# 5. E^2 (r k_{n-1}(qr) G_n) = q^2 (...) : check radial ODE f'' - n(n-1) f/r^2 = q^2 f for f = sqrt(r)K_{n-1/2}(qr), n=2..4
for n in [2,3,4]:
    f = sp.sqrt(r)*sp.besselk(n-sp.Rational(1,2), q*r)
    print('ODE n=%d:'%n, sp.simplify(sp.diff(f,r,2)-n*(n-1)*f/r**2-q**2*f))
# 6. locked-shell added mass and the 1/phi vs phi difference
a,phi=sp.symbols('a phi',positive=True)
print('C_lock =', sp.simplify(1+2*(1-a**3)/phi), '; difference', sp.factor(2*(1-a**3)*(1/phi-phi)))
