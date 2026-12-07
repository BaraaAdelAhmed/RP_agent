"""Parametric figure data (Figs. 4-9 and the regime map), computed with the collocation solver.

Writes figures/data/<figure>__<panel>.csv. Curves: at least 200 points, log spacing on log axes.
"""
import os; [os.environ.setdefault(v, "1") for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]  # noqa: E702
import numpy as np

from common import CHIS, DEFAULT, HOOK, ALPHA_MAX, RESULTS, U, write_csv

CHI_LAB = {c: f"chi={c:g}" for c in CHIS}


def family(x, curves, fn):
    return {lab: np.array([fn(xi, v) for xi in x]) for lab, v in curves.items()}


def fig04():
    """U* vs alpha for the insulating, creep-only particle (shape invariance broken) and the ratio to the sphere."""
    a = np.logspace(-2, np.log10(ALPHA_MAX), 220)
    cols = family(a, {CHI_LAB[c]: c for c in CHIS}, lambda al, c: U(c, al, **HOOK))
    write_csv("fig04", "a", a, cols, xscale="log", xname="alpha")
    sph = cols[CHI_LAB[1.0]]
    write_csv("fig04", "b", a, {k: v / sph for k, v in cols.items()}, xscale="log", xname="alpha")


def fig05():
    """U* vs chi for several alpha (default surface parameters) and the ratio to the sphere."""
    x = np.linspace(0.6, 1.6, 201)
    alphas = (0.0, 0.5, 2.0, 5.0, 20.0)
    cols = family(x, {f"alpha={a:g}": a for a in alphas}, lambda c, al: U(c, al))
    write_csv("fig05", "a", x, cols, xname="chi")
    ratio = {k: v / U(1.0, float(k.split("=")[1])) for k, v in cols.items()}
    write_csv("fig05", "b", x, ratio, xname="chi")


def fig06():
    """U* vs k* for several chi at alpha = 2."""
    x = np.logspace(-2, 3, 220)
    for panel, al in (("a", 0.5), ("b", 5.0)):
        cols = family(x, {CHI_LAB[c]: c for c in CHIS}, lambda kk, c: U(c, al, k=kk))
        write_csv("fig06", panel, x, cols, xscale="log", xname="kstar")


def fig07():
    """U* vs Ct* for several alpha; (a) prolate chi = 0.6, (b) oblate chi = 1.6."""
    x = np.linspace(0, 0.5, 201)
    alphas = (0.0, 1.0, 5.0, 20.0)
    for panel, chi in (("a", 0.6), ("b", 1.6)):
        cols = family(x, {f"alpha={a:g}": a for a in alphas}, lambda ct, al: U(chi, al, Ct=ct))
        write_csv("fig07", panel, x, cols, xname="Ctstar")


def fig08():
    """U* vs Cm* for several chi; (a) alpha = 0.5, (b) alpha = 5."""
    x = np.linspace(0, 0.5, 201)
    for panel, al in (("a", 0.5), ("b", 5.0)):
        cols = family(x, {CHI_LAB[c]: c for c in CHIS}, lambda cm, c: U(c, al, Cm=cm))
        write_csv("fig08", panel, x, cols, xname="Cmstar")


def fig09():
    """U* vs Ch* for several alpha; (a) k* = 0.1, (b) k* = 10; oblate chi = 1.6."""
    x = np.linspace(0, 0.3, 201)
    alphas = (0.0, 1.0, 5.0, 20.0)
    for panel, kk in (("a", 0.1), ("b", 10.0)):
        cols = family(x, {f"alpha={a:g}": a for a in alphas}, lambda ch, al: U(1.6, al, k=kk, Ch=ch))
        write_csv("fig09", panel, x, cols, xname="Chstar")


def regime():
    """Shape effect 100 (U*(chi)/U*(1) - 1) on a grid of (alpha, chi), default and insulating creep-only cases."""
    a = np.logspace(-2, np.log10(ALPHA_MAX), 61)
    c = np.linspace(0.6, 1.6, 41)
    for tag, par in (("default", DEFAULT), ("hook", HOOK)):
        p = {kk: v for kk, v in par.items()}
        sph = np.array([U(1.0, al, **p) for al in a])
        G = np.array([[U(ci, al, **p) for al in a] for ci in c])
        np.savez(RESULTS / f"regime_{tag}.npz", alpha=a, chi=c, U=G, Usph=sph)


def _run(name):
    globals()[name]()
    return name


if __name__ == "__main__":
    import sys
    from multiprocessing import Pool
    jobs = sys.argv[1:] or ["regime", "fig04", "fig05", "fig06", "fig07", "fig08", "fig09"]
    with Pool(min(2, len(jobs))) as pool:
        for done in pool.imap_unordered(_run, jobs):
            print("done", done, flush=True)
