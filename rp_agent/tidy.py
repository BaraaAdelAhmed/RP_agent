"""Make a paper's LaTeX source submission-ready (standard library only; pdfinfo from poppler for figure sizes).

Steps (each can be reported in a dry run):
  1. inline tables: \\input{figures/table_x} (any \\input of a table file) replaced by the file's content; file removed
  2. figures/ keeps only the figure files the paper uses; everything else (scripts, data, logs, unused images) moves
     to figure_src/; moved scripts save the paper's figures into ../figures; pipeline.txt is updated
  3. dead code removed: comment lines and trailing comments, unused macros, unused theorem/cref definitions, unused
     packages from a known list (the \\finding blue-note switch and number macros are kept)
  4. hard-wrapped lines joined: one line per paragraph, one line per equation row
  5. float placement: [t]-style options replaced by [!htbp] ([!tp] for full-width floats); [H] is kept
  6. margins (one-column standard classes) and figure widths: width = natural width / available width, rounded to 0.05
  7. gather/gathered become align/aligned, with every row aligned at its first relation; align rows without & aligned
  8. every equation in the appendices numbered
"""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

PT_PER_IN, PT_PER_CM = 72.27, 28.4528
PAPER_WIDTH_PT = {"a4paper": 597.5, "letterpaper": 614.25}
STD_CLASSES = {"article", "report", "book", "amsart", "scrartcl", "scrreprt"}
FIGURE_SUFFIXES = {".pdf", ".png", ".jpg", ".jpeg", ".eps"}
STRUCTURAL = re.compile(r"\s*(\\(begin|end|item|section|subsection|subsubsection|paragraph|chapter|caption|centering|"
                        r"includegraphics|hline|toprule|midrule|bottomrule|cmidrule|label|input|include|bibliography"
                        r"|bibliographystyle|maketitle|appendix|noindent|vspace|hspace|newpage|clearpage|title|author|"
                        r"affiliation|date|keywords|usepackage|newcommand|renewcommand|documentclass|def|let|setlength|"
                        r"tableofcontents|par\b|medskip|bigskip|smallskip)|\$\$|\\\[|\\\]|&|%)")
VERBATIM_ENVS = ("verbatim", "lstlisting", "minted", "comment", "tikzpicture")
RELATION = re.compile(r"(?<!\\)(:=|=|<|>|\\(?:leq?|geq?|approx|sim|simeq|equiv|propto|to|ll|gg|neq|ne)(?![A-Za-z]))")
KNOWN_PACKAGES = {
    "algorithm": r"\\begin\{algorithm\}", "algpseudocode": r"\\begin\{algorithmic\}",
    "algorithmic": r"\\begin\{algorithmic\}", "multirow": r"\\multirow", "booktabs": r"\\(?:toprule|midrule|bottomrule|cmidrule)",
    "tikz": r"\\begin\{tikzpicture\}|\\tikz\b", "subcaption": r"\\begin\{subfigure\}|\\subcaption",
    "longtable": r"\\begin\{longtable\}", "soul": r"\\(?:hl|st|ul|so)\{", "lineno": r"\\(?:linenumbers|linelabel)",
    "todonotes": r"\\todo", "enumitem": r"\\setlist|\\begin\{(?:itemize|enumerate|description)\}\[",
    "array": r"\\newcolumntype|\{[^}]*[mb]\{", "tabularx": r"\\begin\{tabularx\}", "float": r"\[H\]",
    "siunitx": r"\\(?:SI|si|num|qty|unit)\{", "physics": r"\\(?:qty|dv|pdv|abs|norm|bra|ket|vb)\b",
}
KEEP_MACROS = {"finding", "TODO", "ifshowfindings", "showfindingstrue", "showfindingsfalse"}


# ------------------------------------------------------------------ helpers

