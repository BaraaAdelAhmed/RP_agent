"""Self-overlap (text-recycling) check: compares a manuscript with the author's earlier texts (standard library only,
plus `pdftotext` from poppler for PDFs).

Sources: the other projects in papers/ (their LaTeX), and any PDF / .tex / .txt / .md / .docx the author puts in
papers/<slug>/inputs/prior/ or passes with --prior. Method: word 8-gram shingles after normalisation (LaTeX commands,
mathematics, citations and labels removed); matching shingles are merged into verbatim runs; each run of at least
`min_run` words is reported with its location in the manuscript and in the source.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

from . import texscan

N = 8
TEXT_SUFFIXES = {".tex", ".txt", ".md"}


@dataclass
class Doc:
    name: str
    words: list[str] = field(default_factory=list)
    where: list[str] = field(default_factory=list)   # location label for each word
    raw: list[str] = field(default_factory=list)     # original spelling for excerpts


def _clean_tex_line(t: str) -> str:
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\$[^$]*\$|\\\(.*?\\\)", " ", t)
    t = re.sub(r"\\(?:cite\w*|onlinecite|c?ref|Cref|eqref|label|includegraphics|input|include|url|href|bibliography\w*|"
               r"val[A-Za-z]+|TODO|figplaceholder)\*?(?:\[[^\]]*\])*(?:\{[^{}]*\})?", " ", t)
    t = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\{[^}]*\})?", " ", t)
    t = re.sub(r"\\[A-Za-z]+\*?", " ", t)
    t = t.replace("~", " ").replace("{", " ").replace("}", " ").replace("&", " ").replace("\\\\", " ")
    return t


def _tokens(text: str) -> list[str]:
    return re.findall(r"[A-Za-z][A-Za-z'\-]*|\d+(?:\.\d+)?", text)


def _add(doc: Doc, text: str, where: str) -> None:
    for tok in _tokens(text):
        doc.raw.append(tok)
        doc.words.append(tok.lower().strip("'-"))
        doc.where.append(where)


def from_tex_project(root: Path, main: str, name: str) -> Doc:
    doc = Doc(name)
    in_body = False
    for tl in texscan.collect(root, main):
        if not in_body:
            in_body = "\\begin{document}" in tl.text  # skip the preamble (packages, macros)
            continue
        if tl.in_display or tl.file.endswith(("numbers.tex", "macros.tex")):
            continue
        if re.search(r"\\(?:author|affiliation|address|email|thanks|date|institute|orcid)\b", tl.text):
            continue  # author block: identical by design across one's papers
        _add(doc, _clean_tex_line(tl.text), f"{tl.file}:{tl.lineno}")
    return doc


def from_file(path: Path) -> Doc | None:
    doc = Doc(path.name)
    suf = path.suffix.lower()
    if suf == ".pdf":
        if not shutil.which("pdftotext"):
            return None
        txt = subprocess.run(["pdftotext", "-enc", "UTF-8", str(path), "-"], capture_output=True, text=True).stdout
        txt = re.sub(r"(\w)-\n(\w)", r"\1\2", txt)  # undo end-of-line hyphenation
        for pno, page in enumerate(txt.split("\f"), 1):
            _add(doc, page, f"p.{pno}")
    elif suf == ".docx":
        try:
            xml = zipfile.ZipFile(path).read("word/document.xml").decode("utf-8", "replace")
        except (zipfile.BadZipFile, KeyError):
            return None
        paras = [re.sub(r"<[^>]+>", "", p) for p in re.split(r"</w:p>", xml)]
        for i, para in enumerate(paras, 1):
            _add(doc, para, f"para {i}")
    elif suf in TEXT_SUFFIXES:
        for i, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
            _add(doc, _clean_tex_line(line) if suf == ".tex" else line, f"line {i}")
    else:
        return None
    return doc


def compare(ms: Doc, src: Doc, min_run: int = 12) -> dict:
    index: dict[tuple, int] = {}
    for i in range(len(src.words) - N + 1):
        index.setdefault(tuple(src.words[i:i + N]), i)
    covered = [False] * len(ms.words)
    hits: list[tuple[int, int]] = []  # (manuscript start, source start) per matching shingle
    for i in range(len(ms.words) - N + 1):
        j = index.get(tuple(ms.words[i:i + N]))
        if j is not None:
            hits.append((i, j))
            for k in range(i, i + N):
                covered[k] = True
    # Merge consecutive shingle matches into runs.
    runs, cur = [], None
    for i, j in hits:
        if cur and i <= cur[1] + 1:
            cur[1] = i + N - 1
        else:
            if cur:
                runs.append(tuple(cur))
            cur = [i, i + N - 1, j]
    if cur:
        runs.append(tuple(cur))
    long_runs = []
    for a, b, j in runs:
        length = b - a + 1
        if length >= min_run:
            long_runs.append({"words": length, "at": ms.where[a], "source_at": src.where[j] if j < len(src.where) else "?",
                              "text": " ".join(ms.raw[a:b + 1])})
    long_runs.sort(key=lambda r: -r["words"])
    total = max(len(ms.words), 1)
    return {"source": src.name, "coverage": sum(covered) / total, "runs": long_runs,
            "words_in_runs": sum(r["words"] for r in long_runs)}
