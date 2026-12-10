"""Convergence of the five coefficients with the number of rings per hemisphere (Table: convergence) and the accuracy
figures quoted in the text. Writes results/convergence.npz and records numbers."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import pathlib, sys
import numpy as np
from multiprocessing import Pool

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mfs import resistance
from sweep import prod_kw
from rp_agent.numbers import record

CASES = [  # (alpha, lam, beta_s, beta)
    (1.0, 1.0, 0.0, np.inf),
    (2.0, 2.0, 0.5, np.inf),
    (2.0, 5.0, 0.0, np.inf),
    (10.0, 1.0, 0.0, np.inf),
    (2.0, 2.0, 0.0, 1.0),
    (10.0, 5.0, 0.0, 1.0),
]
NRS = [12, 16, 20, 24]
NAMES = ['Knt', 'Knr', 'Kpt', 'Kpr', 'Kc', 'Kc2']


def job(arg):
    (al, lam, bs, b), Nr = arg
    kw = prod_kw(al, Nr=Nr)
    o = resistance(beta=b, lamP=lam, alphaP=al, beta_s=bs, **kw)
    return [o[n] for n in NAMES]


def main():
    args = [(c, Nr) for c in CASES for Nr in NRS]
    with Pool(os.cpu_count()) as P:
        vals = np.array(P.map(job, args, chunksize=1)).reshape(len(CASES), len(NRS), len(NAMES))
    out = HERE.parent / "results"
    out.mkdir(exist_ok=True)
    np.savez(out / "convergence.npz", cases=np.array(CASES), nrs=NRS, names=NAMES, vals=vals)
    letters = "ABCDEF"
    # Table entries: every case, every Nr, coefficients normalised as in the text.
    norm = {'Knt': 6 * np.pi, 'Knr': 8 * np.pi, 'Kpt': 6 * np.pi, 'Kpr': 8 * np.pi, 'Kc': 6 * np.pi, 'Kc2': 6 * np.pi}
    tag = {'Knt': 'fn', 'Knr': 'gn', 'Kpt': 'fp', 'Kpr': 'gp', 'Kc': 'c', 'Kc2': 'cc'}
    words = ['Twelve', 'Sixteen', 'Twenty', 'Twentyfour']
    for i in range(len(CASES)):
        for j, w in enumerate(words):
            for k, n in enumerate(NAMES):
                record(f"Conv{letters[i]}{w}{tag[n]}", vals[i, j, k] / norm[n], fmt="{:.5f}",
                       desc=f"convergence case {letters[i]} {CASES[i]}, Nr={NRS[j]}, {n}/norm")
    # Error of the production discretisation (Nr = 12 for alpha <= 3, 16 above) against Nr = 24.
    errs = []
    for i, (al, lam, bs, b) in enumerate(CASES):
        jp = NRS.index(12 if al <= 3 else 16)
        for k, n in enumerate(NAMES[:4]):
            errs.append(abs(vals[i, jp, k] / vals[i, -1, k] - 1))
    record("ConvMaxErr", 100 * max(errs), fmt="{:.2f}", desc="max relative difference (%) production vs Nr=24")
    # Reciprocity defect at Nr = 24, relative to the parallel translation coefficient
    rec = [abs(vals[i, -1, 4] - vals[i, -1, 5]) / vals[i, -1, 2] for i in range(len(CASES))]
    record("ConvRecip", 100 * max(rec), fmt="{:.2f}", desc="max |Kc - Kc2| / Kpt (%) at Nr=24")
    print(vals)


if __name__ == "__main__":
    main()
