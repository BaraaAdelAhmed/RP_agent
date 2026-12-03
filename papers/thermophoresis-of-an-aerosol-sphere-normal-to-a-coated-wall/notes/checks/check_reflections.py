"""Independent check of the coated-wall solver by the method of reflections (2nd-draft referee review).

Far from the wall the particle is a temperature dipole, T' = R1 E a^3 z/r^3, and a potential (source) dipole of
the flow, v = U a^3/(2 r^3) (3 cos(theta) r_hat - z_hat) (force-free, no stresslet, whatever the slip coefficients).
One reflection from the wall at z = -b, with Phi(tau) exact, gives, in units of a and U_s:
  thermal   : the reflected gradient at the particle, E_ref/E = R1 * int tau^2 Phi e^{-2 b tau} dtau
  flow      : reflection of the source dipole by a wall with frictional slip C_mw,
              v_ref = -(U/2) int tau^2 [1 + (2 + delta) b tau] e^{-2 b tau} dtau, delta = -4 C tau/(1 + 2 C tau)
  creep     : wall slip sigma dT/drho driven by the gas temperature at the wall, -R1 int tau (1+Phi) e^{-b tau} J0,
              v_c = -b int tau s(tau)/(1 + 2 C tau) e^{-b tau} dtau, s = sigma R1 tau^2 (1+Phi) e^{-b tau}
  U = [U0 (1 + E_ref/E) + v_c] / (1 + I_H/2).
Errors: Faxen terms and second reflections, O((a/b)^5) or smaller. Derivation in notes/referee_report.md, item M1.
Small-(a/b) expansion (Phi = -1 + 2 C_eff tau, C_eff = C_tw* + d*/k_c*):
  U/U0 = 1 - (a/b)^3 (R1/4 + 1/2) + (a/b)^4 [3/4 R1 C_eff + 3/2 C_mw - 3/2 sigma R1 C_eff / U0] + ...
Run: python3 -I check_reflections.py (from this folder; it imports code/solver.py by path).
"""
import os, sys
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "code"))
from reflections import reflections, series   # independent of solver.py (its own Phi, R1, U0)  # noqa: E402
from solver import solve, REF                   # the code under test  # noqa: E402


CASES = {
    "uncoated reference (d=0)": dict(REF, d=0.0),
    "coated reference": dict(REF),
    "coated, k*=0.1": dict(REF, ks=0.1),
    "coated, k*=100, Ct*=0.02": dict(REF, ks=100.0, Ct=0.02),
    "thin coating d/a=0.1, kc*=1": dict(REF, d=0.1, kc=1.0),
    "deposit-like kc*=1, d/a=10": dict(REF, kc=1.0, d=10.0),
}

if __name__ == "__main__":
    print(f"{'case':30s} {'a/b':>6s} {'solver':>12s} {'reflections':>12s} {'diff':>10s} {'diff/(a/b)^5':>13s}")
    worst = 0.0
    for name, p in CASES.items():
        for ab in (0.02, 0.05, 0.1, 0.2, 0.3):
            u = solve(ab, **p); r = reflections(ab, **p); c5 = (u - r) / ab ** 5
            if ab <= 0.1:
                worst = max(worst, abs(c5))
            print(f"{name:30s} {ab:6.2f} {u:12.8f} {r:12.8f} {u - r:10.1e} {c5:13.3f}")
    p = CASES["uncoated reference (d=0)"]
    for ab in (0.02, 0.05):
        print(f"two-term series vs solver, uncoated, a/b={ab}: {series(ab, **p):.10f} {solve(ab, **p):.10f}")
    ok = worst < 10
    print(("PASS" if ok else "FAIL") + f" solver - reflections = O((a/b)^5): |diff|/(a/b)^5 <= {worst:.2f} for a/b <= 0.1 in all cases")