def _strip_comment(line: str) -> str:
    """Remove a trailing comment. When % directly follows text (no space before it) the author used it to suppress
    the line-end space, so a bare % is kept; a bare % at line end is left alone."""
    m = re.search(r"(?<!\\)%", line)
    if not m:
        return line
    code, after = line[:m.start()], line[m.end():]
    if not after.strip():
        return line
    if code and not code[-1].isspace():
        return code + "%"
    return code.rstrip()


def _body_and_preamble(text: str) -> tuple[str, str, str]:
    i = text.find("\\begin{document}")
    if i < 0:
        return "", text, ""
    return text[:i], text[i:], ""


def tex_files(root: Path) -> list[Path]:
    """main.tex and every .tex it inputs (recursively), excluding numbers.tex."""
    out, todo = [], [root / "main.tex"]
    while todo:
        f = todo.pop(0)
        if not f.exists() or f in out:
            continue
        out.append(f)
        for inc in re.findall(r"(?<!%)\\(?:input|include)\{([^}]+)\}", f.read_text(errors="replace")):
            g = root / (inc if inc.endswith(".tex") else inc + ".tex")
            if g.name != "numbers.tex":
                todo.append(g)
    return out


def graphics_dirs(root: Path) -> list[Path]:
    main = (root / "main.tex").read_text(errors="replace") if (root / "main.tex").exists() else ""
    gp = re.search(r"\\graphicspath\{(.*)\}", main)
    dirs = [root] + [root / d for d in re.findall(r"\{([^{}]*)\}", gp.group(1) if gp else "")]
    return dirs


def find_figure(root: Path, name: str) -> Path | None:
    for d in graphics_dirs(root):
        for ext in ("", ".pdf", ".png", ".jpg", ".jpeg", ".eps"):
            c = d / (name + ext)
            if c.is_file():
                return c
    return None


def referenced_figures(root: Path, files: list[Path]) -> set[Path]:
    refs = set()
    for f in files:
        if not f.exists():
            continue
        for g in re.findall(r"\\includegraphics\*?(?:\[[^\]]*\])?\{([^}]+)\}", f.read_text(errors="replace")):
            c = find_figure(root, g)
            if c:
                refs.add(c.resolve())
    return refs


# ------------------------------------------------------------------ 1. inline tables

def inline_tables(root: Path, write: bool) -> list[str]:
    log = []
    for f in tex_files(root):
        if not f.exists():
            continue  # a table file already inlined and removed
        text = f.read_text(errors="replace")
        def sub(m):
            inc = m.group(1)
            target = root / (inc if inc.endswith(".tex") else inc + ".tex")
            is_table = target.name.startswith(("table", "tab_", "tab-")) or "figures" in Path(inc).parts \
                or "tables" in Path(inc).parts or re.search(r"\\begin\{tabular", target.read_text(errors="replace")
                                                           if target.exists() else "")
            if not target.exists() or not is_table or target.parent == root / "sections":
                return m.group(0)
            body = "\n".join(l for l in target.read_text(errors="replace").splitlines()
                             if not l.lstrip().startswith("%")).strip("\n")
            log.append(f"inlined {inc} into {f.relative_to(root)} and removed {target.relative_to(root)}")
            if write:
                target.unlink()
            return body
        new = re.sub(r"(?m)^[ \t]*\\input\{([^}]+)\}[ \t]*$", sub, text)
        if new != text and write:
            f.write_text(new)
    return log


# ------------------------------------------------------------------ 2. figures/ holds only used figures

