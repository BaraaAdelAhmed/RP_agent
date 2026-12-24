"""Admissible range of the stress-jump coefficient: zeros of the determinant of the poloidal floor system
(images.Floor.poloidal_matrix) and of the toroidal denominator kappa (kappa + gamma lambda + S) for kappa > 0.

Scan: 10^-6 <= kappa <= 10^4 (4000 points, log-spaced), alpha = 1 ... 1000, gamma = 0.5, 1, 2, 4, and
beta = x sqrt(gamma). A zero is detected by a sign change of the real determinant (the system is real up to the
factors i of its rows) or of the toroidal denominator. Records the smallest x without a zero and the largest x with
one, over the whole scan."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from images import Floor                                     # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from rp_agent.numbers import record                          # noqa: E402

KAPPA = np.logspace(-6, 4, 4000)
ALPHAS = np.logspace(0, 3, 7)
GAMMAS = (0.5, 1.0, 2.0, 4.0)
XS = (-1.2, -1.1, -1.05, -1.02, -1.01, -0.999, -0.99, -0.95, -0.9, -0.5, 0.0, 0.5, 1.0)


def has_zero(alpha, gam, beta):
    fl = Floor('brinkman', gam=gam, ad=alpha * alpha, S=beta * alpha)
    lam = np.sqrt(KAPPA ** 2 + alpha * alpha / gam)
    # rows 0 and 3 carry a factor i, columns are real otherwise: multiply them out to get a real determinant
    M = fl.poloidal_matrix(KAPPA, lam)
    D = np.linalg.det(M)
    d = (D / np.exp(1j * np.angle(D[0]))).real                 # constant phase removed
    t = fl.toroidal_denominator(KAPPA, lam)
    return bool(np.any(np.sign(d[1:]) != np.sign(d[:-1])) or np.any(t <= 0))


def main():
    rows = {}
    for x in XS:
        rows[x] = any(has_zero(a, g, x * np.sqrt(g)) for a in ALPHAS for g in GAMMAS)
        print(f"beta/sqrt(gamma) = {x:+.3f}: {'zero found' if rows[x] else 'no zero'}")
    ok = [x for x in XS if not rows[x]]
    bad = [x for x in XS if rows[x]]
    record('AdmMinX', min(ok), fmt='{:.3f}', desc='smallest beta/sqrt(gamma) scanned with no zero (alpha 1-1000, gamma 0.5-4)')
    record('AdmMaxBadX', max(bad), fmt='{:.2f}', desc='largest beta/sqrt(gamma) scanned with a zero')


if __name__ == '__main__':
    main()
