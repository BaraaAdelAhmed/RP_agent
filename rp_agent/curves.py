"""Checks on the data behind each figure (standard library only).

Convention: every figure script also saves the plotted data of each panel as
    figure_src/data/<figure-file-stem>__<panel>.csv   e.g. figure_src/data/fig3_spectra__a.csv
(figures/data/ is read too, for older projects)
First line optionally: "# xscale=log yscale=linear xlabel=Wo ylabel=gamma_int"
Header row: the x column name, then one column per curve, named by its legend label (e.g. "alpha_p=5").
Rows: numbers; empty cells allowed when a curve is undefined there.

From these files `rp.py curves` reports, per panel: curves that print on top of each other (parameter values too
close to tell apart), curves with too few points, and every behaviour change (extrema, sign changes, crossings between
curves, inflection points) with its location, for the 2nd-draft behaviour-change review.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path


def _read(path: Path) -> tuple[dict, str, list[str], list[float], dict[str, list[float | None]]]:
    meta: dict = {}
    rows: list[list[str]] = []
    with path.open(newline="") as f:
        for line in f:
            if line.startswith("#"):
                for tok in line[1:].split():
                    if "=" in tok:
                        k, v = tok.split("=", 1)
                        meta[k.strip()] = v.strip()
                continue
            rows.append(next(csv.reader([line])))
    header, data = rows[0], rows[1:]
    xs, cols = [], {h: [] for h in header[1:]}
    for r in data:
        if not r or not r[0].strip():
            continue
        xs.append(float(r[0]))
        for h, v in zip(header[1:], r[1:] + [""] * (len(header) - len(r))):
            try:
                cols[h].append(float(v) if v.strip() else None)
            except ValueError:
                cols[h].append(None)
    return meta, header[0], header[1:], xs, cols


def _tr(v: float | None, log: bool) -> float | None:
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return None
    if log:
        return math.log10(v) if v > 0 else None
    return v


def _interp_x(x0: float, x1: float, y0: float, y1: float, xlog: bool) -> float:
    t = y0 / (y0 - y1) if y0 != y1 else 0.5
    if xlog and x0 > 0 and x1 > 0:
        return 10 ** (math.log10(x0) + t * (math.log10(x1) - math.log10(x0)))
    return x0 + t * (x1 - x0)


def analyse(path: Path, sep_tol: float = 0.03, min_points: int = 200) -> dict:
    meta, xname, names, xs, cols = _read(path)
    xlog = meta.get("xscale") == "log"
    ylog = meta.get("yscale") == "log"
    plotted = {n: [_tr(v, ylog) for v in cols[n]] for n in names}
    allv = [v for n in names for v in plotted[n] if v is not None]
    span = (max(allv) - min(allv)) if allv else 0.0
    out = {"file": path.name, "x": xname, "curves": names, "warnings": [], "changes": []}
    if not allv or span == 0:
        out["warnings"].append("no plottable data")
        return out

    for n in names:
        npts = sum(v is not None for v in cols[n])
        if npts < min_points:
            out["warnings"].append(f"'{n}': only {npts} points (use ≥{min_points}, refined near features)")

    # Curves printed on top of each other.
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            diffs = [abs(p - q) for p, q in zip(plotted[a], plotted[b]) if p is not None and q is not None]
            if not diffs:
                continue
            mx, mean = max(diffs) / span, sum(diffs) / len(diffs) / span
            if mx < sep_tol:
                out["warnings"].append(f"'{a}' and '{b}' are indistinguishable (max separation {100*mx:.1f}% of the "
                                       f"axis range): choose parameter values further apart")
            elif mean < sep_tol:
                out["warnings"].append(f"'{a}' and '{b}' overlap over most of the range (mean separation "
                                       f"{100*mean:.1f}%): consider values further apart or an inset/zoom")

    # Behaviour changes along each curve.
    for n in names:
        ys = cols[n]
        pts = [(x, y) for x, y in zip(xs, ys) if y is not None]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if y0 == 0 or (y0 > 0) != (y1 > 0):
                out["changes"].append(f"'{n}': sign change near {xname}={_interp_x(x0, x1, y0, y1, xlog):.4g}")
        d = [(pts[k + 1][1] - pts[k][1]) for k in range(len(pts) - 1)]
        for k in range(len(d) - 1):
            if d[k] != 0 and d[k + 1] != 0 and (d[k] > 0) != (d[k + 1] > 0):
                kind = "maximum" if d[k] > 0 else "minimum"
                out["changes"].append(f"'{n}': local {kind} near {xname}={pts[k + 1][0]:.4g} "
                                      f"(value {pts[k + 1][1]:.4g})")
        # Inflections in plot coordinates, ignoring noise-level curvature.
        P = [(_tr(x, xlog), _tr(y, ylog)) for x, y in pts]
        P = [(x, y) for x, y in P if x is not None and y is not None]
        if len(P) > 5:
            dd = []
            for k in range(1, len(P) - 1):
                (xa, ya), (xb, yb), (xc, yc) = P[k - 1], P[k], P[k + 1]
                if xc != xb and xb != xa:
                    dd.append((xb, ((yc - yb) / (xc - xb) - (yb - ya) / (xb - xa)) / ((xc - xa) / 2)))
            big = max((abs(v) for _, v in dd), default=0)
            sig = [(x, v) for x, v in dd if abs(v) > 0.05 * big]
            for (xa, va), (xb, vb) in zip(sig, sig[1:]):
                if (va > 0) != (vb > 0):
                    xi = 10 ** ((xa + xb) / 2) if xlog else (xa + xb) / 2
                    out["changes"].append(f"'{n}': inflection (curvature changes sign on the plotted axes) near {xname}={xi:.4g}")

    # Crossings between curves.
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            prev = None
            for x, p, q in zip(xs, cols[a], cols[b]):
                if p is None or q is None:
                    prev = None
                    continue
                cur = (x, p - q)
                if prev and prev[1] != 0 and (prev[1] > 0) != (cur[1] > 0):
                    out["changes"].append(f"'{a}' crosses '{b}' near {xname}="
                                          f"{_interp_x(prev[0], cur[0], prev[1], cur[1], xlog):.4g}")
                prev = cur
    return out