def clean_figures_dir(root: Path, write: bool) -> list[str]:
    figs = root / "figures"
    if not figs.is_dir():
        return []
    used = referenced_figures(root, tex_files(root))
    dest = root / "figure_src"
    log, moved_scripts = [], []
    for f in sorted(figs.rglob("*")):
        if not f.is_file() or f.resolve() in used:
            continue
        rel = f.relative_to(figs)
        log.append(f"moved figures/{rel} -> figure_src/{rel}")
        if write:
            (dest / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(f), str(dest / rel))
        if f.suffix == ".py":
            moved_scripts.append(dest / rel)
    if write:
        for d in sorted(figs.rglob("*"), reverse=True):
            if d.is_dir() and not any(d.iterdir()):
                d.rmdir()
    used_names = {u.name for u in used}
    for s in moved_scripts:
        if not write:
            break
        src = s.read_text(errors="replace")
        n_before = src
        # savefig(<anything> / "fig.pdf") or savefig("fig.pdf") for figures the paper uses -> ../figures
        def fix(m):
            name = m.group("name")
            return f"savefig(FIGURES_DIR / {m.group('q')}{name}{m.group('q')}" if name in used_names else m.group(0)
        src = re.sub(r"savefig\(\s*(?:[A-Za-z_][\w.]*\s*/\s*)?(?P<q>['\"])(?P<name>[^'\"/]+)(?P=q)", fix, src)
        if src != n_before:
            header = ("# rp-toolkit: this script lives in figure_src/; the paper's figures are written to ../figures.\n"
                      "FIGURES_DIR = __import__('pathlib').Path(__file__).resolve().parent.parent / 'figures'\n")
            lines = src.splitlines(keepends=True)
            k = 0
            while k < len(lines) and (lines[k].startswith("#!") or lines[k].startswith("# -*-") or
                                      lines[k].startswith("from __future__")):
                k += 1
            src = "".join(lines[:k]) + header + "".join(lines[k:])
            s.write_text(src)
            log.append(f"figure_src/{s.relative_to(dest)}: figures now saved to ../figures")
        if re.search(r"open\([^)]*table[^)]*\.tex", src):
            log.append(f"NOTE figure_src/{s.relative_to(dest)} writes a table_*.tex that is now inlined in the paper: "
                       "rerunning it no longer updates the paper; record its numbers with rp_agent.numbers instead")
    pipe = root / "pipeline.txt"
    if pipe.exists():
        t = pipe.read_text()
        t2 = re.sub(r"(?m)^(\s*)figures/(\S+\.py)", lambda m: m.group(1) + "figure_src/" + m.group(2)
                    if not (root / "figures" / m.group(2)).exists() else m.group(0), t)
        if t2 != t:
            log.append("pipeline.txt: script paths updated to figure_src/")
            if write:
                pipe.write_text(t2)
    for py in [p for p in root.rglob("*.py") if "figure_src" not in p.parts and "versions" not in p.parts]:
        if re.search(r"figures/(?:data|table|[\w-]+\.(?:py|txt|npz|json|csv))", py.read_text(errors="replace")):
            log.append(f"CHECK {py.relative_to(root)} refers to a file that moved out of figures/ (now figure_src/)")
    return log


# ------------------------------------------------------------------ 3. dead code

