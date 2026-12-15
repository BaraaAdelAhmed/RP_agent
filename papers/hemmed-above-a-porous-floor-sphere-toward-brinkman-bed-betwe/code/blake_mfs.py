"""Independent solver (used by code/validation.py): slip sphere moving normal to a rigid plane, by the method of fundamental solutions with
Blake's (1971) closed-form image system. Shares no code with code/. Units mu = a = U = 1; drag normalised by the
unbounded slip drag 6 pi (1+2s)/(1+3s), s = slip length (= 1/beta*)."""
import sys
import numpy as np

def blake(x, x0, F):
    """Velocity at points x (P,3) of a point force 8*pi*F at x0 (z0>0) above a no-slip plane z=0."""
    h = x0[2]
    r = x - x0
    R = x - x0 * np.array([1, 1, -1])
    rn = np.linalg.norm(r, axis=1)[:, None]
    Rn = np.linalg.norm(R, axis=1)[:, None]
    u = F / rn + r * (r @ F)[:, None] / rn**3 - F / Rn - R * (R @ F)[:, None] / Rn**3
    # 2 h (d_jk^*) F_j d/dR_k { h R_i/R^3 - (delta_i3/R + R_i R_3/R^3) }, d* = diag(1,1,-1)
    G = F * np.array([1, 1, -1])          # G_k = F_j d*_jk
    e3 = np.array([0, 0, 1.0])
    R3 = R[:, 2:3]
    RG = (R @ G)[:, None]
    # d/dR_k (R_i/R^3) G_k = G_i/R^3 - 3 R_i RG/R^5
    t1 = h * (G / Rn**3 - 3 * R * RG / Rn**5)
    # d/dR_k (delta_i3 / R) G_k = -delta_i3 RG/R^3
    t2 = -e3 * RG / Rn**3
    # d/dR_k (R_i R_3/R^3) G_k = (G_i R_3 + R_i G_3)/R^3 - 3 R_i R_3 RG/R^5
    t3 = (G * R3 + R * G[2]) / Rn**3 - 3 * R * R3 * RG / Rn**5
    return u + 2 * h * (t1 - (t2 + t3))

def fib(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5**0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)

def drag(h, s, ns=400, nc=900, rs=0.55):
    c = np.array([0, 0, h])
    Xs = c + rs * fib(ns)
    n = fib(nc); X = c + n
    eps = 1e-5
    cols = []
    for k in range(ns):
        for j in range(3):
            F = np.eye(3)[j]
            u = blake(X, Xs[k], F)
            # velocity gradient by central differences: grad[p, a, b] = d u_b / d x_a
            gr = np.stack([(blake(X + eps * np.eye(3)[a], Xs[k], F) - blake(X - eps * np.eye(3)[a], Xs[k], F)) / (2 * eps)
                           for a in range(3)], 1)
            tau = gr + gr.transpose(0, 2, 1)
            tn = np.einsum('pab,pb->pa', tau, n)
            w = u - s * tn                       # slip: tangential part of (u - s tau.n) = U_t
            wt = w - n * np.einsum('pa,pa->p', w, n)[:, None]
            un = np.einsum('pa,pa->p', u, n)
            cols.append(np.concatenate([un, wt.ravel()]))
    A = np.array(cols).T
    U = np.array([0, 0, 1.0])
    Ut = U - n * (n @ U)[:, None]
    b = np.concatenate([n @ U, Ut.ravel()])
    f, *_ = np.linalg.lstsq(A, b, rcond=1e-12)
    res = np.linalg.norm(A @ f - b) / np.linalg.norm(b)
    Fz = -8 * np.pi * f.reshape(ns, 3)[:, 2].sum()
    return -Fz / (6 * np.pi * (1 + 2 * s) / (1 + 3 * s)), res

if __name__ == '__main__':
    x = np.array([[0.3, -0.2, 0.0], [1.0, 2.0, 0.0]])
    print('wall residual', np.abs(blake(x, np.array([0.1, 0.4, 1.3]), np.array([0.3, -0.5, 1.0]))).max())
    for s, lab in ((0.0, 'no-slip'), (0.2, 'beta*=5')):
        for d in (0.4, 0.6, 0.8):
            for ns, nc in ((300, 700), (500, 1200)):
                W, res = drag(1 / d, s, ns, nc)
                print(f"{lab} delta={d} ns={ns}: W={W:.6f} residual={res:.1e}", flush=True)
