"""Length scales that organise the results: viscous penetration depth delta_v/b = sqrt(2)/Wo (exact consequence of
the definitions of delta_v and Wo) compared with the gap (eps b, eps = 1) and the Darcy lengths sqrt(k_p)/b = 1/alpha_p
of three layers. Markers: rigid-wall crossovers Wo_c (computed, Sec. results) and transparency crossovers
Wo_c^down = alpha_p^2/(6 sqrt 2) (Eq. transparency)."""
import numpy as np
from common import plt, OUT, OI

Wo = np.logspace(-1.3, 3.1, 400)
dv = np.sqrt(2)/Wo
fig, ax = plt.subplots(figsize=(4.4, 2.9))
ax.loglog(Wo, dv, color=OI[0], lw=1.6, label=r'penetration depth $\delta_v/b=\sqrt{2}/\mathrm{Wo}$')
ax.axhline(1.0, color='0.45', lw=1.0, ls='--')
ax.text(0.06, 1.15, r'gap $\varepsilon b$ ($\varepsilon=1$)', color='0.35', fontsize=7.5)
cols = {10: OI[3], 20: OI[2], 50: OI[1]}
for ap, c in cols.items():
    ax.axhline(1/ap, color=c, lw=0.9, ls='-.')
    ax.text(0.06, 1.15/ap, rf'Darcy length $1/\alpha_p$, $\alpha_p={ap}$', color=c, fontsize=7)
    wd = ap**2/(6*np.sqrt(2))
    ax.plot(wd, np.sqrt(2)/wd, 'v', mfc='none', mec=c, ms=6)
ax.plot(2.92, np.sqrt(2)/2.92, 'o', color=OI[0], ms=4.5, ls='none', label=r'$\mathrm{Wo}_c$, rigid wall, normal')
ax.plot(0.955, np.sqrt(2)/0.955, 's', color=OI[0], ms=4.5, ls='none', label=r'$\mathrm{Wo}_c$, rigid wall, parallel')
ax.plot([], [], 'v', mfc='none', mec='0.3', ms=6, ls='none', label=r'$\mathrm{Wo}_c^{\downarrow}=\alpha_p^2/(6\sqrt{2})$')
ax.axvspan(Wo[0], np.sqrt(2), color=OI[6], alpha=0.12, lw=0)
ax.text(0.07, 0.0016, 'vorticity reaches\nthe wall', fontsize=7, color='#1F5F8B')
ax.set_xlabel(r'$\mathrm{Wo}$'); ax.set_ylabel('length / $b$')
ax.set_xlim(Wo[0], Wo[-1]); ax.set_ylim(8e-4, 30)
ax.legend(loc='upper right', fontsize=7)
fig.savefig(OUT / 'fig_lengthscales.pdf'); fig.savefig(OUT / 'fig_lengthscales.png', dpi=200)
