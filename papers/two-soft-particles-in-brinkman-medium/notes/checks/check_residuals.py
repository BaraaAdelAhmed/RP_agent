"""Residuals of all boundary conditions at 400 test angles, for square vs least-squares collocation."""
import sys, numpy as np
sys.path.insert(0, 'figures'); sys.path.insert(0, '.')
import soft_pair as S

def residuals(P, delta, x, N, M=400):
    n = np.arange(2, N+2, dtype=float); h = (P.b[0]+P.b[1])/delta
    th = np.pi*(np.arange(1, M+1)-0.5)/M
    out = np.zeros((2, 6, M))
    col = lambda k, t: x[6*N*k + t*N: 6*N*k + (t+1)*N]
    for k in range(2):
        j = 1-k; zk = 0.0 if k == 0 else h; zj = h-zk
        mk, ak, bk, alk = P.eta[k], P.a[k], P.b[k], P.al[k]
        for i, t in enumerate(th):
            ct, st = np.cos(t), np.sin(t)
            core = sum(S._fields(kd, n, ak, t, alk, mk, S._rref(kd, k, P)) @ col(k, ti) for ti, kd in enumerate(S.SHELL))
            out[k, 0, i] = core[0] - P.U[k]*ct
            out[k, 1, i] = core[1] - P.lam[k]*ak/mk*core[3] + P.U[k]*st
            x_ = bk*st; zg = zk+bk*ct; rj = np.hypot(x_, zg-zj); tj = np.arctan2(x_, zg-zj)
            c, s = np.cos(t-tj), np.sin(t-tj)
            sh = sum(S._fields(kd, n, bk, t, alk, mk, S._rref(kd, k, P)) @ col(k, ti) for ti, kd in enumerate(S.SHELL))
            ex = sum(S._fields(kd, n, bk, t, P.al3, 1.0, bk) @ col(k, 4+ti) for ti, kd in enumerate(S.EXT))
            ex = ex[:4] + sum(S._rotate(S._fields(kd, n, rj, tj, P.al3, 1.0, P.b[j]), c, s) @ col(j, 4+ti) for ti, kd in enumerate(S.EXT))
            out[k, 2, i] = sh[0]-ex[0]; out[k, 3, i] = sh[1]-ex[1]
            out[k, 4, i] = sh[2] - x[12*N+k] - mk*alk**2*P.U[k]*bk*ct - ex[2]
            out[k, 5, i] = sh[3] - P.J[k]*sh[1] - ex[3]
    return np.abs(out).max(axis=2)

if __name__ == "__main__":
    base = dict(a1=0.5, b2=2.0, a2=1.0, al1=10, al2=5, al3=1, lam1=1, lam2=1, xi=-0.1, Ur=1)
    P = S.Params(**base)
    for d in [0.5, 0.8]:
        for N, ov in [(24, 1.0), (24, 2.0), (40, 1.0), (40, 2.0)]:
            F2, F1, x = S.solve_pair(P, d, N=N, oversample=ov)
            r = residuals(P, d, x, N)
            print(f"delta={d} N={N} ov={ov}: W={F2/S.F_isolated(P):.6f}  M1/M2={F1/F2:.6f}")
            print("   max residual [core ur, core slip, ur, uth, trr, jump]  p1:", " ".join("%.1e" % v for v in r[0]), " p2:", " ".join("%.1e" % v for v in r[1]))