def remove_dead_code(root: Path, write: bool) -> list[str]:
    files = tex_files(root)
    texts = {f: f.read_text(errors="replace") for f in files}
    log = []
    # comments
    for f, t in texts.items():
        out, n = [], 0
        in_verb = False
        in_numbers = False
        for line in t.splitlines():
            if "rp-numbers:start" in line:
                in_numbers = True
            if in_numbers:  # the generated number block is kept as it is
                out.append(line)
                in_numbers = "rp-numbers:end" not in line
                continue
            if re.search(r"\\begin\{(" + "|".join(VERBATIM_ENVS) + r")\}", line):
                in_verb = True
            if in_verb:
                out.append(line)
                if re.search(r"\\end\{(" + "|".join(VERBATIM_ENVS) + r")\}", line):
                    in_verb = False
                continue
            if line.lstrip().startswith("%"):
                n += 1
                continue
            new = _strip_comment(line)
            if new != line:
                n += 1
            out.append(new)
        texts[f] = re.sub(r"\n{3,}", "\n\n", "\n".join(out) + "\n")
        if n:
            log.append(f"{f.relative_to(root)}: {n} comment line(s) removed")
    every = "\n".join(texts.values())
    main = root / "main.tex"
    pre, body, _ = _body_and_preamble(texts[main])
    # unused macros (defined in the preamble, used nowhere else)
    for m in re.finditer(r"(?m)^\\(?:newcommand|providecommand|DeclareMathOperator)\*?\{?\\([A-Za-z]+)\}?.*$",
                         pre):
        name = m.group(1)
        if name in KEEP_MACROS or name.startswith("val"):
            continue
        uses = len(re.findall(r"\\" + name + r"(?![A-Za-z])", every))
        if uses <= 1:
            pre = pre.replace(m.group(0) + "\n", "", 1)
            log.append(f"main.tex: unused macro \\{name} removed")
    # unused theorem environments and their cref names
    for m in re.finditer(r"(?m)^\\newtheorem\*?\{(\w+)\}.*$", pre):
        env = m.group(1)
        if not re.search(r"\\begin\{" + env + r"\}", every):
            pre = pre.replace(m.group(0) + "\n", "", 1)
            pre = re.sub(r"(?m)^\\[cC]refname\{" + env + r"\}.*\n", "", pre)
            log.append(f"main.tex: unused theorem environment '{env}' removed")
    if not re.search(r"\\newtheorem", pre):
        pre = re.sub(r"(?m)^\\theoremstyle\{\w+\}\s*\n", "", pre)
    for m in re.finditer(r"(?m)^\\newcounter\{(\w+)\}.*$", pre):
        if len(re.findall(r"\b" + m.group(1) + r"\b", every)) <= 1:
            pre = pre.replace(m.group(0) + "\n", "", 1)
            pre = re.sub(r"(?m)^\\[cC]refname\{" + m.group(1) + r"\}.*\n", "", pre)
            log.append(f"main.tex: unused counter '{m.group(1)}' removed")
    # unused packages from the known list
    body_all = body + "\n".join(t for f, t in texts.items() if f != main)
    for m in re.finditer(r"(?m)^\\usepackage(\[[^\]]*\])?\{([^}]+)\}.*$", pre):
        pkgs = [x.strip() for x in m.group(2).split(",")]
        keep = [x for x in pkgs if x not in KNOWN_PACKAGES or re.search(KNOWN_PACKAGES[x], pre.replace(m.group(0), "") + body_all)]
        if len(keep) != len(pkgs):
            for x in set(pkgs) - set(keep):
                log.append(f"main.tex: unused package {x} removed")
            repl = (f"\\usepackage{m.group(1) or ''}{{{','.join(keep)}}}" if keep else "")
            pre = pre.replace(m.group(0) + "\n", repl + ("\n" if keep else ""), 1)
    texts[main] = pre + body
    if write:
        for f, t in texts.items():
            f.write_text(t)
    return log


# ------------------------------------------------------------------ 4. join hard-wrapped lines

def unwrap_text(text: str) -> tuple[str, int]:
    lines = text.split("\n")
    out: list[str] = []
    joined = 0
    in_verb = False
    pre_done = "\\begin{document}" not in text
    for line in lines:
        if not pre_done:
            out.append(line)
            if "\\begin{document}" in line:
                pre_done = True
            continue
        if re.search(r"\\begin\{(" + "|".join(VERBATIM_ENVS) + r")\}", line):
            in_verb = True
        if in_verb:
            out.append(line)
            if re.search(r"\\end\{(" + "|".join(VERBATIM_ENVS) + r")\}", line):
                in_verb = False
            continue
        prev = out[-1] if out else ""
        can_join = (out and prev.strip() and line.strip()
                    and not re.search(r"\\\\(\[[^\]]*\])?\s*$", prev)               # row end
                    and not re.search(r"(?<!\\)%", prev)                            # comment would swallow
                    and not re.match(r"\s*\\(begin|end)\{", prev)                    # keep \begin / \end lines alone
                    and not re.match(r"\s*\\(section|subsection|subsubsection|chapter|paragraph)\*?\{", prev)
                    and not STRUCTURAL.match(line)
                    and not re.match(r"\s*\\(begin|end)\{", line))
        if can_join and re.match(r"\s*\\(caption|item)\b", line):
            can_join = False
        if can_join:
            out[-1] = prev.rstrip() + " " + line.strip()
            joined += 1
        else:
            out.append(line)
    return "\n".join(out), joined


