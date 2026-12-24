"""Independent check of the bed-only thermophoretic velocity through the reciprocal identity (eq:reciprocal):

    U Fhat_z = -Cs * int_Sp grad_s T . (sigma_hat . n) dS  -  beta*alpha * Cb * int_{z=0} vhat_h . grad_h T' dA
               - alpha^2 * Cf * int_{z=0} T' vhat_z dA,

where (vhat, sigma_hat) is the drag problem (unit translation along z, same frictional slip, no creep). The last term is the creep along the fibres inside the bed (coefficient Cf). Only the
drag problem and the temperature enter; the force-free solution U is computed separately and compared."""
import numpy as np

from images import Floor
from solver import Thermophoresis, brock
from sphere import slip_rows, frames
from thermal import far_field


def drag_problem(tp):
    """Coefficients of the unit-translation (Uz = 1) problem without creep, and its force Fz."""
    u, g, p = tp.fl.fields(tp.X)
    A = slip_rows(u, g, tp.n, tp.Cm)
    et, ep = frames(tp.n)
    V = np.array([0, 0, 1.0])[:, None] + 0 * tp.Xl
    b = np.concatenate([np.einsum('ip,ip->p', V, tp.n), np.einsum('ip,ip->p', V, et),
                        np.einsum('ip,ip->p', V, ep)])
    sc = 1 / np.maximum(np.linalg.norm(A, axis=0), 1e-300)
    c, *_ = np.linalg.lstsq(A * sc, b, rcond=None)
    c = c * sc
    return c, tp.loads(c[:, None])[1, 0]


def reciprocal_velocity(floor, h, kb, kp, Ct, Cm, Cs, Cb, N=12, mmax=2, nq=48, nr=400, rmax=400.0, Cf=0.0):
    tp = Thermophoresis(floor, h, kb, kp, Ct=Ct, Cm=Cm, Cs=Cs, Cb=Cb, N=N, mmax=mmax, Cf=Cf)
    U = tp.solve(('Uz',))['Uz']                       # direct force-free solution
    c, Fz = drag_problem(tp)
    # ---- sphere term: Gauss-Legendre in cos(theta), axisymmetric so a few phi suffice
    mu, w = np.polynomial.legendre.leggauss(nq)
    nph = 8
    ph = 2 * np.pi * np.arange(nph) / nph
    M_, P_ = np.meshgrid(mu, ph, indexing='ij')
    W = (w[:, None] * np.ones_like(P_) * 2 * np.pi / nph).ravel()
    s = np.sqrt(1 - M_ ** 2)
    n = np.array([s * np.cos(P_), s * np.sin(P_), M_]).reshape(3, -1)
    X = n + np.array([0, 0, h])[:, None]
    u, g, p = tp.fl.fields(X)
    uh, gh, ph_ = u @ c, g @ c, p @ c
    tr = -ph_ * n + np.einsum('kip,kp->ip', gh, n) + np.einsum('ikp,kp->ip', gh, n)
    _, gT = tp.th.gas(X)
    _, gTi = far_field(tp.d, X)
    gradT = gT @ tp.a + gTi
    gs = gradT - n * np.einsum('ip,ip->p', gradT, n)
    I_s = (np.einsum('ip,ip->p', gs, tr) * W).sum()
    # ---- bed term: axisymmetric radial integral on the bed surface (rho = tan map)
    t, wt = np.polynomial.legendre.leggauss(nr)
    tmax = np.arctan(rmax / h)
    th = 0.5 * tmax * (t + 1)
    rho = h * np.tan(th)
    wr = 0.5 * tmax * wt * h / np.cos(th) ** 2
    Xb = np.array([rho, 0 * rho, 0 * rho])
    ub, _, _ = tp.fl.fields(Xb, grad=False)
    vr, vz = (ub @ c)[0], (ub @ c)[2]
    Tb, gTb = tp.th.gas(Xb)
    dT = (gTb @ tp.a)[0]
    I_b = 2 * np.pi * (vr * dT * rho * wr).sum()
    I_f = 2 * np.pi * (vz * (Tb @ tp.a) * rho * wr).sum()
    S = floor.S if floor.kind == 'brinkman' else 0.0
    ad = floor.ad if floor.kind == 'brinkman' else 0.0
    U_rec = (-Cs * I_s - S * Cb * I_b - ad * Cf * I_f) / Fz
    return dict(U=U, U_rec=U_rec, Fz=Fz, I_s=I_s, I_b=I_b, I_f=I_f, U0=brock(kp, Cs, Ct, Cm))


if __name__ == '__main__':
    fl = Floor('brinkman', gam=1.0, ad=100.0, S=5.0)
    for Cb, Cf in ((0.0, 0.0), (1.17, 0.0), (0.0, 0.39), (1.17, 0.39)):
        for h in (1.5, 2.0, 3.0):
            r = reciprocal_velocity(fl, h, 2.0, 10.0, 0.1, 0.05, 1.17, Cb, Cf=Cf)
            print(f"Cb={Cb} Cf={Cf} h={h}: U*={-r['U']/r['U0']:.7f} reciprocal={-r['U_rec']/r['U0']:.7f} "
                  f"rel={abs(r['U_rec']/r['U']-1):.2e}")
