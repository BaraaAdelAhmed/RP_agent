"""(i) Lorentz reciprocity: the resistance matrix of two slip spheres (forces/torques per unit U_j, Omega_j) must be
symmetric, because the Navier-slip Stokes problem is self-adjoint; (ii) dissipation: it must be negative definite;
(iii) convergence rate of U and Omega with the truncation N (exponential, log-linear error)."""
import sys; sys.path.insert(0, '../../figures')
import numpy as np, tp_pair as tp
print('(i)-(ii) resistance matrix R (rows F1,F2,L1,L2; cols U1,U2,Om1,Om2)')
for a2, s, cm in ((1.0, 0.95, 0.057), (0.5, 0.99, 0.1), (2.0, 0.9, 0.0)):
    p = tp.Pair(a2=a2, d=(1 + a2) / s, Kn=1.0, Cm=(cm, cm), Ct=(0.1, 0.1), N=100, cluster=1.0 if s > 0.98 else 0)
    R = p.FT[:, 1:]
    asym = np.abs(R - R.T).max() / np.abs(R).max()
    ev = np.linalg.eigvalsh((R + R.T) / 2)
    print(f'  lambda={a2}, s={s}, Cm*={cm}: max|R-R^T|/max|R| = {asym:.1e}; eigenvalues {np.round(ev, 3)}')
print('(iii) convergence: |q(N) - q(160)| for identical spheres k*=10, C_h=3')
for s in (0.9, 0.99, 0.999):
    ref = tp.Pair(d=2 / s, k=(10, 10), Ch=(3, 3), N=160, cluster=1.0 if s > 0.98 else 0).velocities()
    rows = []
    for N in (10, 20, 30, 40, 60, 80, 100, 120):
        U, O = tp.Pair(d=2 / s, k=(10, 10), Ch=(3, 3), N=N, cluster=1.0 if s > 0.98 else 0).velocities()
        rows.append((N, abs(U[0] - ref[0][0]), abs(O[0] - ref[1][0])))
    rows = np.array(rows); ok = rows[:, 1] > 1e-13
    rate = -np.polyfit(rows[ok, 0], np.log(rows[ok, 1]), 1)[0]
    print(f'  s={s}: ' + ' '.join(f'N{int(n)}:{e:.1e}' for n, e, _ in rows) + f'  -> error ~ exp(-{rate:.3f} N)')
