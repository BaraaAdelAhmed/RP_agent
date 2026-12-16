"""Figure V1: validation in the two limits (Section 5.1)."""
from common import *

d = np.load(RES / "validation.npz")
H, a, b = d["H"], d["a"], d["b"]
Hf = 1.0 + np.geomspace(H[0] - 1, H[-1] - 1, 400)
fig, axs = plt.subplots(1, 2, figsize=(FULL, 2.6))

ax = axs[0]
yn = spline_log(H - 1, a[:, 1], Hf - 1)
yp = spline_log(H - 1, a[:, 0], Hf - 1)
ax.plot(Hf - 1, yn, **style(0), label="normal, present")
ax.plot(Hf - 1, yp, **style(1), label="parallel, present")
ax.plot(d["H_HANKEL"] - 1, d["hk"], "o", mfc="none", color=COLORS[0], ms=4, label="normal, Hankel solver")
ax.plot(d["H_DIRECT"] - 1, d["dr"][:, 0], "s", mfc="none", color=COLORS[1], ms=4, label="parallel, direct collocation")
ax.set_xscale("log"); ax.set_xlim(Hf[0] - 1, Hf[-1] - 1); ax.set_ylim(0, 1.05)
ax.set_xlabel(r"gap $H-1$"); ax.set_ylabel(r"wall correction ($ka\to0$)")
ax.legend(loc="lower right")
save_csv("v1_validation", "a", Hf - 1, {"normal": yn, "parallel": yp}, xname="H-1")
panel_label(ax, "a")

ax = axs[1]
curves = {}
for i, ka in enumerate(d["KA_SET"]):
    for j, (nm, lw) in enumerate([("x", 1.2), ("z", 0.7)]):
        y = np.abs(spline_log(H - 1, b[i, :, j], Hf - 1) - 1)
        st = style(i); st["ls"] = "-" if nm == "x" else "--"
        ax.plot(Hf - 1, y, **st, lw=lw, label=fr"$ka={ka:g}$, $f_{nm}$")
        curves[f"ka={ka:g} f_{nm}"] = y
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(Hf[0] - 1, Hf[-1] - 1)
ax.set_xlabel(r"gap $H-1$"); ax.set_ylabel(r"$|f/f^{\rm iso}-1|$")
ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5))
save_csv("v1_validation", "b", Hf - 1, curves, yscale="log", xname="H-1")
panel_label(ax, "b")
savefig(fig, "v1_validation")
