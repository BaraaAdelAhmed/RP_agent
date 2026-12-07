import sympy as sp
r,th,al,U,A,B,S=sp.symbols('r theta alpha U A B S',real=True)  # S = slip amplitude: u_theta_rel = S sin(theta)
c,s=sp.cos(th),sp.sin(th)
# lab-frame disturbance: u = grad(phi) + w,  phi = A cos/r^2 (dipole), w from Stokes stream fn with f(r)
phi=A*c/r**2
f=B*sp.exp(-al*r)*(1+al*r)/r       # psi_w = f(r) sin^2 ; satisfies E^2(E^2-al^2)
psi_w=f*s**2
ur_w=-sp.diff(psi_w,th)/(r**2*s); ut_w=sp.diff(psi_w,r)/(r*s)
ur=sp.diff(phi,r)+ur_w; ut=sp.diff(phi,th)/r+ut_w
p=-al**2*phi
# check w satisfies (lap - al^2) w = 0 via E^2(E^2-al^2)psi... check E^2 psi_w = al^2 psi_w
E2=lambda q: sp.diff(q,r,2)+s/r**2*sp.diff(sp.diff(q,th)/s,th)
print('E2 psi_w - al^2 psi_w =',sp.simplify(E2(psi_w)-al**2*psi_w))
bc1=sp.simplify((ur-U*c).subs(r,1)/c)
bc2=sp.simplify((ut+U*s).subs(r,1)/s - S)
sol=sp.solve([bc1,bc2],[A,B],dict=True)[0]
# stress (mu=1)
err=sp.diff(ur,r); ert=r*sp.diff(ut/r,r)+sp.diff(ur,th)/r
srr=-p+2*err; srt=ert
Fz=sp.integrate(sp.simplify(((srr*c-srt*s)*2*sp.pi*s).subs(r,1).subs(sol)),(th,0,sp.pi))
Fz=sp.simplify(Fz)
print('F_z =',Fz)
Usol=sp.solve(Fz,U)[0]
print('U(force-free) =',sp.simplify(Usol))
print('alpha->0:',sp.limit(Usol,al,0),' alpha->oo:',sp.limit(Usol,al,sp.oo))
Fguide=al**2*(U*sp.Rational(4,3)*sp.pi+4*sp.pi*sol[A])
print('F_z - F_guide =',sp.simplify(Fz-Fguide))
print('F_z + F_guide =',sp.simplify(Fz+Fguide))