def unwrap(root: Path, write: bool) -> list[str]:
    log = []
    for f in tex_files(root):
        t = f.read_text(errors="replace")
        new, n = unwrap_text(t)
        if n:
            log.append(f"{f.relative_to(root)}: {n} line break(s) inside paragraphs/rows removed")
            if write:
                f.write_text(new)
    return log


# ------------------------------------------------------------------ 5. float placement

def floats(root: Path, write: bool) -> list[str]:
    log = []
    for f in tex_files(root):
        t = f.read_text(errors="replace")
        def sub(m):
            env, star, opt = m.group(1), m.group(2), m.group(3)
            if opt and "H" in opt:
                return m.group(0)
            new = "[!tp]" if star else "[!htbp]"
            return f"\\begin{{{env}{star}}}{new}"
        new = re.sub(r"\\begin\{(figure|table)(\*?)\}(\[[^\]]*\])?", sub, t)
        if new != t:
            n = sum(1 for a, b in zip(re.findall(r"\\begin\{(?:figure|table)\*?\}(?:\[[^\]]*\])?", t),
                                      re.findall(r"\\begin\{(?:figure|table)\*?\}(?:\[[^\]]*\])?", new)) if a != b)
            log.append(f"{f.relative_to(root)}: {n} float placement(s) set to [!htbp] / [!tp]")
            if write:
                f.write_text(new)
    return log


# ------------------------------------------------------------------ 6. margins and figure widths

def _length_pt(s: str) -> float | None:
    m = re.match(r"\s*([\d.]+)\s*(cm|mm|in|pt)", s)
    if not m:
        return None
    v, u = float(m.group(1)), m.group(2)
    return v * {"cm": PT_PER_CM, "mm": PT_PER_CM / 10, "in": PT_PER_IN, "pt": 1.0}[u]


def _pdf_width_pt(path: Path) -> float | None:
    if path.suffix.lower() != ".pdf" or not shutil.which("pdfinfo"):
        return None
    out = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True).stdout
    m = re.search(r"Page size:\s*([\d.]+)\s*x", out)
    return float(m.group(1)) * PT_PER_IN / 72 if m else None


