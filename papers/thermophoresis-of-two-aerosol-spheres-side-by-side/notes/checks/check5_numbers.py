"""Number consistency: recompute every number quoted in the abstract and conclusion from the cached figure data
(figures/data/*.npz) or the closed forms, and compare with the value printed in the text."""
import sys; sys.path.insert(0, '../../figures')
import numpy as np, tp_pair as tp
from scipy.optimize import brentq
D = lambda n: np.load(f'../../figures/data/{n}.npz')
rows = []
def chk(name, printed, value, tol):
    rows.append((name, printed, value, abs(printed - value) <= tol))
I = D('identical'); s = I['s']; j = np.argmin(abs(s - 0.95))
for k, p0, p3 in ((10, 7.2, 8.4), (30, 7.5, 11.0)):
    chk(f'slowing k*={k}, Ch=0 (%)', p0, 100 * (1 - I[f'U_{k}_0.0'][j] / tp.U0_single(k=k, Ch=0)), 0.06)
    chk(f'slowing k*={k}, Ch=3 (%)', p3, 100 * (1 - I[f'U_{k}_3.0'][j] / tp.U0_single(k=k, Ch=3)), 0.1)
C = D('contrast'); r = (C['U1_100_3.0'] - C['U2_100_3.0'])[-1] / (C['U1_100_0.0'] - C['U2_100_0.0'])[-1]
chk('reorientation faster (%)', 56, 100 * (r - 1), 1)
B = D('doublet'); lam = B['lam']; m = lam >= 0.25
chk('doublet rotation faster (%)', 65, 100 * (B['Od_1000_3.0'][m].min() / B['Od_1000_0.0'][m].min() - 1), 2)
chk('doublet translation ratio', 2.6, B['Ud_1000_0.0'][-1] / B['Ud_1000_3.0'][-1], 0.1)
chk('doublet vs free pair (%)', 4.7, 100 * (1 - B['Ud_10_0.0'][-1] / B['Uf1_10_0.0'][-1]), 0.1)
cm = D('param_cm'); x = cm['x']
for chs, p in ((3 / 1.17, 0.10), (1.0, 0.26)):
    U = cm[f'U_10_{chs:.3f}']; z = x[np.where(np.diff(np.sign(U)))[0][0]]
    chk(f'reversal C_m* (C_h/C_s={chs:.2f})', p, z, 0.01)
ch = D('param_ch'); xc = ch['x']
chk('pair reversal C_h/C_s k2*=100', 2.13, xc[np.where(np.diff(np.sign(ch['P2_100'])))[0][0]], 0.04)
chk('isolated reversal C_h/C_s k*=100', 2.37, brentq(lambda c: tp.U0_single(k=100, Kn=1, Ct=0.109, Cm=0.057, Ch=c * 1.17), 0, 4), 0.01)
ct = D('param_ct')
chk('U k*=10 at C_t*=0', 0.16, ct['U_10_0.000'][0], 0.006); chk('U k*=10 at C_t*=0.5', 0.54, ct['U_10_0.000'][-1], 0.006)
chk('k*_rev (Kn=0.05, Ch=3)', 54, brentq(lambda k: tp.U0_single(k=k, Ch=3), 1, 1e4), 0.6)
chk('U0 k*=100, Ch=3', -0.01656, tp.U0_single(k=100, Ch=3), 1e-5)
print(f'{"quantity":40s} {"printed":>9s} {"computed":>10s}  ok')
for n, p, v, ok in rows:
    print(f'{n:40s} {p:9.4g} {v:10.4g}  {"yes" if ok else "MISMATCH"}')
