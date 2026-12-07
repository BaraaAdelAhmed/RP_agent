"""Table III: convergence of the truncated Legendre series for the fields (U, U_w and S are exact closed forms)."""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "code"))
import solver as S  # noqa: E402
from rp_agent.numbers import record  # noqa: E402

KAP, GAM, ME = 2.3, 6.1, 2.1
P = 1 / 7.0       # M^2/Omega_T^2 = alpha_e/(eps eta nu) = 1/(Pr eps eta), water Pr = 7, eps = eta = 1
Ns = [4, 8, 16, 32, 64]
cases = [
    ("$\\Theta^s_e(1,0)$", lambda N: S.theta_e(1.0, 0.0, 0.0, KAP, GAM, N=N).real),
    ("$|\\Theta^\\omega_e(1,0)|$, $\\Omega_T=3$", lambda N: abs(S.theta_e(1.0, 0.0, 3.0, KAP, GAM, N=N))),
    ("$|\\Theta^\\omega_e(1.2,0)|$, $\\Omega_T=3$", lambda N: abs(S.theta_e(1.2, 0.0, 3.0, KAP, GAM, N=N))),
    ("$v^s_\\theta(1.5,\\pi/4)$, $\\lambda=1$", lambda N: S.velocity_field(1.5, np.pi / 4, 1.0, 0.0, KAP, GAM, P, ME, N=N)[1].real),
    ("$|v^\\omega_\\theta(1.5,\\pi/4)|$, $\\lambda=1$, $\\Omega_T=2$",
     lambda N: abs(S.velocity_field(1.5, np.pi / 4, 1.0, 2.0, KAP, GAM, P, ME, N=N)[1])),
]
rows = []
worst_far = 0.0
for name, fn in cases:
    vals = [float(fn(N)) for N in Ns]
    rows.append((name, vals))
    if "(1," not in name:
        worst_far = max(worst_far, abs(vals[-2] - vals[-1]) / abs(vals[-1]))
pole_err = abs(rows[0][1][-2] - rows[0][1][-1]) / rows[0][1][-1]
record("ConvPoleErr", pole_err, "{:.0e}", "relative change of Theta_s at the cap pole from N=32 to 64")
record("ConvFieldErr", worst_far, "{:.0e}", "max relative change N=32 -> 64 off the surface")

with open(HERE / "table_convergence.tex", "w") as f:
    f.write("\\begin{tabular}{l" + "c" * len(Ns) + "}\n\\toprule\n")
    f.write("Quantity & " + " & ".join(f"$N={N}$" for N in Ns) + " \\\\\n\\midrule\n")
    for name, vals in rows:
        f.write(name + " & " + " & ".join(f"{v:.6f}" for v in vals) + " \\\\\n")
    f.write("\\bottomrule\n\\end{tabular}\n")
print(open(HERE / "table_convergence.tex").read())
