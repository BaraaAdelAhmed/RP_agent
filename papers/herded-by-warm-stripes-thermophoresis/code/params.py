"""Parameter grids and default values shared by the result scripts (Table 2 of the paper)."""
import numpy as np

KN_DEFAULT = 0.03                     # Kn = l/a; a = 2.3 um in air at 1 atm
KN_SET = (0.01, 0.03, 0.1)
KAPPA_SET = (0.5, 2.0, 5.7, 53.0)    # parametric family: low-conductivity agglomerate, kappa = 2, PSL/oil, silica
KAPPA_HIGH = 1000.0                  # alumina/metal: F < 0, used in the trap tables and the deposition map
KA_SET = (0.05, 0.2, 0.5, 1.0)
BETA_DEFAULT = 1.0
CH_DEFAULT = 3.0

# heights: H - 1 log-spaced from 0.03 to 80, with the heights used in single-H figures added
H_GRID = np.unique(np.round(np.concatenate([1.0 + np.logspace(np.log10(0.03), np.log10(80.0), 110),
                                            [1.25, 1.5, 2.0, 3.0]]), 10))
H_KNSWEEP = (1.5, 3.0)                # heights of the Kn sweep (P8)
KN_SWEEP = np.round(np.logspace(np.log10(0.005), np.log10(0.14), 60), 10)

# trap tables (Figs. P5-P7, T1, D1, S1)
KA_DESIGN = float(np.round(2 * np.pi * 2.5 / 100.0, 10))     # silica, a = 2.5 um, heater period 100 um
KA_TRAP = np.unique(np.round(np.concatenate([np.logspace(np.log10(0.02), 0.0, 17), [KA_DESIGN]]), 10))
TRAP_CASES = [(0.5, 0.03), (2.0, 0.03), (5.7, 0.03), (53.0, 0.03), (1000.0, 0.03),
              (53.0, 0.01), (53.0, 0.1), (5.7, 0.01), (5.7, 0.1)]
