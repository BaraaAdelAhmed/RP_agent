"""No-slip sphere in the creep cell far from the wall: Faxen coefficient against H and against the discretisation."""
import numpy as np, solver, json
NOSLIP = dict(Ct=0.0, Cm=0.0, Cs=1.0, Ch=0.0)
out = {}
for ka in (0.1, 0.2):
    for H in (10.0, 20.0, 40.0, 80.0):
        Ux, Uz, _ = solver.motion(ka, H, 1.0, 0.0, beta=1.0, thermal_on=False, **NOSLIP)
        Z = ka * H; e = np.exp(-Z)
        out[f"ka{ka}_H{H}"] = dict(cx=(Ux.imag / (ka * e) - (1 - Z)) / (ka**2 / 3), cz=-(Uz.real / (ka * e) - Z) / (ka**2 / 3))
        print(ka, H, out[f"ka{ka}_H{H}"], flush=True)
json.dump(out, open("../notes/checks/faxen_noslip_decay_out.json", "w"), indent=1)
