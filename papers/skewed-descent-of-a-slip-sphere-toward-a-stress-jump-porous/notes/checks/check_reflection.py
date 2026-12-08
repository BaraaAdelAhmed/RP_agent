"""Independent check of the bed reflection (2nd-draft referee review): see code/first_reflection.py for the
derivation (sympy, from the Fourier-transformed Stokes and Brinkman equations; no use of the solver)."""
import sys, pathlib, csv
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "code"))
from first_reflection import w_coeffs

if __name__ == "__main__":
    Ww = w_coeffs(wall=True)
    for hh in (2.0, 5.0):
        a, b = Ww(hh)
        print(f"rigid wall h={hh}: 6pi w_zz h = {a*hh:.6f} (-9/8), 6pi w_xx h = {b*hh:.6f} (-9/16)")
    # reference bed: alpha=10, eta=1, sigma=0.3 -> Gamma = sigma*alpha/eta = 3; reference drop kappa=1, beta*=10
    finf = (2 * 10 + 3 * 10 + 6) / (3 * (10 + 10 + 3))
    Wb = w_coeffs(eta=1.0, alpha=10.0, Gamma=3.0)
    src = pathlib.Path(__file__).resolve().parents[2] / "figure_src/data"
    def col(fn, name):
        rows = list(csv.DictReader(l for l in open(src / fn) if not l.startswith('#')))
        key = r'$\alpha=10$'
        return np.array([float(r['eps']) for r in rows]), np.array([float(r[key]) for r in rows]), key
    print("reference drop over the reference bed: full solution vs first reflection")
    for fn, idx in (("fig4_permeability__a.csv", 0), ("fig4_permeability__b.csv", 1)):
        eps, f, key = col(fn, '')
        for e in (1.0, 2.0, 5.0, 10.0):
            j = np.argmin(abs(eps - e)); hh = 1 + eps[j]
            fr = finf / (1 + finf * Wb(hh)[idx])
            print(f"  {'f_n' if idx == 0 else 'f_t'} eps={eps[j]:.3g} full={f[j]:.6f} first-refl={fr:.6f} "
                  f"rel.diff={abs(fr/f[j]-1):.2e} (x h^3 = {abs(fr/f[j]-1)*hh**3:.3f})  [{key}]")
