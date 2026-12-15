"""Compare the image solver with Faltas et al. (2021), Table 2 (sigma=0.1, beta*=5), drag normalised by 6 pi * 7/8."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'code'))
from images import Floor
from solver import resistance

T2 = {  # eta: alpha: [delta=0.2, 0.4, 0.6, 0.8]
    0.5: {0.001: [1.131596, 1.290499, 1.473945, 1.678100], 1: [1.218049, 1.484103, 1.815332, 2.236976],
          10: [1.238774, 1.596395, 2.173744, 3.337909], 100: [1.240275, 1.607168, 2.223571, 3.625131]},
    0.9: {1: [1.182736, 1.329485, 1.447664, 1.543305], 10: [1.235465, 1.574184, 2.081189, 2.936344]},
}
N = int(sys.argv[1]) if len(sys.argv) > 1 else 14
for eta, rows in T2.items():
    for alpha, ref in rows.items():
        out = []
        for d, r in zip([0.2, 0.4, 0.6, 0.8], ref):
            Fz = resistance(Floor.faltas2021(eta, alpha, 0.1), 1 / d, N, 0, slip=0.2, U=(0, 0, 1))[1]
            W = -Fz / (6 * np.pi * 7 / 8)
            out.append(f"d={d}: {W:.6f} ref {r:.6f} rel {W / r - 1:+.1e}")
        print(f"eta={eta} alpha={alpha}: " + " | ".join(out), flush=True)
