"""Record computed numbers so the paper quotes them through LaTeX macros (standard library only).

In a project script (run it with `python3 scripts/rp.py run <slug> <script>` so this import works):

    from rp_agent.numbers import record
    record("WocLow", w_low, fmt="{:.3f}", desc="lower added-mass crossover, alpha_p=10, eps=1")

`rp.py numbers <slug>` then writes \\newcommand{\\valWocLow}{0.116} into a marked block in main.tex; the text writes
$\\Wo_c=\\valWocLow$ instead of typing 0.116, so the abstract, results, tables and conclusion can never disagree
with the computation. Names: letters only (LaTeX macro names cannot contain digits), e.g. "DragRatioRigidTen".
"""

from __future__ import annotations

import inspect
import json
import os
import re
import time
from pathlib import Path


def project_root() -> Path:
    env = os.environ.get("RP_PROJECT")
    if env:
        return Path(env)
    here = Path.cwd().resolve()
    for d in [here, *here.parents]:
        if (d / ".session").is_dir():
            return d
    raise RuntimeError("Cannot find the paper project. Run the script with `python3 scripts/rp.py run <slug> <script>`.")


def numbers_file(root: Path | None = None) -> Path:
    return (root or project_root()) / "results" / "numbers.json"


def load(root: Path | None = None) -> dict:
    f = numbers_file(root)
    return json.loads(f.read_text()) if f.exists() else {}


def format_value(value: float, fmt: str) -> str:
    """Format for LaTeX: scientific notation becomes m\\times10^{e} inside \\ensuremath."""
    text = fmt.format(value)
    m = re.fullmatch(r"(-?[0-9.]+)[eE]([+-]?)0*([0-9]+)", text)
    if m and float(m.group(1)) == 0.0:
        text = "0"   # an exact zero in scientific format prints as 0, not 0x10^0
    elif m:
        mant, sign, exp = m.groups()
        exp = ("-" if sign == "-" else "") + exp
        text = (r"\ensuremath{10^{%s}}" % exp) if mant in ("1", "1.0") else (r"\ensuremath{%s\times10^{%s}}" % (mant, exp))
    elif text.startswith("-"):
        text = r"\ensuremath{-" + text[1:] + "}"
    return text


def record(name: str, value: float, fmt: str = "{:.3g}", desc: str = "", unit: str = "") -> str:
    """Store a computed number under `name`; returns its formatted text."""
    if not re.fullmatch(r"[A-Za-z]+", name):
        raise ValueError(f"Number name '{name}' must contain letters only (it becomes the macro \\val{name}).")
    value = float(value)
    root = project_root()
    caller = Path(inspect.stack()[1].filename).resolve()
    try:
        source = str(caller.relative_to(root))
    except ValueError:
        source = str(caller)
    data = load(root)
    data[name] = {"value": value, "fmt": fmt, "text": format_value(value, fmt), "desc": desc, "unit": unit,
                  "source": source, "recorded_at": time.time()}
    f = numbers_file(root)
    f.parent.mkdir(parents=True, exist_ok=True)
    tmp = f.with_suffix(".tmp")
    tmp.write_text(json.dumps(dict(sorted(data.items())), indent=1))
    tmp.replace(f)
    return data[name]["text"]


def close(a: float, b: float, rtol: float = 1e-6, atol: float = 0.0, what: str = "") -> None:
    """Assertion helper for solver tests: fails with a readable message."""
    if not abs(a - b) <= atol + rtol * abs(b):
        rel = abs(a - b) / abs(b) if b else float("inf")
        raise AssertionError(f"{what + ': ' if what else ''}got {a!r}, expected {b!r} (relative error {rel:.2e}, "
                             f"rtol {rtol:g})")
