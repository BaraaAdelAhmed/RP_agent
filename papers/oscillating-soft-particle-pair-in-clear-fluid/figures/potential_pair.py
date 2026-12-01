"""Independent potential-flow (inviscid) added-mass matrix of two coaxial solid spheres translating along their line of
centres: phi = sum_j sum_n A_jn r_j^{-n-1} P_n(cos th_j), Neumann condition on each sphere imposed by least squares.
Returns m_kj / (rho (2/3) pi b1^3)  (so that an isolated sphere gives 1), with F_k = -sum_j m_kj dU_j/dt."""
import numpy as np
from scipy.special import eval_legendre, roots_legendre


def dP(n, z):
    if n == 0:
        return 0 * z
    return n * (z * eval_legendre(n, z) - eval_legendre(n - 1, z)) / (z * z - 1)


def added_mass(delta, b2=1.0, N=40):
    b = [1.0, b2]; h = (1 + b2) / delta
    M = 2 * N
    th = np.pi * (np.arange(1, M + 1) - 0.5) / M
    A = np.zeros((2 * M, 2 * N)); out = []
    def grad(j, n, rj, tj):   # (d/dr, (1/r) d/dth) of r^{-n-1} P_n in frame j
        z = np.cos(tj)
        return -(n + 1) * rj**(-n - 2) * eval_legendre(n, z), rj**(-n - 2) * (-np.sin(tj)) * dP(n, z)
    for k in range(2):
        zk = 0 if k == 0 else h
        for i, t in enumerate(th):
            row = k * M + i
            for j in range(2):
                zj = 0 if j == 0 else h
                x = b[k] * np.sin(t); zg = zk + b[k] * np.cos(t)
                rj = np.hypot(x, zg - zj); tj = np.arctan2(x, zg - zj)
                c = np.cos(t - tj); s = np.sin(t - tj)
                for n in range(1, N + 1):
                    gr, gt = grad(j, n, rj, tj)
                    A[row, j * N + n - 1] = (c * gr + s * gt) * b[j]**(n + 2)
    m = np.zeros((2, 2))
    xg, wg = roots_legendre(200); tq = np.arccos(xg)
    for jU in range(2):
        R = np.zeros(2 * M)
        R[jU * M:(jU + 1) * M] = np.cos(th)
        x = np.linalg.lstsq(A, R, rcond=None)[0]
        for k in range(2):
            zk = 0 if k == 0 else h
            I = 0
            for t, w in zip(tq, wg):
                ph = 0
                for j in range(2):
                    zj = 0 if j == 0 else h
                    xx = b[k] * np.sin(t); zg = zk + b[k] * np.cos(t)
                    rj = np.hypot(xx, zg - zj); tj = np.arctan2(xx, zg - zj)
                    for n in range(1, N + 1):
                        ph += x[j * N + n - 1] * b[j]**(n + 2) * rj**(-n - 1) * eval_legendre(n, np.cos(tj))
                I += w * ph * np.cos(t)
            # m U = -rho \oint phi cos dS  ; normalise by (2/3) pi b1^3
            m[k, jU] = -2 * np.pi * b[k]**2 * I / (2 / 3 * np.pi)
    return m


if __name__ == "__main__":
    for d in [0.01, 0.5, 0.8, 0.9]:
        print(d, added_mass(d))