def layout(root: Path, write: bool, margin: str = "2cm") -> list[str]:
    main = root / "main.tex"
    t = main.read_text(errors="replace")
    log = []
    dc = re.search(r"\\documentclass(\[([^\]]*)\])?\{([^}]+)\}", t)
    opts = (dc.group(2) or "") if dc else ""
    cls = dc.group(3) if dc else "article"
    two_col = "twocolumn" in opts or "reprint" in opts or cls == "IEEEtran" or \
        (cls.startswith("revtex") and "preprint" not in opts and "onecolumn" not in opts)
    paper = "a4paper" if "a4paper" in opts or re.search(r"geometry\}?.*a4paper|a4paper.*\{geometry", t) else "letterpaper"
    if cls in STD_CLASSES:
        mpt = _length_pt(margin)
        g = re.search(r"\\usepackage(\[([^\]]*)\])?\{geometry\}", t)
        new_opts = ",".join(([paper] if paper == "a4paper" else []) + [f"margin={margin}"])
        if g:
            t = t.replace(g.group(0), f"\\usepackage[{new_opts}]{{geometry}}", 1)
        else:
            t = t.replace(dc.group(0), dc.group(0) + f"\n\\usepackage[{new_opts}]{{geometry}}", 1)
        log.append(f"main.tex: page margins set to {margin} ({paper})")
        textwidth = PAPER_WIDTH_PT[paper] - 2 * mpt
        colwidth = (textwidth - 10) / 2 if two_col else textwidth
    elif cls.startswith("revtex"):
        textwidth, colwidth = 510.0, 246.0
        if not two_col:
            colwidth = textwidth = 468.0
        log.append(f"main.tex: margins are set by the {cls} journal class and were left unchanged")
    else:
        log.append(f"main.tex: class {cls} sets its own layout; margins left unchanged, figure widths not adjusted")
        if write:
            main.write_text(t)
        return log
    if write:
        main.write_text(t)
    # figure widths
    oversize: list[str] = []
    for f in tex_files(root):
        s = f.read_text(errors="replace")
        changed = 0
        def fig_env(m):
            nonlocal changed
            star = bool(m.group(1))
            body = m.group(2)
            avail = textwidth if (star or not two_col) else colwidth
            def inc(mm):
                nonlocal changed
                opts_, path_ = mm.group(1) or "", mm.group(2)
                w = re.search(r"width\s*=\s*([\d.]*)\s*\\(textwidth|linewidth|columnwidth)", opts_)
                if not w:
                    return mm.group(0)
                fig = find_figure(root, path_)
                nat = _pdf_width_pt(fig) if fig else None
                if not nat:
                    return mm.group(0)
                if nat > avail * 1.15:
                    oversize.append(f"{path_}: made {nat / PT_PER_CM:.1f} cm wide but the space is "
                                    f"{avail / PT_PER_CM:.1f} cm; regenerate it at that width (fonts shrink otherwise)"
                                    + ("" if star or not two_col else " or make it a full-width figure*"))
                r = min(1.0, max(0.3, round(nat / avail / 0.05) * 0.05))
                old = float(w.group(1) or 1)
                new_w = f"width={r:.2f}".rstrip("0").rstrip(".") + "\\linewidth"
                if abs(old - r) < 1e-6 and w.group(2) == "linewidth":
                    return mm.group(0)
                changed += 1
                return mm.group(0).replace(w.group(0), new_w)
            return re.sub(r"\\includegraphics\*?(\[[^\]]*\])?\{([^}]+)\}", inc, m.group(0))
        s2 = re.sub(r"\\begin\{figure(\*?)\}(.*?)\\end\{figure\*?\}", fig_env, s, flags=re.S)
        if changed:
            log.append(f"{f.relative_to(root)}: {changed} figure width(s) set from the figure's natural size")
            if write:
                f.write_text(s2)
    log += ["FIGURE TOO WIDE " + o for o in oversize]
    return log


# ------------------------------------------------------------------ 7. alignment

def _top_level_split(row: str) -> list[tuple[int, str]]:
    """Positions of top-level tokens: '&' and relations, outside braces and nested environments."""
    depth, env, out, i = 0, 0, [], 0
    while i < len(row):
        c = row[i]
        if row.startswith("\\begin{", i) or re.match(r"\\(?:left|[bB]igg?l)(?![A-Za-z])", row[i:]):
            env += 1
        elif row.startswith("\\end{", i) or re.match(r"\\(?:right|[bB]igg?r)(?![A-Za-z])", row[i:]):
            env -= 1
        if c == "\\" and i + 1 < len(row) and row[i + 1] in "{}&":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif depth == 0 and env == 0:
            if c == "&":
                out.append((i, "&"))
            else:
                m = RELATION.match(row, i)
                if m and (m.group(0) != "=" or (i == 0 or row[i - 1] not in "<>!:")):
                    out.append((i, m.group(0)))
                    i += len(m.group(0))
                    continue
        i += 1
    return out


def _split_rows(body: str) -> list[str]:
    """Split at top-level \\\\ only (not inside braces or nested environments such as cases or matrices);
    separators are kept as odd elements."""
    parts, depth, env, start, i = [], 0, 0, 0, 0
    while i < len(body):
        if body.startswith("\\begin{", i):
            env += 1
        elif body.startswith("\\end{", i):
            env -= 1
        c = body[i]
        if c == "\\" and body.startswith("\\\\", i) and depth == 0 and env == 0:
            m = re.match(r"\\\\(?:\[[^\]]*\])?", body[i:])
            parts += [body[start:i], m.group(0)]
            i += len(m.group(0))
            start = i
            continue
        if c == "\\":
            i += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        i += 1
    parts.append(body[start:])
    return parts


