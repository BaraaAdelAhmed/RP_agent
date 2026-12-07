import sympy as sp
r,t,a=sp.symbols('r theta alpha',positive=True)
A,B=sp.symbols('A B')
S=sp.exp(-a*r)*(1+a*r)/r   # sqrt(r)K_{3/2}(a r) up to const: ~ e^{-ar}(1+1/(ar)) -> times r? check E2-a2
f=A/r+B*sp.exp(-a*r)*(1+a*r)/r
psi=f*sp.sin(t)**2/2
E2=lambda p: sp.diff(p,r,2)+sp.sin(t)/r**2*sp.diff(sp.diff(p,t)/sp.sin(t),t)
print(sp.simplify(E2(B*sp.exp(-a*r)*(1+a*r)/r*sp.sin(t)**2/2)-a**2*B*sp.exp(-a*r)*(1+a*r)/r*sp.sin(t)**2/2))
# particle frame? lab frame: q -> 0 at inf, q = e_z at r=1
qr=-sp.diff(psi,t)/(r**2*sp.sin(t)); qt=sp.diff(psi,r)/(r*sp.sin(t))
eqs=[sp.simplify((qr-sp.cos(t)).subs(r,1)/sp.cos(t)), sp.simplify((qt+sp.sin(t)).subs(r,1)/sp.sin(t))]
sol=sp.solve(eqs,[A,B]); print(sol)
qr=qr.subs(sol); qt=qt.subs(sol)
p=-a**2*(sol[A]/2)*sp.cos(t)/r**2   # p=-a^2 phi, phi=A' cos/r^2, A'=A/2
Srr=-p+2*sp.diff(qr,r)
Srt=r*sp.diff(qt/r,r)+sp.diff(qr,t)/r
Fz=sp.integrate(((Srr*sp.cos(t)-Srt*sp.sin(t))*2*sp.pi*sp.sin(t)).subs(r,1),(t,0,sp.pi))
print(sp.factor(sp.simplify(Fz)))
# check momentum: grad p vs lap q - a^2 q via vorticity form: check r-component
