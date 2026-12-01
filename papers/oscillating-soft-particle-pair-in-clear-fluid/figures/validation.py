"""Validation of the oscillatory soft-pair solver against independent results; writes table_validation.tex and
prints a log (validation_log.txt)."""
import copy
import numpy as np
import mpmath as mp
from osc_pair import Pair, impedance, single_Z, csqrt
from potential_pair import added_mass

A = 1 / (1 + 1e-6)
log = open('validation_log.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n')

rows = []
# 1. isolated solid sphere: Stokes (1851) oscillating sphere, Z = 1 + lam + lam^2/9
for Wo in [0.1, 1.0, 10.0, 100.0]:
    lam = csqrt(-1j * Wo**2); ex = 1 + lam + lam**2 / 9
    z = single_Z(Wo, a1=1 / (1 + 1e-8))
    rows.append(('Isolated rigid sphere, $\\Wo=%g$' % Wo, 'Stokes', ex, z))
# 2. isolated porous sphere without core, steady limit: Neale et al.
def neale(be):
    t = 1 - np.tanh(be) / be
    return 2 * be**2 * t / (2 * be**2 + 3 * t)
for al in [5, 10, 20]:
    ref = neale(al)
    z = 2 * single_Z(1e-3, a1=1e-3, alD1=al, phi1=1.0) - single_Z(2e-3, a1=1e-3, alD1=al, phi1=1.0)
    rows.append(('Porous sphere, $\\alpha_{D}b_1=%d$, $\\Wo\\to0$' % al, 'Neale et al.', ref, z))
# 3. isolated slip sphere, steady limit: (1 + 2 l)/(1 + 3 l), slip length l = lambda a phi (phi = 1 here)
for lam in [0.1, 1.0, 10.0]:
    z = 2 * single_Z(1e-3, a1=1 / (1 + 1e-8), lam1=lam, phi1=1.0) - single_Z(2e-3, a1=1 / (1 + 1e-8), lam1=lam, phi1=1.0)
    rows.append(('Slip sphere, $\\lambda_1=%g$, $\\Wo\\to0$' % lam, 'Basset', (1 + 2 * lam) / (1 + 3 * lam), z))
# 4. two rigid spheres, Wo -> 0: Stimson & Jeffery (co-directional), linear extrapolation in Wo from 1e-3, 2e-3
def sj(d):
    h = mp.mpf(2) / d; al = mp.acosh(h / 2); s = 0
    for n in range(1, 400):
        s += mp.mpf(n * (n + 1)) / ((2 * n - 1) * (2 * n + 3)) * (1 - (4 * mp.sinh((n + mp.mpf(1) / 2) * al)**2
             - (2 * n + 1)**2 * mp.sinh(al)**2) / (2 * mp.sinh((2 * n + 1) * al) + (2 * n + 1) * mp.sinh(2 * al)))
    return float(4 * mp.sinh(al) / 3 * s)
for d in [0.5, 0.8, 0.9]:
    W = []
    for Wo in [1e-3, 2e-3]:
        Z = impedance(Wo, d, a1=A, a2=A, N=40); Zs = single_Z(Wo, a1=A)
        W.append(((Z[0, 0] + Z[0, 1]) / Zs).real)
    W0 = 2 * W[0] - W[1]
    rows.append(('Two rigid spheres, $\\delta=%g$, $\\Wo\\to0$' % d, 'Stimson \\& Jeffery', sj(d), W0))
# 5. two rigid spheres, Wo -> infinity: potential-flow added mass, Richardson extrapolation in 1/Wo
for d in [0.5, 0.8]:
    m = added_mass(d)
    C = []
    for Wo in [100.0, 200.0]:
        Z = impedance(Wo, d, a1=A, a2=A, N=24)
        C.append(-9 * Z[0, 1].imag / Wo**2)
    rows.append(('Two rigid spheres, $\\delta=%g$, $\\Wo\\to\\infty$' % d, 'Potential flow', m[0, 1], 2 * C[1] - C[0]))

say('%-50s %-20s %-22s %-22s %s' % ('case', 'reference', 'ref', 'present', 'rel err'))
for c, r, ref, z in rows:
    say('%-50s %-20s %-22s %-22s %.2e' % (c, r, np.round(ref, 6), np.round(z, 6), abs(z - ref) / abs(ref)))

# 6. reciprocity and the two force evaluations for an unequal soft pair
kw = dict(a1=0.5, a2=1.2, b2=2.0, alD1=10, alD2=4, phi1=0.9, phi2=0.8, lam1=1, lam2=0.3, xi=0.3)
rec = []
for Wo in [0.1, 1.0, 10.0, 50.0]:
    Zr = impedance(Wo, 0.8, N=32, **kw)
    Za = impedance(Wo, 0.8, N=32, jump='absolute', **kw)
    P = Pair(Wo, 0.8, N=32, **kw); P.solve([1.0, 0.7j])
    f1, f2, f3 = P.force_theorem(0), P.force_quad(0, 'ext'), P.force_quad(0, 'shell')
    rec.append((Wo, abs(Zr[0, 1] - Zr[1, 0]) / abs(Zr[0, 1]), abs(Za[0, 1] - Za[1, 0]) / abs(Za[0, 1]),
                max(abs(f2 - f1), abs(f3 - f1)) / abs(f1)))
    say('Wo=%g reciprocity(relative jump)=%.1e  (absolute jump)=%.1e  force methods=%.1e' % rec[-1])

with open('table_validation.tex', 'w') as f:
    f.write('\\begin{tabular}{llccc}\n\\toprule\n')
    f.write('Case & Reference & Reference value & Present & Relative error\\\\\n\\midrule\n')
    def fmt(v):
        v = complex(v)
        return ('$%.6f$' % v.real) if abs(v.imag) < 1e-12 else ('$%.4f%+.4f\\,\\mathrm{i}$' % (v.real, v.imag))
    for c, r, ref, z in rows:
        val = z if abs(complex(ref).imag) > 1e-12 else complex(z).real
        f.write('%s & %s & %s & %s & $%s$\\\\\n' % (c, r, fmt(ref), fmt(val),
                ('%.1e' % (abs(z - ref) / abs(ref))).replace('e-0', '\\times10^{-').replace('e-', '\\times10^{-') + '}'))
    f.write('\\bottomrule\n\\end{tabular}\n')
with open('table_reciprocity.tex', 'w') as f:
    f.write('\\begin{tabular}{cccc}\n\\toprule\n')
    f.write('$\\Wo$ & $|Z_{12}-Z_{21}|/|Z_{12}|$, jump on $\\bu-U_k\\be_z$ & $|Z_{12}-Z_{21}|/|Z_{12}|$, jump on $\\bu$ & force evaluations\\\\\n\\midrule\n')
    for r in rec:
        f.write('$%g$ & $%s$ & $%s$ & $%s$\\\\\n' % tuple([r[0]] + [('%.1e' % x).replace('e-0', '\\times10^{-').replace('e-', '\\times10^{-') + '}' for x in r[1:]]))
    f.write('\\bottomrule\n\\end{tabular}\n')