def _align_rows(body: str) -> str:
    rows = _split_rows(body)
    for k in range(0, len(rows), 2):
        row = rows[k]
        if not row.strip():
            continue
        toks = _top_level_split(row)
        if any(t == "&" for _, t in toks):
            continue
        rel = next((p for p, t in toks if t != "&"), None)
        if rel is None:
            lead = len(row) - len(row.lstrip())
            rows[k] = row[:lead] + "&" + row[lead:]
        else:
            rows[k] = row[:rel] + "&" + row[rel:]
    return "".join(rows)


def align_equations(root: Path, write: bool) -> list[str]:
    log = []
    for f in tex_files(root):
        t = f.read_text(errors="replace")
        n = 0
        def env(m):
            nonlocal n
            name, star, body = m.group(1), m.group(2), m.group(3)
            new_name = {"gather": "align", "gathered": "aligned"}.get(name, name)
            new_body = _align_rows(body)
            if new_name != name or new_body != body:
                n += 1
            return f"\\begin{{{new_name}{star}}}{new_body}\\end{{{new_name}{star}}}"
        new = re.sub(r"\\begin\{(gather|gathered|align|aligned)(\*?)\}(.*?)\\end\{\1\2\}", env, t, flags=re.S)
        if n:
            log.append(f"{f.relative_to(root)}: {n} equation block(s) aligned at their relations")
            if write:
                f.write_text(new)
    return log


# ------------------------------------------------------------------ 8. appendix numbering

def _number_block(app: str) -> tuple[str, int]:
    n0 = len(re.findall(r"\\begin\{(?:equation|align|gather|multline|flalign)\*\}|\\\[|\\nonumber|\\notag|\$\$", app))
    app = re.sub(r"\\(begin|end)\{(equation|align|gather|multline|flalign)\*\}", r"\\\1{\2}", app)
    app = re.sub(r"(?<!\\)\\\[(.*?)\\\]", r"\\begin{equation}\1\\end{equation}", app, flags=re.S)
    app = re.sub(r"\$\$(.*?)\$\$", r"\\begin{equation}\1\\end{equation}", app, flags=re.S)
    app = re.sub(r"\s*\\(nonumber|notag)\b", "", app)
    return app, n0


def number_appendix(root: Path, write: bool) -> list[str]:
    """Number every equation after \\appendix: the rest of the file holding \\appendix, and every file input
    after that point."""
    log = []

    def walk(f: Path, in_app: bool) -> bool:
        if not f.exists():
            return in_app
        t = f.read_text(errors="replace")
        pieces, pos, changed = [], 0, 0
        for m in re.finditer(r"\\appendix\b|^[ \t]*\\(?:input|include)\{([^}]+)\}", t, flags=re.M):
            seg = t[pos:m.start()]
            if in_app:
                seg, n = _number_block(seg)
                changed += n
            pieces.append(seg + m.group(0))
            pos = m.end()
            if m.group(0).startswith("\\appendix"):
                in_app = True
            elif m.group(1):
                inc = m.group(1)
                g = root / (inc if inc.endswith(".tex") else inc + ".tex")
                if g.name != "numbers.tex":
                    in_app = walk(g, in_app)
        seg = t[pos:]
        bib = seg.find("\\bibliography")
        if in_app:
            head, tail = (seg[:bib], seg[bib:]) if bib >= 0 else (seg, "")
            head, n = _number_block(head)
            changed += n
            seg = head + tail
        pieces.append(seg)
        if changed:
            log.append(f"{f.relative_to(root)}: {changed} unnumbered appendix equation(s) numbered")
            if write:
                f.write_text("".join(pieces))
        return in_app

    walk(root / "main.tex", False)
    log += appendix_names(root, write)
    return log


