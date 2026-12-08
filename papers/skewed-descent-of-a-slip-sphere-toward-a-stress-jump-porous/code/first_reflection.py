"""First-reflection resistance over a stress-jump Brinkman bed, derived independently of the solver.

Derives, from scratch and without the paper's solver, the Fourier-space field of a point force above a Brinkman
half-space with the Ochoa-Tapia-Whitaker stress jump, and from it the self-mobility correction w (reflected
velocity at the force per unit force). First-reflection resistance: f = f_inf / (1 + 6 pi f_inf w) (w < 0: the reflected flow opposes the force).
Checks: (i) rigid wall gives 6 pi w_zz h = -9/8 and 6 pi w_xx h = -9/16 (Lorentz/Faxen classical values);
(ii) for the reference drop over the reference bed, the first-reflection estimate approaches the full solution of
the paper (figure data fig4_permeability) as the clearance grows, with a relative difference decaying like h^-3.
"""
import sympy as sp, numpy as np, csv, pathlib
from scipy.integrate import quad

t, lam, eta, al, G, h, z = sp.symbols('tau lambda eta alpha Gamma h z', positive=True)
I = sp.I


def fluid_modes(sign, z0, names):
    """decaying Stokes modes ~exp(sign*tau*(z-z0)) for one wavevector along x' (field ~exp(i tau x'))"""
    P, A, C = sp.symbols(names)
    E = sp.exp(sign * t * (z - z0))
    B = sp.Symbol(names.split()[0] + '_B')
    p = P * E
    uz = (A + B * (z - z0)) * E
    ux = I * sp.diff(uz, z) / t                      # continuity: i tau ux + uz' = 0
    uy = C * E
    eqx = sp.simplify((-I * t * p + sp.diff(ux, z, 2) - t**2 * ux) / E)
    Bsol = sp.solve(eqx, B)[0]
    sub = {B: Bsol}
    return [sp.simplify(e.subs(sub)) for e in (ux, uy, uz, p)], (P, A, C)


def bed_modes():
    Q, R, Cb = sp.symbols('Q R Cb')
    vz = -eta**2 * t / al**2 * Q * sp.exp(t * z) + R * sp.exp(lam * z)   # z-momentum fixes the pressure mode
    vx = I * sp.diff(vz, z) / t
    vy = Cb * sp.exp(lam * z)
    q = Q * sp.exp(t * z)
    return [vx, vy, vz, q], (Q, R, Cb)


def traction(u, p, visc):
    ux, uy, uz = u
    return [visc * (sp.diff(ux, z) + I * t * uz), visc * sp.diff(uy, z), -p + 2 * visc * sp.diff(uz, z)]


def mobility(Fvec, wall=False):
    """reflected velocity at the force point (z = h) for force Fvec=(Fx', Fy', Fz) in Fourier space"""
    (ua, pa), (ub, pb), (ur, pr) = [(m[0][:3], m[0][3]) for m in
                                    (fluid_modes(-1, h, 'Pa Aa Ca'), fluid_modes(1, h, 'Pb Ab Cb_'),
                                     fluid_modes(-1, 0, 'Pr Ar Cr'))]
    unk = list(sp.symbols('Pa Aa Ca Pb Ab Cb_ Pr Ar Cr'))
    eqs = []
    # free-space point force at z = h: velocity continuous, traction jump = -F (force on the fluid)
    ta, tb = traction(ua, pa, 1), traction(ub, pb, 1)
    for k in range(3):
        eqs.append((ua[k] - ub[k]).subs(z, h))
        eqs.append((ta[k] - tb[k]).subs(z, h) + Fvec[k])
    # plane z = 0: total = incident (below the force) + reflected
    ut = [ub[k] + ur[k] for k in range(3)]
    pt = pb + pr
    tt = traction(ut, pt, 1)
    if wall:
        eqs += [ut[k].subs(z, 0) for k in range(3)]
    else:
        vb, (Q, R, Cb) = bed_modes()
        unk += [Q, R, Cb]
        v, q = vb[:3], vb[3]
        tv = traction(v, q, eta**-2)
        eqs += [(ut[k] - v[k]).subs(z, 0) for k in range(3)]
        eqs.append((tt[2] - tv[2]).subs(z, 0))
        eqs += [(tt[k] - tv[k] - G * ut[k]).subs(z, 0) for k in range(2)]
    sol = sp.solve(eqs, unk, dict=True)[0]
    return [sp.simplify(ur[k].subs(sol).subs(z, h)) for k in range(3)]


def w_coeffs(wall=False, **par):
    """6 pi w_zz and 6 pi w_xx as functions of h (wavevector average; FT normalisation 1/(4 pi^2))"""
    rz = mobility((0, 0, 1), wall)[2]
    rp = mobility((1, 0, 0), wall)[0]       # poloidal (force along the wavevector)
    rt = mobility((0, 1, 0), wall)[1]       # toroidal
    sub = {lam: sp.sqrt(t**2 + al**2)}
    fz, fp, ft = [sp.lambdify((t, h, eta, al, G), sp.re(e.subs(sub)), 'numpy') for e in (rz, rp, rt)]
    def W(hh):
        a = (par.get('eta', 1), par.get('alpha', 1), par.get('Gamma', 0))
        wz = quad(lambda x: x * fz(x, hh, *a), 0, np.inf, limit=400)[0] / (2 * np.pi)
        wx = quad(lambda x: x * 0.5 * (fp(x, hh, *a) + ft(x, hh, *a)), 0, np.inf, limit=400)[0] / (2 * np.pi)
        return 6 * np.pi * wz, 6 * np.pi * wx
    return W



def main():
    """data/first_reflection.json: full solution (sweep) and first-reflection estimate for the reference drop
    (kappa = 1, beta* = 10) over beds with alpha = 1, 10 (eta = 1, sigma = 0.3) and the rigid wall."""
    import json, sys
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import derived
    finf = (2 * 10 + 3 * 10 + 6) / (3 * (10 + 10 + 3))
    out = {}
    for name, W in (("alpha=1.0", w_coeffs(eta=1.0, alpha=1.0, Gamma=0.3)), ("alpha=10.0", w_coeffs(eta=1.0, alpha=10.0, Gamma=3.0)),
                    ("alpha=inf", w_coeffs(wall=True))):
        p, e, d = derived.table(name)
        sel = e >= 0.3
        wz, wx = np.array([W(1 + x) for x in e[sel]]).T
        out[name] = dict(eps=e[sel].tolist(), fn=np.asarray(d['f_n'])[sel].tolist(), ft=np.asarray(d['f_t'])[sel].tolist(),
                         fn_fr=(finf / (1 + finf * wz)).tolist(), ft_fr=(finf / (1 + finf * wx)).tolist())
    f = pathlib.Path(__file__).resolve().parents[1] / "data" / "first_reflection.json"
    f.write_text(json.dumps(out))
    print("written", f)


if __name__ == "__main__":
    main()
