"""Faxen coefficient of a Navier-slip sphere in the creep cell, measured far from the wall (creep only)."""
import numpy as np, solver, json
out = {}
for Kn in (0.0, 0.03, 0.1):
    lam = solver.COEF["Cm"] * Kn
    for ka, H in ((0.1, 40.0), (0.1, 60.0)):
        co = dict(Ct=solver.COEF["Ct"], Cm=solver.COEF["Cm"], Cs=solver.COEF["Cs"], Ch=0.0)
        Ux, Uz, _ = solver.motion(ka, H, 1.0, Kn, beta=1.0, thermal_on=False, **co)
        Z = ka * H; e = np.exp(-Z); Uw = co["Cs"] * ka
        cx = (Ux.imag / (Uw * e) - (1 - Z)) / (ka**2 / 3)
        cz = -(Uz.real / (Uw * e) - Z) / (ka**2 / 3)
        out[f"Kn{Kn}_H{H}"] = dict(lam=lam, cx=cx, cz=cz, one_over_1p3lam=1 / (1 + 3 * lam), one_over_1p2lam=1 / (1 + 2 * lam))
print(json.dumps(out, indent=1)); json.dump(out, open("../notes/checks/faxen_slip_out.json", "w"), indent=1)