APPENDIX_NAMES = ("\\crefname{appendix}{Appendix}{Appendices}\\Crefname{appendix}{Appendix}{Appendices}"
                  "\\crefname{subappendix}{Appendix}{Appendices}\\Crefname{subappendix}{Appendix}{Appendices}")
APPENDIX_ALIAS = "\\crefalias{section}{appendix}\\crefalias{subsection}{subappendix}"


def appendix_names(root: Path, write: bool) -> list[str]:
    """Make \\cref print "Appendix A" (not "Sec. A") for appendices and their subsections, in every class."""
    main = root / "main.tex"
    t = main.read_text(errors="replace")
    if "cleveref" not in t or "\\appendix" not in "".join(f.read_text(errors="replace") for f in tex_files(root)):
        return []
    log, new = [], t
    if "{subappendix}{Appendix}" not in new:
        new = re.sub(r"\\crefname\{appendix\}\{[^}]*\}\{[^}]*\}\s*\n?|\\Crefname\{appendix\}\{[^}]*\}\{[^}]*\}\s*\n?",
                     "", new)
        new = new.replace("\\begin{document}", APPENDIX_NAMES + "\n\\begin{document}", 1)
    files = {f: f.read_text(errors="replace") for f in tex_files(root)}
    files[main] = new
    for f, s in files.items():
        if "\\appendix" in s and "crefalias{section}{appendix}" not in s:
            s = re.sub(r"\\appendix\b", lambda m: "\\appendix\n" + APPENDIX_ALIAS, s, count=1)
            files[f] = s
    for f, s in files.items():
        if s != f.read_text(errors="replace"):
            log.append(f"{f.relative_to(root)}: appendices now referenced as \"Appendix A\" (not \"Sec. A\")")
            if write:
                f.write_text(s)
    return log


def inline_numbers(root: Path, write: bool) -> list[str]:
    """Submission version: replace every \\val macro by its value in the text and remove the number definitions
    (the block in main.tex, or an older numbers.tex). The values are remembered in results/numbers_inlined.json so
    that `rp.py numbers` can still report a value that changes later."""
    import json
    nf = root / "results" / "numbers.json"
    data = json.loads(nf.read_text()) if nf.exists() else {}
    log, used = [], {}
    for f in tex_files(root):
        if not f.exists():
            continue
        t = f.read_text(errors="replace")
        def sub(m):
            k = m.group(1)
            if k not in data:
                return m.group(0)
            used[k] = data[k]["text"]
            return data[k]["text"]
        new = re.sub(r"\\val([A-Za-z]+)(?![A-Za-z])(?:\{\})?", sub, t)
        new = re.sub(r"(?s)% rp-numbers:start.*?% rp-numbers:end\n?", "", new)
        new = re.sub(r"(?m)^[ \t]*\\input\{[./]*numbers(\.tex)?\}[ \t]*\n?", "", new)
        if new != t:
            n = len(re.findall(r"\\val[A-Za-z]+", t)) - len(re.findall(r"\\val[A-Za-z]+", new))
            log.append(f"{f.relative_to(root)}: {n} number macro(s) replaced by their values")
            if write:
                f.write_text(new)
    missing = sorted({m for f in tex_files(root) if f.exists()
                      for m in re.findall(r"\\val([A-Za-z]+)", f.read_text(errors="replace"))} - set(data)) if write else []
    if missing:
        log.append("NOT RECORDED (left as macros): " + ", ".join(missing))
    if (root / "numbers.tex").exists():
        log.append("numbers.tex removed")
        if write:
            (root / "numbers.tex").unlink()
    if write and used:
        (root / "results").mkdir(exist_ok=True)
        (root / "results" / "numbers_inlined.json").write_text(json.dumps(used, indent=1, sort_keys=True))
    return log


STEPS = [("Inline tables", inline_tables), ("Figures folder", clean_figures_dir), ("Dead code", remove_dead_code),
         ("Line breaks", unwrap), ("Float placement", floats), ("Margins and figure widths", None),
         ("Equation alignment", align_equations), ("Appendix equation numbers", number_appendix)]
