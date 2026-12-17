"""Independent check: far-field asymptotics of the exact mobility functions.
(1) Settling: Lorentz reflection, 1 - M = (9/8)(a/h) (1+2 lam)/(1+3 lam) + O((a/h)^3).
(2) Thermal and creep drift: wall correction W = f - f_inf, with f_inf the isolated sphere plus Faxen's term,
    must vanish as a power of a/h; the observed exponent is fitted."""
import sys, json, numpy as np
sys.path.insert(0, "code")
import solver
d = np.load("results/mobility.npz")
H = d["H_GRID"]
out = {}
for Kn in (0.01, 0.03, 0.1):
    lam = solver.COEF["Cm"] * Kn
    phi = (1 + 2 * lam) / (1 + 3 * lam)
    M = d[f"m_{Kn}"]
    sel = H > 10
    c = (1 - M[sel]) * H[sel] / phi
    out[f"lorentz_Kn{Kn}"] = dict(coef_at_H80=float(c[-1]), expected=9 / 8, rel_err_H20=float(abs(np.interp(20, H, (1 - M) * H / phi) / (9 / 8) - 1)))
sel = (d["tag"] == "A") & np.isclose(d["par"][:, 0], 0.05) & np.isclose(d["par"][:, 2], 5.7)
par, val = d["par"][sel], d["val"][sel]; o = np.argsort(par[:, 1]); Hh, fx, fz = par[o, 1], val[o, 0], val[o, 1]
ka, F = 0.05, solver.brock_factor(5.7, 0.03); Z = ka * Hh; e = np.exp(-Z)
Wx = (fx - e * ((1 - Z) + ka**2 / 3 - F)) / e
Wz = (fz - e * (Z - ka**2 / 3 + F)) / e
for nm, W in (("x", Wx), ("z", Wz)):
    s = (Hh > 8) & (Hh < 40)
    p = np.polyfit(np.log(Hh[s]), np.log(np.abs(W[s])), 1)
    out[f"W{nm}_exponent"] = float(p[0])
np.savez("notes/checks/far_field.npz", H=Hh, Wx=Wx, Wz=Wz, Hg=H, **{f"M{k}": d[f"m_{k}"] for k in (0.01, 0.03, 0.1)})
print(json.dumps(out, indent=1)); json.dump(out, open("notes/checks/far_field_out.json", "w"), indent=1)
