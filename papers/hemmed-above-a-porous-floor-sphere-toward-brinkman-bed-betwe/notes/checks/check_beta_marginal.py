"""C3: is U* at the marginal stress-jump coefficient beta = -sqrt(gamma) = -1 converged?
Bed-only problem (no walls), defaults otherwise, delta = 0.05, 0.2, 1:
 (i) production quadrature vs refined quadrature (32 nodes per panel, panels 3x narrower, longer tail);
 (ii) continuity: beta = -0.9, -0.99, -0.999, -1."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'code'))
import images, sphere
from images import Floor
from solver import Thermophoresis, brock
U0 = brock(10.0, 1.17, 0.1, 0.05)
orig = images.nodes
def refined(s_min, n_pow, rho_max=1.0, panel_osc=1.5, per_panel=16, tail=36.0):
    return orig(s_min, n_pow, rho_max, panel_osc/3, 32, tail + 30)
def U(beta, delta, fine=False):
    images.nodes = sphere.nodes = refined if fine else orig
    fl = Floor('brinkman', gam=1.0, ad=100.0, S=beta*10.0)
    s = Thermophoresis(fl, 1 + delta, 2.0, 10.0, Ct=0.1, Cm=0.05, Cs=1.17, Cb=1.17, N=12, mmax=1)
    return -s.solve(('Uz',))['Uz']/U0
if __name__ == '__main__' and len(sys.argv) > 1:          # one quadrature per process (images.Cache memoises)
    fine = sys.argv[1] == 'fine'
    print(' '.join(f"{U(-1.0, d, fine):.8f}" for d in (0.05, 0.2, 1.0)))
    sys.exit()
import subprocess
a = [float(v) for v in subprocess.run([sys.executable, __file__, 'prod'], capture_output=True, text=True).stdout.split()]
b = [float(v) for v in subprocess.run([sys.executable, __file__, 'fine'], capture_output=True, text=True).stdout.split()]
for d, x, y in zip((0.05, 0.2, 1.0), a, b):
    print(f"delta={d}: beta=-1 production {x:.6f}  refined {y:.6f}  rel.diff {abs(x-y)/abs(y):.1e}", flush=True)
for d in (0.05, 0.2):
    print(f"delta={d}: " + "  ".join(f"beta={bb}: {U(bb, d):.5f}" for bb in (-0.9, -0.99, -0.999, -1.0)), flush=True)
