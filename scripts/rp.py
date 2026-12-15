#!/usr/bin/env python3
"""Command-line helpers for the research-paper skill (standard library only).

  python3 scripts/rp.py new "<project name>"
  python3 scripts/rp.py status <project>
  python3 scripts/rp.py search "<query>" [--limit 10] [--year-from 2023] [--sources openalex arxiv semantic_scholar]
  python3 scripts/rp.py addref <project> <DOI | arXiv ID | OpenAlex W-ID> [--key KEY]
  python3 scripts/rp.py rmref <project> <key>
  python3 scripts/rp.py approve <project> novelty|structure --quote "<user's exact words>"
  python3 scripts/rp.py stage <project> idea|novelty|structure|drafting|review [--title T] [--verdict V]
  python3 scripts/rp.py check <project>        # cite keys vs .bib, labels vs refs, missing inputs/figures
  python3 scripts/rp.py compile <project>      # latexmk/pdflatex if installed, then `check`

  1st-draft skill:
  python3 scripts/rp.py draft1-start <project>   # snapshot sources to versions/vN/, lock .tex edits until plan approval
  python3 scripts/rp.py approve <project> draftplan --quote "<user's exact words>"
  python3 scripts/rp.py symbols <project>        # every math symbol: first use, count, sections
  python3 scripts/rp.py lint <project>           # sections, short subsections, banned phrases, sentence stats, refs
  python3 scripts/rp.py diff <project> [--from vN]  # latexdiff (if installed) + word diff in notes/
  python3 scripts/rp.py draft1-done <project>

  2nd-draft skill:
  python3 scripts/rp.py snapshot <project>     # copy sources to versions/vN/ before a revision pass (no lock)
  python3 scripts/rp.py figures <project>      # every figure: label, files, panels, caption, where cited, script
  python3 scripts/rp.py cites <project>        # every reference: where cited (file:line, section), context; uncited

  paper-to-chapter skill:
  python3 scripts/rp.py chapter-init <project>  # chapter/ with standalone wrapper, macros.tex, sections/, figs/
  (then add --main chapter/main_chapter.tex to check, compile, symbols, lint, layout, render, figures, cites)

  Reproducibility (all skills):
  python3 scripts/rp.py run <project> <script> [args]  # run a project script with rp_agent importable (numbers.record)
  python3 scripts/rp.py numbers <project>       # number block in main.tex from results/numbers.json + checks
  python3 scripts/rp.py test <project>          # run tests/test_*.py (classical limits of the solver)
  python3 scripts/rp.py build <project>         # tests -> pipeline.txt scripts -> figures -> numbers -> checks

  Signs of AI writing (all skills; human-writing skill):
  python3 scripts/rp.py aisigns <project> [--files letter.tex ...] [--all]   # Wikipedia WP:AISIGNS patterns in the prose

  Submission-ready source (all skills, final step):
  python3 scripts/rp.py tidy <project> [--dry-run] [--margin 2cm]  # inline tables, figures/ = used figures only,
      dead code removed, one line per paragraph, floats [!htbp], margins + figure widths, aligned equations,
      numbered appendix equations (snapshot first; report in notes/tidy_report.md); --final also types the
      \val numbers into the text for the submission version

  respond-to-reviewers skill:
  python3 scripts/rp.py revision-init <project> [--round N] [--style reviewer|yellow|latexdiff] [--journal J]
      # revisions/roundN/: reviews/, submitted/ (frozen), revised/ (with \rev macros), letter/ (response, cover)
  python3 scripts/rp.py approve <project> revplan --quote "<user's words>"   # unlocks revised/
  python3 scripts/rp.py revision-build <project> [--style ...]  # marked + clean manuscript, letter; checks
  python3 scripts/rp.py revision-done <project>

  Self-overlap (2nd-draft skill):
  python3 scripts/rp.py overlap <project> [--prior files/folders] [--min-run 12]  # verbatim runs shared with the
      author's earlier papers (other projects in papers/ + inputs/prior/) -> notes/overlap_report.md

  Figure data (all skills):
  python3 scripts/rp.py curves <project> [--figure fig3] [--sep 3]   # from figure_src/data/*.csv: curves too close to
      tell apart, too few points, and every behaviour change (extrema, sign changes, crossings, inflections)

  Layout and figures (all skills):
  python3 scripts/rp.py layout <project> [--log main.log]  # overfull equations/tables from the LaTeX log + static estimate
  python3 scripts/rp.py render <project> [--pages 1-4] [--figures]  # PNGs of PDF pages / figure files to look at
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rp_agent import curves, literature, texscan  # noqa: E402
from rp_agent import numbers as rpnumbers  # noqa: E402
from rp_agent import overlap as rpoverlap  # noqa: E402
from rp_agent.project import STAGE_LABELS, STAGES, Project  # noqa: E402

LAST_PROMPT = ROOT / ".claude" / "last_user_prompt.txt"


def die(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def existing(name: str) -> Project:
    if name not in Project.list_all():
        die(f"No project '{name}'. Existing: {', '.join(Project.list_all()) or 'none'}")
    return Project.open(name)


# ------------------------------------------------------------------ commands

def cmd_new(a):
    p = Project.open(a.name)
    print(f"Project folder: papers/{p.name}/  (use '{p.name}' in later commands)")


def cmd_status(a):
    p = existing(a.project)
    s = p.state
    cur = STAGES.index(s.stage)
    for i, st in enumerate(STAGES):
        print(("[x] " if i < cur else "[>] " if i == cur else "[ ] ") + STAGE_LABELS[st])
    print(f"novelty_approved={s.novelty_approved}  structure_approved={s.structure_approved}")
    if s.working_title:
        print(f"working title: {s.working_title}")
    if s.novelty_verdict:
        print(f"novelty verdict: {s.novelty_verdict}")
    print("files:", ", ".join(p.list_files()) or "(none)")


def cmd_search(a):
    res = literature.search_literature(a.query, a.limit, a.year_from, a.sources)
    print(f"Query: {res['query']} — {res['count']} results")
    for i, r in enumerate(res["results"], 1):
        ident = r.get("doi") or (f"arXiv:{r['id']}" if r["source"] == "arxiv" else r.get("arxiv") or r["id"])
        authors = ", ".join(r["authors"][:4]) + (" et al." if len(r["authors"]) > 4 else "")
        print(f"\n[{i}] {r['title']} ({r['year']})\n    {authors} | {r['venue']} | id: {ident} | cited by: {r['citations']}"
              f"\n    Abstract: {r['abstract'] or '(not available)'}")
    if res["notes"]:
        print("\nNotes: " + "; ".join(res["notes"]))


def cmd_addref(a):
    p = existing(a.project)
    bib = p.root / "references.bib"
    text = bib.read_text() if bib.exists() else ""
    ident_norm = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:|arxiv:)", "", a.identifier.strip(), flags=re.I).lower()
    if ident_norm and ident_norm in text.lower():
        print(f"Already in references.bib. Keys: {', '.join(literature.bib_keys(text))}")
        return
    try:
        key, entry = literature.bibtex_entry(a.identifier, a.key)
    except Exception as e:
        die(f"Could not fetch BibTeX for '{a.identifier}': {e}")
    keys = literature.bib_keys(text)
    base, n = key, 0
    while key in keys:
        key = f"{base}{chr(ord('a') + n)}"
        n += 1
    if key != base:
        entry = re.sub(r"^(@\w+\{)[^,]+,", lambda m: f"{m.group(1)}{key},", entry, count=1)
    bib.write_text(text.rstrip() + ("\n\n" if text.strip() else "") + entry + "\n")
    title = re.search(r"title\s*=\s*\{(.+?)\},?\n", entry)
    print(f"Added \\cite{{{key}}} — {title.group(1) if title else a.identifier}")


def cmd_rmref(a):
    p = existing(a.project)
    bib = p.root / "references.bib"
    text = bib.read_text() if bib.exists() else ""
    new, n = re.subn(r"@\w+\s*\{\s*" + re.escape(a.key) + r"\s*,.*?\n\}\s*", "", text, flags=re.S)
    if not n:
        die(f"No entry with key '{a.key}'.")
    bib.write_text(new)
    print(f"Removed {a.key}.")


def cmd_approve(a):
    p = existing(a.project)
    quote = a.quote.strip().strip('"').strip()
    norm = lambda s: " ".join(s.lower().split())
    if not quote:
        die("Give the user's approval words with --quote.")
    if LAST_PROMPT.exists():
        if norm(quote) not in norm(LAST_PROMPT.read_text(errors="replace")):
            die("The quote must be copied word for word from the user's latest message. If the user has not clearly "
                "approved yet, ask them.")
        verified = True
    else:
        # Hooks did not load (e.g. the repository was attached after the session started), so the user's message
        # was not captured. Record the approval, but flag it as not machine-checked.
        print("NOTE: hooks are not active in this session, so the quote could not be checked automatically. "
              "Only record approvals the user really gave, in their own words.")
        verified = False
    if a.gate == "structure" and not p.state.novelty_approved:
        die("Novelty must be approved before the structure.")
    if a.gate == "revplan":
        if p.state.revision_status != "plan":
            die("Run `rp.py revision-init` and present the planned responses before approving them.")
        p.state.revision_status = "editing"
    elif a.gate == "draftplan":
        if p.state.draft1_status != "audit":
            die("Run `rp.py draft1-start` and present the audit and restructuring plan before approving it.")
        p.state.draft1_status = "editing"
    else:
        setattr(p.state, f"{a.gate}_approved", True)
    p.state.approvals.append({"gate": a.gate, "quote": quote, "verified_by_hook": verified})
    p.save_state()
    print(f"Recorded the user's approval for '{a.gate}'.")


def cmd_stage(a):
    p = existing(a.project)
    i = STAGES.index(a.stage)
    if i >= STAGES.index("structure") and not p.state.novelty_approved:
        die("Cannot move past 'novelty' until the user approves the novelty assessment.")
    if i >= STAGES.index("drafting") and not p.state.structure_approved:
        die("Cannot start drafting until the user approves the titles and structure.")
    p.state.stage = a.stage
    if a.title:
        p.state.working_title = a.title
    if a.verdict:
        p.state.novelty_verdict = a.verdict
    p.save_state()
    print(f"Stage: {STAGE_LABELS[a.stage]}")


def _strip_comments(tex: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", tex)


def main_rel(a) -> str:
    """The document to work on: main.tex (the paper) or e.g. chapter/main_chapter.tex (--main)."""
    return getattr(a, "main", None) or "main.tex"


def run_check(p: Project, main_file: str = "main.tex") -> int:
    main = p.root / main_file
    if not main.exists():
        die(f"{main_file} does not exist yet.")
    base = main.parent
    tex_files, queue = [], [main]
    problems = []
    while queue:
        f = queue.pop()
        tex_files.append(f)
        for inc in re.findall(r"\\(?:input|include)\{([^}]+)\}", _strip_comments(f.read_text(errors="replace"))):
            g = base / (inc if inc.endswith(".tex") else inc + ".tex")
            if g.exists():
                queue.append(g)
            else:
                problems.append(f"missing \\input file: {inc} (in {f.relative_to(p.root)})")
    src = "\n".join(_strip_comments(f.read_text(errors="replace")) for f in tex_files)

    bib = p.root / "references.bib"
    bib_keys = set(literature.bib_keys(bib.read_text())) if bib.exists() else set()
    cites = set()
    for group in re.findall(r"\\(?:cite|citep|citet|citealp|citeauthor|citeyear)\*?(?:\[[^\]]*\]){0,2}\{([^}]+)\}", src):
        cites.update(k.strip() for k in group.split(",") if k.strip() and "#" not in k)
    for k in sorted(cites - bib_keys):
        problems.append(f"\\cite key not in references.bib: {k}")
    unused = sorted(bib_keys - cites)

    labels = set(re.findall(r"\\label\{([^}]+)\}", src))
    refs = set()
    for group in re.findall(r"\\(?:ref|eqref|cref|Cref|autoref|pageref)\{([^}]+)\}", src):
        refs.update(k.strip() for k in group.split(","))
    for k in sorted(refs - labels):
        problems.append(f"reference to undefined label: {k}")
    for dup in sorted({l for l in re.findall(r"\\label\{([^}]+)\}", src)
                       if re.findall(r"\\label\{([^}]+)\}", src).count(l) > 1}):
        problems.append(f"duplicate label: {dup}")

    gp = re.search(r"\\graphicspath\{(.*)\}", src)
    gpaths = [base] + [(base / d).resolve() for d in re.findall(r"\{([^{}]+)\}", gp.group(1) if gp else "")]
    for g in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", src):
        cands = [d / (g + ext) for d in gpaths for ext in ("", ".pdf", ".png", ".jpg", ".eps")]
        if not any(c.exists() for c in cands):
            problems.append(f"missing figure file: {g} (use \\figplaceholder until it exists)")

    begins = re.findall(r"\\begin\{([^}]+)\}", src)
    ends = re.findall(r"\\end\{([^}]+)\}", src)
    for env in sorted(set(begins) | set(ends)):
        if begins.count(env) != ends.count(env):
            problems.append(f"unbalanced environment '{env}': {begins.count(env)} begin vs {ends.count(env)} end")

    todos = len(re.findall(r"\\TODO\{", src))
    print(f"Checked {len(tex_files)} .tex files, {len(cites)} cited keys, {len(bib_keys)} .bib entries, "
          f"{len(labels)} labels, {todos} \\TODO items.")
    if unused:
        print("Unused .bib entries (fine if the Introduction will cite them): " + ", ".join(unused))
    if problems:
        print("PROBLEMS:\n  " + "\n  ".join(problems))
    else:
        print("No problems found.")
    return 1 if problems else 0


def cmd_check(a):
    sys.exit(run_check(existing(a.project), main_rel(a)))


def cmd_compile(a):
    p = existing(a.project)
    mf = p.root / main_rel(a)
    cwd, name, stem = mf.parent, mf.name, mf.stem
    if shutil.which("latexmk"):
        cmds = [["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", name]]
    elif shutil.which("pdflatex"):
        pdf = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", name]
        cmds = [pdf, ["bibtex", stem], pdf, pdf]
    else:
        print("No LaTeX installation found; running static checks only. (Compile on Overleaf to get the PDF.)")
        sys.exit(run_check(p, main_rel(a)))
    for c in cmds:
        proc = subprocess.run(c, cwd=cwd, capture_output=True, text=True, timeout=600)
        if proc.returncode != 0 and c[0] != "bibtex":
            print(f"{c[0]} FAILED")
            break
    log = (cwd / f"{stem}.log").read_text(errors="replace") if (cwd / f"{stem}.log").exists() else ""
    issues = [l for l in log.splitlines() if l.startswith("!") or "undefined" in l.lower()]
    print("\n".join(dict.fromkeys(issues)) or "No LaTeX errors or undefined references.")
    print("PDF:", str((cwd / f"{stem}.pdf").relative_to(ROOT)) if (cwd / f"{stem}.pdf").exists() else "not produced")
    overfull = texscan.overfull_from_log(log)
    print("Overfull boxes / oversized floats:\n  " + "\n  ".join(overfull) if overfull else "No overfull boxes.")
    sys.exit(run_check(p, main_rel(a)))


SOURCE_SUFFIXES = {".tex", ".bib", ".sty", ".cls", ".bst"}


def _sources(p: Project) -> list[str]:
    return [f for f in p.list_files()
            if Path(f).suffix in SOURCE_SUFFIXES and not f.startswith("versions/") and not f.endswith("Notes.bib")]


def cmd_draft1_start(a):
    p = existing(a.project)
    if not (p.root / "main.tex").exists():
        die("main.tex does not exist; write the paper with the research-paper skill first.")
    vdir = p.root / "versions"
    n = 0
    while (vdir / f"v{n}").exists():
        n += 1
    snap = vdir / f"v{n}"
    for rel in _sources(p):
        dst = snap / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p.root / rel, dst)
    p.state.draft1_status = "audit"
    p.save_state()
    print(f"Snapshot of {len(_sources(p))} source files saved to papers/{p.name}/versions/v{n}/ (never edit it).")
    print("LaTeX edits are locked until the user approves the audit and restructuring plan "
          "(rp.py approve <project> draftplan --quote ...).")


def cmd_draft1_done(a):
    p = existing(a.project)
    p.state.draft1_status = "done"
    p.save_state()
    print("1st draft marked done.")


def cmd_symbols(a):
    p = existing(a.project)
    lines = texscan.collect(p.root, main_rel(a))
    table = texscan.symbols(lines)
    print(f"{len(table)} distinct math tokens, in order of first appearance "
          f"(token | first use | count | sections). Macros defined in main.tex are listed by name.")
    for tok, e in table.items():
        print(f"{tok:28s} {e['first']:40s} {e['count']:4d}  {' / '.join(s[:30] for s in e['sections'])}")
    defs = re.findall(r"\\(?:newcommand|renewcommand|DeclareMathOperator)\*?\{?(\\[A-Za-z]+)\}?(?:\[\d\])?\{(.+)\}",
                      (p.root / main_rel(a)).read_text(errors="replace"))
    if defs:
        print("\nUser macros (main.tex):")
        for name, body in defs:
            print(f"  {name} -> {body[:60]}")


def cmd_lint(a):
    p = existing(a.project)
    r = texscan.lint(texscan.collect(p.root, main_rel(a)))
    st = r["stats"]
    print(f"Main sections: {st.get('main_sections')} (target 6-7)")
    for s in r["sections"]:
        print(f"  - {s['title']}  [{s['where']}]")
    apps = r.get("appendices", [])
    if apps:
        print(f"Appendices: {len(apps)} (target 2-3, long mathematics only)")
        for ap in apps:
            print(f"  - {ap['title']}  [{ap['where']}]  {ap['words']} words, ~{ap['eq_rows']} equation rows"
                  + ("".join(f"\n      -> {f}" for f in ap["flags"])))
    if r.get("too_many_subsections"):
        print("Subsection limit (max 3 per section, no subsubsections):\n  " + "\n  ".join(r["too_many_subsections"]))
    print(f"\nSentences: {st.get('sentences')}, mean {st.get('mean_sentence_words')} words, "
          f"{st.get('share_under_12_words')} under 12 words, {st.get('share_over_40_words')} over 40 words")
    print(f"Equation references: {st.get('equation_refs')}, figure references: {st.get('figure_refs')}")
    def block(title, items):
        print(f"\n{title} ({len(items)}):")
        for it in items[:80]:
            print("  " + (it if isinstance(it, str) else str(it)))
    block("Short subsections (<150 words; merge candidates)",
          [f"{s['title']} — {s['words']} words [{s['where']}]" for s in r["short_subsections"]])
    block("Banned or suspect phrases", r["banned"])
    block("Very long sentences (>50 words)", r["long_sentences"])
    block("Labels never referenced", r["unreferenced_labels"])
    block("Figure citation order", r["figure_order"])
    sc = texscan.style_check(texscan.collect(p.root, main_rel(a)))
    block("House style: titled paragraphs or bold lead-ins (fold into running prose)", sc["paragraph_titles"])
    block("House style: italic/bold in the text", sc["emphasis"])
    block("House style: remark/lemma/proposition/definition environments (discuss in prose; heavy maths to an appendix)",
          sc["theorem_envs"])
    block("House style: citation wording ('Ref. [n]', 'in [n]'; write 'studied by Author et al. [n]')",
          sc["citation_wording"])
    block("House style: mixed cross-reference or citation styles", sc["crossref_mix"])
    block("House style: acronyms not spelled out at first use", sc["acronyms"])
    block("House style: section openers that announce contents", sc["roadmap_openers"])
    block("House style: short paragraphs (<60 words; merge into fuller paragraphs)", sc["short_paragraphs"])
    block("House style: appendices typed as 'Sec. A' (use \\cref so they print as 'Appendix A')",
          sc.get("appendix_refs", []))
    block("House style: bridging words that need a justification next to them ('by symmetry', 'can be expressed as', ...)",
          sc["bridging_words"])
    block("\\finding blocks", [f"{'cited' if f['cited_in_paragraph'] else 'NO CITATION in paragraph'}: "
                               f"{f['text'][:100]}" for f in r["findings"]])


def cmd_diff(a):
    p = existing(a.project)
    vdir = p.root / "versions"
    versions = sorted((d.name for d in vdir.iterdir() if d.is_dir()), key=lambda v: int(v[1:])) if vdir.exists() else []
    if not versions:
        die("No snapshot found; run draft1-start first.")
    base = vdir / (a.from_ or versions[-1])
    if not base.exists():
        die(f"No snapshot {a.from_}. Available: {', '.join(versions)}")
    notes = p.root / "notes"
    notes.mkdir(exist_ok=True)
    out = notes / f"draft1_word_diff_{base.name}.txt"
    chunks = []
    for rel in sorted(set(_sources(p)) | {str(f.relative_to(base)) for f in base.rglob("*") if f.is_file()}):
        old, new = base / rel, p.root / rel
        proc = subprocess.run(["git", "diff", "--no-index", "--word-diff=plain", "--word-diff-regex=[^[:space:]]+",
                               "-U2", str(old if old.exists() else "/dev/null"), str(new if new.exists() else "/dev/null")],
                              capture_output=True, text=True)
        if proc.stdout.strip():
            chunks.append(f"=================== {rel}\n{proc.stdout}")
    out.write_text("\n".join(chunks) or "No differences.\n")
    print(f"Word diff ([-removed-] {{+added+}}) written to {out.relative_to(p.root.parent.parent)}")
    if shutil.which("latexdiff"):
        flat = shutil.which("latexpand")
        diff_tex = p.root / "diff.tex"
        if flat:
            old_flat = subprocess.run(["latexpand", "main.tex"], cwd=base, capture_output=True, text=True).stdout
            new_flat = subprocess.run(["latexpand", "main.tex"], cwd=p.root, capture_output=True, text=True).stdout
            (notes / "_old_flat.tex").write_text(old_flat)
            (notes / "_new_flat.tex").write_text(new_flat)
            proc = subprocess.run(["latexdiff", str(notes / "_old_flat.tex"), str(notes / "_new_flat.tex")],
                                  capture_output=True, text=True)
        else:
            proc = subprocess.run(["latexdiff", "--flatten", str(base / "main.tex"), str(p.root / "main.tex")],
                                  capture_output=True, text=True)
        if proc.returncode == 0:
            diff_tex.write_text(proc.stdout)
            print(f"latexdiff written to papers/{p.name}/diff.tex (compile it to see changes highlighted).")
        else:
            print("latexdiff failed: " + proc.stderr[-500:])
    else:
        print("latexdiff is not installed here. To get a highlighted PDF, run on a machine with LaTeX:\n"
              f"  latexdiff --flatten versions/{base.name}/main.tex main.tex > diff.tex   (inside papers/{p.name}/)")


def cmd_layout(a):
    p = existing(a.project)
    mf = p.root / main_rel(a)
    main_tex = mf.read_text(errors="replace")
    log_path = Path(a.log) if a.log else mf.with_suffix(".log")
    if not log_path.is_absolute():
        log_path = p.root / log_path
    if log_path.exists():
        stale = mf.with_suffix(".pdf").exists() is False or any(
            (p.root / f).stat().st_mtime > log_path.stat().st_mtime for f in _sources(p))
        print(f"From {log_path.name}{' (OLDER than the sources: recompile for current results)' if stale else ''}:")
        issues = texscan.overfull_from_log(log_path.read_text(errors="replace"))
        print("  " + "\n  ".join(issues) if issues else "  No overfull boxes or oversized floats.")
    else:
        print("No LaTeX log found. Compile (rp.py compile) or export main.log from Overleaf "
              "(Logs and output files -> Other logs) into the project and pass --log.")
    r = texscan.layout_static(texscan.collect(p.root, main_rel(a)), main_tex)
    print(f"\nStatic estimate ({'two-column' if r['two_column'] else 'one-column'}, ~{r['column_capacity']} "
          f"math characters per line; candidates only, confirm on the PDF):")
    for title, key in (("Equation rows that may overflow", "wide_equations"),
                       ("Equation blocks to consider splitting", "crowded_equation_blocks"),
                       ("Tables that may overflow their column/page", "wide_tables")):
        print(f"  {title} ({len(r[key])}):")
        for it in r[key]:
            print("    " + it)


def cmd_render(a):
    p = existing(a.project)
    if not shutil.which("pdftoppm"):
        die("pdftoppm (poppler) is not installed, so pages cannot be rendered.")
    out = p.root / "notes" / "render"
    out.mkdir(parents=True, exist_ok=True)
    made = []
    if a.figures:
        for f in sorted((p.root / "figures").glob("*.pdf")):
            subprocess.run(["pdftoppm", "-png", "-r", "110", "-singlefile", str(f), str(out / f.stem)], check=False)
            made.append(out / (f.stem + ".png"))
    else:
        pdf = (p.root / main_rel(a)).with_suffix(".pdf")
        if not pdf.exists():
            die(f"{pdf.name} not found; compile first.")
        first, _, last = (a.pages or "1-50").partition("-")
        subprocess.run(["pdftoppm", "-png", "-r", "70", "-f", first, "-l", last or first, str(pdf), str(out / "page")],
                       check=False)
        made = sorted(out.glob("page-*.png"))
    print("Rendered (open each with the Read tool to inspect):")
    for m in made:
        if m.exists():
            print("  " + str(m.relative_to(ROOT)))
    print("notes/render/ is scratch output; do not commit it.")


def cmd_snapshot(a):
    p = existing(a.project)
    vdir = p.root / "versions"
    n = 0
    while (vdir / f"v{n}").exists():
        n += 1
    for rel in _sources(p):
        dst = vdir / f"v{n}" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p.root / rel, dst)
    print(f"Snapshot of {len(_sources(p))} source files saved to papers/{p.name}/versions/v{n}/ (never edit it). "
          f"`rp.py diff {p.name}` compares against it.")


def cmd_figures(a):
    p = existing(a.project)
    figs = texscan.figure_inventory(p.root, texscan.collect(p.root, main_rel(a)))
    print(f"{len(figs)} figures")
    for i, f in enumerate(figs, 1):
        print(f"\n[{i}] {f['label']}  {'(full width)' if f['wide'] else ''}  at {f['at']}")
        print(f"    files: {', '.join(f['files']) or '(none)'}   panels in caption: {f['panels']}")
        print(f"    made by: {', '.join(f['scripts']) or 'NO SCRIPT FOUND'}")
        print(f"    cited at: {'; '.join(f['referenced_at']) or 'NEVER CITED'}")
        print(f"    caption: {f['caption']}")


def cmd_cites(a):
    p = existing(a.project)
    bib = p.root / "references.bib"
    keys = literature.bib_keys(bib.read_text()) if bib.exists() else []
    cm = texscan.citation_map(texscan.collect(p.root, main_rel(a)), keys)
    for k in keys:
        uses = cm["uses"].get(k, [])
        print(f"\n{k}: {len(uses)} citation(s)" + ("  <-- UNCITED" if not uses else ""))
        for u, c in zip(uses, cm["contexts"].get(k, [])):
            print(f"    {u}: {c}")
    missing = [k for k in cm["uses"] if k not in keys]
    if missing:
        print("\nCited but not in references.bib: " + ", ".join(missing))


CHAPTER_WRAPPER = r"""% Standalone wrapper for the thesis chapter. To use the chapter in a thesis, copy macros.tex into the
% thesis preamble (and the packages below that the thesis lacks), then \include{chapter} and put figs/ beside it.
\documentclass[11pt,a4paper,oneside]{report}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[margin=2.5cm]{geometry}
\usepackage{amsmath,amssymb,mathtools,bm}
\usepackage{graphicx}
\usepackage{booktabs,longtable,array,multirow}
\usepackage{xcolor}
\usepackage[most]{tcolorbox}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning,shapes.geometric,calc}
\usepackage{algorithm}
\usepackage{algpseudocode}
\usepackage[numbers,sort&compress]{natbib}
\usepackage[colorlinks=true,linkcolor=blue!50!black,citecolor=blue!50!black,urlcolor=blue!50!black]{hyperref}
\usepackage[capitalise,nameinlink]{cleveref}

\providecommand{\onlinecite}[1]{\citealp{#1}}
\input{macros}
\IfFileExists{../numbers.tex}{\input{../numbers}}{}   % older papers only; newer ones keep the numbers in macros.tex
% Findings are not highlighted in the thesis.
\providecommand{\finding}[1]{#1}
\renewcommand{\finding}[1]{#1}
% Short concept boxes for key definitions (teaching style).
\newtcolorbox{conceptbox}[1]{breakable,colback=gray!4,colframe=gray!55,fonttitle=\bfseries,title=#1}

\graphicspath{{./}{../}}   % chapter figures in figs/, the paper's figures in ../figures/

\begin{document}
\include{chapter}
\bibliographystyle{unsrtnat}
\bibliography{../references}
\end{document}
"""


def cmd_chapter_init(a):
    p = existing(a.project)
    paper_main = p.root / "main.tex"
    if not paper_main.exists():
        die("main.tex does not exist; the chapter is built from a finished paper.")
    ch = p.root / "chapter"
    (ch / "sections").mkdir(parents=True, exist_ok=True)
    (ch / "figs").mkdir(exist_ok=True)
    wrapper = ch / "main_chapter.tex"
    if wrapper.exists() and not a.force:
        die("chapter/main_chapter.tex already exists (use --force to rewrite the wrapper and macros).")
    preamble = paper_main.read_text(errors="replace").split("\\begin{document}")[0]
    keep = []
    for line in preamble.splitlines():
        line_nc = re.sub(r"(?<!\\)%.*", "", line).strip()
        if re.match(r"\\(newcommand|renewcommand|providecommand|DeclareMathOperator|DeclareUnicodeCharacter|newif)", line_nc) \
                and line_nc.count("{") == line_nc.count("}") and "finding" not in line_nc \
                and "showfindings" not in line_nc:
            keep.append(line_nc)
    (ch / "macros.tex").write_text("% Notation macros copied from the paper's main.tex (single-line definitions only;\n"
                                   "% check the paper's preamble for anything multi-line).\n" + "\n".join(keep) + "\n")
    wrapper.write_text(CHAPTER_WRAPPER)
    print(f"Created papers/{p.name}/chapter/: main_chapter.tex (standalone wrapper), macros.tex ({len(keep)} macros), "
          "sections/, figs/.\nWrite chapter.tex (\\chapter{...} + \\input{sections/...}). Check with "
          f"--main chapter/main_chapter.tex on check, compile, symbols, lint, layout, render, figures, cites.")


def cmd_curves(a):
    p = existing(a.project)
    data_dir = next((d for d in (p.root / "figure_src" / "data", p.root / "figures" / "data") if d.exists()),
                    p.root / "figure_src" / "data")
    files = sorted(data_dir.glob("*.csv")) if data_dir.exists() else []
    figs = [Path(f).stem for f in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}",
                                             "\n".join(tl.text for tl in texscan.collect(p.root, main_rel(a))))]
    missing = [f for f in figs if not any(c.name.startswith(f + "__") or c.stem == f for c in files)
               and "schematic" not in f]
    if missing:
        print("Figures without saved plot data in figure_src/data/ (make their scripts write <stem>__<panel>.csv): "
              + ", ".join(missing))
    if not files:
        return
    for f in files:
        if a.figure and a.figure not in f.name:
            continue
        r = curves.analyse(f, sep_tol=a.sep / 100)
        print(f"\n== {f.name}  (x = {r['x']}; curves: {', '.join(r['curves'])})")
        for w in r["warnings"]:
            print("  VISIBILITY: " + w)
        for c in r["changes"]:
            print("  change:     " + c)
        if not r["warnings"] and not r["changes"]:
            print("  no visibility problems; monotone curves with no crossings")


# ------------------------------------------------------------------ reproducibility: run, numbers, tests, build

import json as _json
import os as _os
import time as _time


def _script_env(p: Project, script: Path) -> dict:
    env = dict(_os.environ)
    paths = [str(ROOT), str(p.root / "code"), str(script.parent)]
    env["PYTHONPATH"] = _os.pathsep.join(paths + ([env["PYTHONPATH"]] if env.get("PYTHONPATH") else []))
    env["RP_PROJECT"] = str(p.root)
    env["MPLBACKEND"] = "Agg"
    return env


def _run_script(p: Project, rel: str, timeout: int, args: list[str] | None = None) -> tuple[int, str, float]:
    script = (p.root / rel).resolve()
    if not script.is_file():
        return 127, f"no such script: {rel}", 0.0
    t0 = _time.time()
    try:
        proc = subprocess.run([sys.executable, str(script), *(args or [])], cwd=script.parent, env=_script_env(p, script),
                              capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 124, f"timed out after {timeout}s", _time.time() - t0
    return proc.returncode, (proc.stdout[-3000:] + ("\n--- stderr ---\n" + proc.stderr[-3000:] if proc.stderr.strip() else "")), _time.time() - t0


def cmd_run(a):
    p = existing(a.project)
    rc, out, dt = _run_script(p, a.script, a.timeout, a.args)
    print(out.rstrip())
    print(f"[{a.script}: exit {rc}, {dt:.1f}s]")
    sys.exit(rc)


NUM_START = "% rp-numbers:start (written by rp.py numbers from results/numbers.json; do not edit by hand)"
NUM_END = "% rp-numbers:end"


def _numbers_mode(p: Project) -> str:
    """'legacy' (older papers: \\input{numbers} + numbers.tex), 'inlined' (values typed in the text after
    `rp.py tidy --final`), or 'block' (definitions in a marked block in main.tex; the default, no extra file)."""
    main = p.root / "main.tex"
    t = main.read_text(errors="replace") if main.exists() else ""
    if re.search(r"\\input\{[./]*numbers(\.tex)?\}", t):
        return "legacy"
    if (p.root / "results" / "numbers_inlined.json").exists() and NUM_START not in t:
        return "inlined"
    return "block"


def _write_numbers(p: Project, data: dict) -> str:
    mode = _numbers_mode(p)
    defs = [f"\\newcommand{{\\val{k}}}{{{e['text']}}}" for k, e in sorted(data.items())]
    if mode == "legacy":
        (p.root / "numbers.tex").write_text("% Generated by `rp.py numbers` from results/numbers.json.\n"
                                            + "\n".join(defs) + "\n")
        return "numbers.tex"
    if mode == "inlined":
        return "(values typed in the text)"
    main = p.root / "main.tex"
    t = main.read_text(errors="replace")
    block = NUM_START + "\n" + "\n".join(defs) + ("\n" if defs else "") + NUM_END
    if NUM_START in t and NUM_END in t:
        a, rest = t.split(NUM_START, 1)
        t = a + block + rest.split(NUM_END, 1)[1]
    elif defs:
        t = t.replace("\\begin{document}", block + "\n\\begin{document}", 1)
    main.write_text(t)
    chap = p.root / "chapter" / "macros.tex"
    if chap.exists():  # keep the thesis chapter's copy of the numbers current
        lines = [l for l in chap.read_text().splitlines() if not l.startswith("\\newcommand{\\val")]
        chap.write_text("\n".join(lines + defs) + "\n")
    return "main.tex (number block)"


def run_numbers(p: Project, main_file: str = "main.tex", quiet: bool = False) -> int:
    data = rpnumbers.load(p.root)
    out = _write_numbers(p, data)
    problems, notes = [], []
    lines = [tl for tl in texscan.collect(p.root, main_file)
             if not tl.file.endswith("numbers.tex") and "\\newcommand{\\val" not in tl.text]
    src = "\n".join(tl.text for tl in lines)
    if _numbers_mode(p) == "inlined":
        return _check_inlined(p, data, lines, quiet)
    used = set(re.findall(r"\\val([A-Za-z]+)", src))
    for k in sorted(used - set(data)):
        problems.append(f"\\val{k} is used but never recorded by a script")
    unused = sorted(set(data) - used)
    if unused:
        notes.append("recorded but not used in the text: " + ", ".join(unused))
    for k, e in data.items():
        srcf = p.root / e.get("source", "")
        if not srcf.exists():
            problems.append(f"{k}: recording script {e.get('source')} no longer exists")
        elif srcf.stat().st_mtime > e.get("recorded_at", 0) + 1:
            problems.append(f"{k}: {e.get('source')} changed after the number was recorded; rerun it")
    code_files = [f for d in ("code", "figures") if (p.root / d).exists() for f in (p.root / d).rglob("*.py")]
    newest = max((f.stat().st_mtime for f in code_files), default=0)
    oldest_record = min((e.get("recorded_at", 0) for e in data.values()), default=newest)
    if data and newest > oldest_record + 1:
        changed = sorted(str(f.relative_to(p.root)) for f in code_files if f.stat().st_mtime > oldest_record + 1)
        problems.append("code changed after some numbers were recorded (" + ", ".join(changed[:6]) +
                        ("…" if len(changed) > 6 else "") + "): run `rp.py build` to regenerate everything")
    # Typed numbers that duplicate a recorded value.
    by_text = {}
    for k, e in data.items():
        plain = re.sub(r"\\ensuremath\{|\}", "", e["text"])
        if re.search(r"\d\.\d", plain) or len(re.sub(r"\D", "", plain)) >= 3:
            by_text.setdefault(plain, []).append(k)
    for tl in lines:
        for txt, keys in by_text.items():
            if re.search(r"(?<![\d.])" + re.escape(txt) + r"(?![\d])", tl.text):
                problems.append(f"{tl.file}:{tl.lineno}: typed number {txt} — use \\val{keys[0]}")
    # Other typed decimals in the places where results are quoted.
    loose = []
    for tl in lines:
        if any(s in tl.file for s in ("abstract", "conclusion", "results", "rigid", "soft", "discussion")) or \
                "\\caption" in tl.text:
            for m in re.finditer(r"(?<![\w.\\{])-?\d+\.\d{2,}(?![\d])", re.sub(r"\\val[A-Za-z]+", "", tl.text)):
                loose.append(f"{tl.file}:{tl.lineno}: {m.group(0)}")
    if not quiet:
        print(f"Numbers written to {out}: {len(data)} numbers.")
        for n in notes:
            print("note: " + n)
        if loose:
            print(f"Typed decimals in abstract/results/conclusion/captions ({len(loose)}) — computed results should "
                  "come from \\val macros; parameter values may stay typed:")
            for l in loose[:60]:
                print("  " + l)
        print("PROBLEMS:\n  " + "\n  ".join(problems) if problems else "No number problems.")
    return 1 if problems else 0


def _check_inlined(p: Project, data: dict, lines, quiet: bool) -> int:
    """After `tidy --final` the values are typed in the text: report values that changed since, and where."""
    inl = _json.loads((p.root / "results" / "numbers_inlined.json").read_text())
    problems = []
    for k, old in sorted(inl.items()):
        new = data.get(k, {}).get("text")
        if new is None or new == old:
            continue
        where = [f"{tl.file}:{tl.lineno}" for tl in lines if old in tl.text]
        problems.append(f"{k} changed from {old} to {new}: update {', '.join(where) or 'the text (not found)'}")
    if not quiet:
        print("Numbers are typed in the text (submission version). " +
              ("PROBLEMS:\n  " + "\n  ".join(problems) if problems else "All typed values match the computation."))
    return 1 if problems else 0


def cmd_numbers(a):
    sys.exit(run_numbers(existing(a.project), main_rel(a)))


_TEST_HARNESS = r"""
import json, runpy, sys, time, traceback
path = sys.argv[1]
res = []
try:
    ns = runpy.run_path(path, run_name="rp_test")
except Exception:
    print(json.dumps([{"name": "(import)", "ok": False, "msg": traceback.format_exc(limit=3), "dt": 0}])); sys.exit(0)
for name, fn in sorted(ns.items()):
    if name.startswith("test_") and callable(fn):
        t0 = time.time()
        try:
            fn(); res.append({"name": name, "ok": True, "msg": "", "dt": time.time() - t0})
        except Exception as e:
            frames = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == path] or \
                     traceback.extract_tb(e.__traceback__)[-1:]
            where = "".join(traceback.format_list(frames[-1:]))
            res.append({"name": name, "ok": False, "msg": (str(e) or type(e).__name__)[:600] + "\n" + where,
                        "dt": time.time() - t0})
print("@@RESULTS@@" + json.dumps(res))
"""


def run_tests(p: Project, timeout: int = 1800, quiet: bool = False) -> tuple[int, int, list[str]]:
    files = sorted((p.root / "tests").glob("test_*.py")) if (p.root / "tests").exists() else []
    if not files:
        if not quiet:
            print("No tests: add papers/<slug>/tests/test_*.py with test_* functions (see docs/paper-standards.md §7).")
        return 0, 0, ["no tests"]
    passed, failed, lines = 0, 0, []
    for f in files:
        try:
            proc = subprocess.run([sys.executable, "-c", _TEST_HARNESS, str(f)], cwd=f.parent, env=_script_env(p, f),
                                  capture_output=True, text=True, timeout=timeout)
            payload = proc.stdout.split("@@RESULTS@@")[-1] if "@@RESULTS@@" in proc.stdout else proc.stdout
            results = _json.loads(payload.strip().splitlines()[-1]) if payload.strip() else []
            if not results and proc.returncode:
                results = [{"name": "(run)", "ok": False, "msg": proc.stderr[-800:], "dt": 0}]
        except subprocess.TimeoutExpired:
            results = [{"name": "(file)", "ok": False, "msg": f"timed out after {timeout}s", "dt": timeout}]
        except (ValueError, IndexError):
            results = [{"name": "(file)", "ok": False, "msg": proc.stdout[-500:] + proc.stderr[-500:], "dt": 0}]
        for r in results:
            tag = "PASS" if r["ok"] else "FAIL"
            passed += r["ok"]
            failed += not r["ok"]
            line = f"{tag}  {f.name}::{r['name']}  ({r['dt']:.1f}s)"
            if not r["ok"]:
                line += "\n      " + r["msg"].strip().replace("\n", "\n      ")
            lines.append(line)
    if not quiet:
        print("\n".join(lines))
        print(f"\n{passed} passed, {failed} failed")
    return passed, failed, lines


def cmd_test(a):
    _, failed, _ = run_tests(existing(a.project), a.timeout)
    sys.exit(1 if failed else 0)


def cmd_build(a):
    p = existing(a.project)
    pipe = p.root / "pipeline.txt"
    report = [f"# Build report — {p.name}", "", f"Run at {_time.strftime('%Y-%m-%d %H:%M')}", ""]
    ok = True

    print("== 1. Solver tests")
    passed, failed, tlines = run_tests(p, a.timeout)
    report += ["## 1. Solver tests", "", f"{passed} passed, {failed} failed", "", "```", *tlines, "```", ""]
    if failed:
        ok = False
        if not a.keep_going:
            print("Tests failed: fix the code before regenerating results (or --keep-going).")
            (p.root / "notes").mkdir(exist_ok=True)
            (p.root / "notes" / "build_report.md").write_text("\n".join(report) + "\nStopped: tests failed.\n")
            sys.exit(1)

    print("\n== 2. Pipeline")
    if not pipe.exists():
        cands = sorted(str(f.relative_to(p.root)) for d in ("code", "figures") if (p.root / d).exists()
                       for f in (p.root / d).glob("*.py") if not f.name.startswith("test_"))
        die("No pipeline.txt. Create papers/<slug>/pipeline.txt listing, one per line and in order, every script that "
            "produces results, numbers, tables or figures (data first, figures last). Candidates:\n  "
            + "\n  ".join(cands))
    scripts = [l.split("#")[0].strip() for l in pipe.read_text().splitlines()]
    scripts = [l for l in scripts if l]
    start = _time.time()
    report += ["## 2. Pipeline", "", "| Script | Exit | Time (s) |", "|---|---|---|"]
    for rel in scripts:
        rc, out, dt = _run_script(p, rel, a.timeout)
        print(f"  {'ok ' if rc == 0 else 'FAIL'} {rel} ({dt:.1f}s)")
        report.append(f"| {rel} | {rc} | {dt:.1f} |")
        if rc != 0:
            ok = False
            print("     " + out.strip()[-1500:].replace("\n", "\n     "))
            report += ["", f"Failure output of {rel}:", "```", out.strip()[-1500:], "```"]
            if not a.keep_going:
                break
    report.append("")

    print("\n== 3. Figures regenerated")
    src = "\n".join(tl.text for tl in texscan.collect(p.root, main_rel(a)))
    stale = []
    for g in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", src):
        cands = [p.root / (g + e) for e in ("", ".pdf", ".png", ".jpg")]
        f = next((c for c in cands if c.is_file()), None)
        if f is None or f.stat().st_mtime < start:
            stale.append(g)
    msg = ("all figures in the paper were regenerated by the pipeline" if not stale else
           "NOT regenerated by the pipeline (add their scripts to pipeline.txt): " + ", ".join(stale))
    print("  " + msg)
    report += ["## 3. Figures", "", msg, ""]
    ok = ok and not stale

    print("\n== 4. Numbers")
    nrc = run_numbers(p, main_rel(a))
    report += ["## 4. Numbers", "", "clean" if nrc == 0 else "problems — see `rp.py numbers`", ""]
    ok = ok and nrc == 0

    print("\n== 5. Figure data")
    data_dir = next((d for d in (p.root / "figure_src" / "data", p.root / "figures" / "data") if d.exists()),
                    p.root / "figure_src" / "data")
    vis = 0
    for f in sorted(data_dir.glob("*.csv")) if data_dir.exists() else []:
        r = curves.analyse(f)
        vis += len(r["warnings"])
        for w in r["warnings"]:
            print(f"  {f.name}: {w}")
    print(f"  {vis} visibility warnings")
    report += ["## 5. Figure data", "", f"{vis} visibility warnings (`rp.py curves`)", ""]

    print("\n== 6. LaTeX checks")
    crc = subprocess.run([sys.executable, __file__, "check", p.name, "--main", main_rel(a)], capture_output=True,
                         text=True)
    print("  " + crc.stdout.strip().replace("\n", "\n  "))
    report += ["## 6. LaTeX checks", "", "```", crc.stdout.strip(), "```", ""]
    ok = ok and crc.returncode == 0

    verdict = "REPRODUCED: everything regenerated from scratch and consistent." if ok else "NOT CLEAN: see above."
    report += ["## Verdict", "", verdict, ""]
    (p.root / "notes").mkdir(exist_ok=True)
    (p.root / "notes" / "build_report.md").write_text("\n".join(report))
    print(f"\n{verdict}\nReport: papers/{p.name}/notes/build_report.md")
    sys.exit(0 if ok else 1)


def cmd_overlap(a):
    p = existing(a.project)
    ms = rpoverlap.from_tex_project(p.root, main_rel(a), p.name)
    if not ms.words:
        die("No manuscript text found.")
    sources = []
    if not a.no_projects:
        for other in Project.list_all():
            if other == p.name:
                continue
            o = Project.open(other)
            for mf in ("main.tex", "chapter/main_chapter.tex"):
                if (o.root / mf).exists():
                    d = rpoverlap.from_tex_project(o.root, mf, f"papers/{other}/{mf}")
                    if d.words:
                        sources.append(d)
    prior_paths = [p.root / "inputs" / "prior"] + [Path(x) for x in (a.prior or [])]
    skipped = []
    for pp in prior_paths:
        files = [pp] if pp.is_file() else (sorted(f for f in pp.rglob("*") if f.is_file()) if pp.exists() else [])
        for f in files:
            d = rpoverlap.from_file(f)
            if d and d.words:
                sources.append(d)
            elif f.suffix.lower() not in {".png", ".jpg", ".jpeg", ".gif", ".bib"}:
                skipped.append(f.name)
    if not sources:
        die("No earlier texts to compare with. Put the author's earlier papers (PDF, .tex, .docx, .txt) in "
            f"papers/{p.name}/inputs/prior/ or pass --prior <file or folder>.")
    results = sorted((rpoverlap.compare(ms, s, a.min_run) for s in sources), key=lambda r: -r["coverage"])
    lines = [f"# Self-overlap report — {p.name}", "",
             f"Manuscript: {len(ms.words)} words (prose only; equations, citations and labels removed). "
             f"Verbatim runs of {a.min_run}+ words are listed.", "",
             "| Source | Shared 8-word sequences (% of manuscript) | Verbatim runs ≥ min | Words in those runs |",
             "|---|---|---|---|"]
    for r in results:
        lines.append(f"| {r['source']} | {100*r['coverage']:.1f}% | {len(r['runs'])} | {r['words_in_runs']} |")
    for r in results:
        if not r["runs"]:
            continue
        lines += ["", f"## {r['source']}", ""]
        for run in r["runs"]:
            lines.append(f"- **{run['words']} words** at `{run['at']}` (source {run['source_at']}): \"{run['text'][:400]}\"")
    if skipped:
        lines += ["", "Not readable (skipped): " + ", ".join(skipped)]
    worst = max(results, key=lambda r: r["coverage"])
    flagged = [r for r in results if r["runs"]]
    verdict = ("CLEAN: no verbatim runs at or above the threshold." if not flagged else
               f"REWRITE NEEDED: {sum(len(r['runs']) for r in flagged)} verbatim run(s) in {len(flagged)} source(s); "
               f"highest overlap {100*worst['coverage']:.1f}% with {worst['source']}.")
    lines += ["", "## Verdict", "", verdict]
    (p.root / "notes").mkdir(exist_ok=True)
    out = p.root / "notes" / "overlap_report.md"
    out.write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:6 + len(results)]))
    for r in flagged:
        print(f"\n{r['source']}: {len(r['runs'])} run(s); longest:")
        for run in r["runs"][:a.show]:
            print(f"  {run['words']:3d} words at {run['at']}: {run['text'][:160]}...")
    print(f"\n{verdict}\nFull report: {_os.path.relpath(out, ROOT)}")
    sys.exit(1 if flagged else 0)


# ------------------------------------------------------------------ respond-to-reviewers

from rp_agent import revision as rprev  # noqa: E402


def _paper_macros(main_text: str) -> list[str]:
    preamble = main_text.split("\\begin{document}")[0]
    keep = []
    for line in preamble.splitlines():
        line_nc = re.sub(r"(?<!\\)%.*", "", line).strip()
        if re.match(r"\\(newcommand|renewcommand|providecommand|DeclareMathOperator|DeclareUnicodeCharacter)", line_nc) \
                and line_nc.count("{") == line_nc.count("}") and "finding" not in line_nc and "\\rev" not in line_nc:
            keep.append(line_nc)
    return keep


def _round_dir(p: Project, n: int) -> Path:
    return p.root / "revisions" / f"round{n}"


def _base_files(p: Project, base_dir: Path) -> list[Path]:
    files = []
    for tl in texscan.collect(base_dir, "main.tex"):
        f = (base_dir / tl.file).resolve()
        if f not in files:
            files.append(f)
    inside = [f for f in files if base_dir.resolve() in f.parents]
    return [f for f in inside if f.name not in ("numbers.tex", "revision_macros.tex", "macros.tex")]


def _relocate_main(text: str, with_macros: bool) -> str:
    """Make a root main.tex work from revisions/roundN/<dir>/ (three levels down)."""
    up = "../../../"
    text = re.sub(r"\\bibliography\{(?!\.\./)([^}]*)\}",
                  lambda m: "\\bibliography{" + ",".join(up + b.strip() for b in m.group(1).split(",")) + "}", text)
    text = re.sub(r"\\input\{(?:\./)?numbers(\.tex)?\}", r"\\input{" + up + "numbers}", text)
    extra = "\\graphicspath{{" + up + "}{./}}\n"
    if "\\usepackage{xcolor}" not in text and "{xcolor}" not in text:
        extra = "\\usepackage{xcolor}\n" + extra
    if with_macros:
        extra += "\\input{revision_macros}\n"
    return text.replace("\\begin{document}", extra + "\\begin{document}", 1)


def cmd_revision_init(a):
    p = existing(a.project)
    n = a.round or (p.state.revision_round + 1)
    rd = _round_dir(p, n)
    if rd.exists() and not a.force:
        die(f"{rd.relative_to(p.root)} already exists (use --force to recreate its folders; existing files are kept).")
    if n == 1:
        base = p.root
    else:
        base = _round_dir(p, n - 1) / "revised"
        if not (base / "main.tex").exists():
            die(f"Round {n - 1} has no revised manuscript to start from.")
    for d in ("reviews", "submitted", "revised", "letter"):
        (rd / d).mkdir(parents=True, exist_ok=True)
    files = _base_files(p, base)
    for f in files:
        rel = f.relative_to(base.resolve())
        txt = f.read_text(errors="replace")
        if n > 1:
            txt = rprev.accept_marks(txt)          # last round's changes become plain text
        for dest, macros in (("submitted", False), ("revised", True)):
            out = rd / dest / rel
            if out.exists() and a.force:
                continue
            t = txt
            if rel.name == "main.tex":
                if n == 1:
                    t = _relocate_main(t, macros)
                elif not macros:
                    t = t.replace("\\input{revision_macros}\n", "")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(t)
    (rd / "revised" / "revision_macros.tex").write_text(rprev.REVISION_MACROS)
    main_text = (rd / "revised" / "main.tex").read_text()
    (rd / "letter" / "macros.tex").write_text("% The paper's notation macros, for the letter.\n"
                                              + "\n".join(_paper_macros(main_text)) + "\n")
    letter = rd / "letter" / "response_letter.tex"
    if not letter.exists():
        letter.write_text(rprev.LETTER.replace("ROUND", str(n)).replace("TITLE", p.state.working_title or "TITLE"))
    cover = rd / "letter" / "cover_letter.tex"
    if not cover.exists():
        cover.write_text(rprev.COVER.replace("TITLE", p.state.working_title or "TITLE"))
    if n > 1:
        prev = _round_dir(p, n - 1) / "letter" / "response_letter.tex"
        if prev.exists():
            shutil.copy2(prev, rd / "letter" / f"previous_round{n - 1}_letter.tex")
    cfg = rd / "config.json"
    conf = _json.loads(cfg.read_text()) if cfg.exists() else {}
    conf.update({"round": n, **({"style": a.style} if a.style else {}), **({"journal": a.journal} if a.journal else {})})
    cfg.write_text(_json.dumps(conf, indent=1))
    p.state.revision_round, p.state.revision_status = n, "plan"
    p.save_state()
    rel = _os.path.relpath(rd, ROOT)
    print(f"Round {n} set up in {rel}/:\n  reviews/   put the decision letter and reports here\n"
          f"  submitted/ frozen copy of the version the reviewers saw ({len(files)} files; never edit)\n"
          f"  revised/   the manuscript to revise (locked until the plan is approved)\n"
          f"  letter/    response_letter.tex, cover_letter.tex\n"
          f"Highlight style: {conf.get('style') or 'NOT SET (ask the author: reviewer | yellow | latexdiff)'}")


def cmd_revision_build(a):
    p = existing(a.project)
    n = a.round or p.state.revision_round
    rd = _round_dir(p, n)
    if not rd.exists():
        die("No revision round set up; run `rp.py revision-init` first.")
    cfg = rd / "config.json"
    conf = _json.loads(cfg.read_text()) if cfg.exists() else {}
    if a.style:
        conf["style"] = a.style
        cfg.write_text(_json.dumps(conf, indent=1))
    style = conf.get("style")
    if style not in rprev.STYLES:
        die("Highlight style not set. Ask the author which the journal wants, then pass --style reviewer | yellow | "
            "latexdiff.")
    rv = rd / "revised"
    (rv / "main_clean.tex").write_text("\\def\\revstyle{clean}\\input{main}\n")
    notes = []
    if style in ("reviewer", "yellow"):
        (rv / "main_marked.tex").write_text(f"\\def\\revstyle{{{style}}}\\input{{main}}\n")
    elif shutil.which("latexdiff"):
        proc = subprocess.run(["latexdiff", "--flatten", "--type=CFONT", str(rd / "submitted" / "main.tex"),
                               str(rv / "main.tex")], capture_output=True, text=True, cwd=rv)
        if proc.returncode == 0:
            (rv / "main_marked.tex").write_text("\\def\\revstyle{lines}\n" + proc.stdout)
        else:
            notes.append("latexdiff failed: " + proc.stderr[-400:])
    else:
        (rv / "main_marked.tex").write_text("\\def\\revstyle{lines}\\input{main}\n")
        notes.append("latexdiff is not installed here, so main_marked.tex has line numbers but no marks yet. On a "
                     "machine with LaTeX (or Overleaf), inside revised/: latexdiff --flatten ../submitted/main.tex "
                     "main.tex > diff.tex, then put \\def\\revstyle{lines} as the first line of diff.tex and use it "
                     "as main_marked.tex.")
    # Compile when LaTeX is available: marked first (the letter reads its page and line numbers), then the rest.
    built = []
    if shutil.which("pdflatex"):
        def latex(cwd, name, bib=True):
            stem = name[:-4]
            seq = [["pdflatex", "-interaction=nonstopmode", name]]
            if bib and shutil.which("bibtex"):
                seq += [["bibtex", stem]]
            seq += [["pdflatex", "-interaction=nonstopmode", name]] * 2
            for c in seq:
                subprocess.run(c, cwd=cwd, capture_output=True, text=True, timeout=600)
            ok = (cwd / f"{stem}.pdf").exists()
            built.append(f"{_os.path.relpath(cwd, p.root)}/{stem}.pdf" + ("" if ok else " (FAILED: see the .log)"))
        latex(rv, "main_marked.tex")
        latex(rv, "main_clean.tex")
        latex(rd / "letter", "response_letter.tex", bib=False)
        latex(rd / "letter", "cover_letter.tex", bib=False)
    else:
        notes.append("No LaTeX here: compile on Overleaf in this order: revised/main_marked.tex, revised/main_clean.tex, "
                     "then letter/response_letter.tex (it reads page/line numbers from main_marked.aux).")
    chk = subprocess.run([sys.executable, __file__, "check", p.name, "--main",
                          str((rv / "main.tex").relative_to(p.root))], capture_output=True, text=True)
    lt = rprev.count_letter((rd / "letter" / "response_letter.tex").read_text())
    print(f"Round {n}, style '{style}'.")
    print("Manuscript check: " + (chk.stdout.strip().splitlines() or ["?"])[-1])
    print(f"Letter: {len(lt['comments'])} comments; without response: {', '.join(lt['missing_response']) or 'none'}; "
          f"without modification: {', '.join(lt['missing_modification']) or 'none'}; planning view "
          f"{'ON (switch to planningfalse for the final letter)' if lt['planning_on'] else 'off'}.")
    for b in built:
        print("Built: " + b)
    for n_ in notes:
        print("Note: " + n_)


def cmd_revision_done(a):
    p = existing(a.project)
    rd = _round_dir(p, p.state.revision_round)
    lt = rprev.count_letter((rd / "letter" / "response_letter.tex").read_text()) if rd.exists() else None
    if lt and (lt["missing_response"] or lt["planning_on"]):
        die("Not finished: " + ("comments without a response: " + ", ".join(lt["missing_response"]) + ". "
                                if lt["missing_response"] else "") +
            ("the letter still shows the planning view (set \\planningfalse)." if lt["planning_on"] else ""))
    p.state.revision_status = "done"
    p.save_state()
    print(f"Round {p.state.revision_round} marked done.")


# ------------------------------------------------------------------ submission-ready source

from rp_agent import tidy as rptidy  # noqa: E402


def cmd_tidy(a):
    p = existing(a.project)
    if not (p.root / "main.tex").exists():
        die("main.tex does not exist.")
    write = not a.dry_run
    if write:
        cmd_snapshot(a)
    print(("DRY RUN (nothing changed)\n" if not write else "") + f"Tidying papers/{p.name} for submission:")
    report = [f"# Tidy report — {p.name}", ""]
    for title, fn in rptidy.STEPS:
        if title.startswith("Margins"):
            log = rptidy.layout(p.root, write, a.margin)
        else:
            log = fn(p.root, write)
        print(f"\n== {title}")
        print("  " + "\n  ".join(log) if log else "  nothing to do")
        report += [f"## {title}", ""] + [f"- {l}" for l in log or ["nothing to do"]] + [""]
    if a.final:
        log = rptidy.inline_numbers(p.root, write)
        print("\n== Numbers typed into the text (submission version)")
        print("  " + "\n  ".join(log) if log else "  nothing to do")
        report += ["## Numbers typed into the text", ""] + [f"- {l}" for l in log or ["nothing to do"]] + [""]
    if write:
        (p.root / "notes").mkdir(exist_ok=True)
        (p.root / "notes" / "tidy_report.md").write_text("\n".join(report))
        chk = subprocess.run([sys.executable, __file__, "check", p.name], capture_output=True, text=True)
        print("\nCheck after tidying: " + (chk.stdout.strip().splitlines() or ["?"])[-1])
        print(f"Report: papers/{p.name}/notes/tidy_report.md. Compile and look at every page: floats, figure sizes, "
              "aligned equations.")


# ------------------------------------------------------------------ signs of AI writing

from rp_agent import aisigns as rpai  # noqa: E402


def cmd_aisigns(a):
    p = existing(a.project)
    lines = texscan.collect(p.root, main_rel(a))
    extra = []
    for f in a.files or []:
        fp = (p.root / f) if not Path(f).is_absolute() else Path(f)
        for i, line in enumerate(fp.read_text(errors="replace").splitlines(), 1):
            extra.append(texscan.TexLine(str(fp.relative_to(p.root)) if p.root in fp.parents else fp.name, i,
                                         texscan.strip_comments(line), False))
    res = rpai.scan(lines + extra, skip_guide_points=not a.all)
    st = res["stats"]
    print(f"Signs of AI writing (Wikipedia WP:AISIGNS catalogue): {st['sentences']} sentences, {st['words']} words, "
          f"AI vocabulary {st['ai_vocab_per_1000_words']} per 1000 words"
          + (f", {int(100 * st['share_8_to_20_words'])}% of sentences 8-20 words" if "share_8_to_20_words" in st else ""))
    total = 0
    for cat, hits in sorted(res["found"].items(), key=lambda kv: -len(kv[1])):
        total += len(hits)
        print(f"\n{cat} ({len(hits)}) -> {rpai.ADVICE.get(cat, '')}")
        for loc, m, s in hits[:a.show]:
            print(f"  {loc}: [{m}] {s}")
        if len(hits) > a.show:
            print(f"  ... {len(hits) - a.show} more")
    print(f"\n{total} candidate(s). Judge each one; rewrite the real ones in plain, specific, author-named prose.")
    sys.exit(1 if total else 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("new"); s.add_argument("name"); s.set_defaults(f=cmd_new)
    s = sub.add_parser("status"); s.add_argument("project"); s.set_defaults(f=cmd_status)
    s = sub.add_parser("search"); s.add_argument("query"); s.add_argument("--limit", type=int, default=10)
    s.add_argument("--year-from", type=int); s.add_argument("--sources", nargs="+",
                                                            choices=["openalex", "arxiv", "semantic_scholar"])
    s.set_defaults(f=cmd_search)
    s = sub.add_parser("addref"); s.add_argument("project"); s.add_argument("identifier"); s.add_argument("--key")
    s.set_defaults(f=cmd_addref)
    s = sub.add_parser("rmref"); s.add_argument("project"); s.add_argument("key"); s.set_defaults(f=cmd_rmref)
    s = sub.add_parser("approve"); s.add_argument("project"); s.add_argument("gate", choices=["novelty", "structure", "draftplan", "revplan"])
    s.add_argument("--quote", required=True); s.set_defaults(f=cmd_approve)
    s = sub.add_parser("stage"); s.add_argument("project"); s.add_argument("stage", choices=STAGES)
    s.add_argument("--title"); s.add_argument("--verdict"); s.set_defaults(f=cmd_stage)
    s = sub.add_parser("check"); s.add_argument("project"); s.add_argument("--main"); s.set_defaults(f=cmd_check)
    s = sub.add_parser("compile"); s.add_argument("project"); s.add_argument("--main"); s.set_defaults(f=cmd_compile)
    s = sub.add_parser("draft1-start"); s.add_argument("project"); s.set_defaults(f=cmd_draft1_start)
    s = sub.add_parser("draft1-done"); s.add_argument("project"); s.set_defaults(f=cmd_draft1_done)
    s = sub.add_parser("symbols"); s.add_argument("project"); s.add_argument("--main"); s.set_defaults(f=cmd_symbols)
    s = sub.add_parser("lint"); s.add_argument("project"); s.add_argument("--main"); s.set_defaults(f=cmd_lint)
    s = sub.add_parser("diff"); s.add_argument("project"); s.add_argument("--from", dest="from_")
    s.set_defaults(f=cmd_diff)
    s = sub.add_parser("layout"); s.add_argument("project"); s.add_argument("--main"); s.add_argument("--log"); s.set_defaults(f=cmd_layout)
    s = sub.add_parser("render"); s.add_argument("project"); s.add_argument("--main"); s.add_argument("--pages"); s.add_argument("--figures",
                                                                                                    action="store_true")
    s.set_defaults(f=cmd_render)
    s = sub.add_parser("snapshot"); s.add_argument("project"); s.set_defaults(f=cmd_snapshot)
    s = sub.add_parser("figures"); s.add_argument("project"); s.add_argument("--main"); s.set_defaults(f=cmd_figures)
    s = sub.add_parser("cites"); s.add_argument("project"); s.add_argument("--main"); s.set_defaults(f=cmd_cites)
    s = sub.add_parser("chapter-init"); s.add_argument("project"); s.add_argument("--force", action="store_true")
    s.set_defaults(f=cmd_chapter_init)
    s = sub.add_parser("curves"); s.add_argument("project"); s.add_argument("--main")
    s.add_argument("--figure", help="only data files whose name contains this"); s.add_argument("--sep", type=float,
                                                                                              default=3.0)
    s.set_defaults(f=cmd_curves)
    s = sub.add_parser("run"); s.add_argument("project"); s.add_argument("script")
    s.add_argument("args", nargs="*"); s.add_argument("--timeout", type=int, default=3600); s.set_defaults(f=cmd_run)
    s = sub.add_parser("numbers"); s.add_argument("project"); s.add_argument("--main"); s.set_defaults(f=cmd_numbers)
    s = sub.add_parser("test"); s.add_argument("project"); s.add_argument("--timeout", type=int, default=1800)
    s.set_defaults(f=cmd_test)
    s = sub.add_parser("build"); s.add_argument("project"); s.add_argument("--main")
    s.add_argument("--timeout", type=int, default=3600); s.add_argument("--keep-going", action="store_true")
    s.set_defaults(f=cmd_build)
    s = sub.add_parser("overlap"); s.add_argument("project"); s.add_argument("--main")
    s.add_argument("--prior", nargs="*", help="earlier papers: files or folders (PDF, .tex, .docx, .txt, .md)")
    s.add_argument("--min-run", type=int, default=12); s.add_argument("--show", type=int, default=5)
    s.add_argument("--no-projects", action="store_true", help="do not compare with the other projects in papers/")
    s.set_defaults(f=cmd_overlap)
    s = sub.add_parser("revision-init"); s.add_argument("project"); s.add_argument("--round", type=int)
    s.add_argument("--style", choices=rprev.STYLES); s.add_argument("--journal"); s.add_argument("--force",
                                                                                                 action="store_true")
    s.set_defaults(f=cmd_revision_init)
    s = sub.add_parser("revision-build"); s.add_argument("project"); s.add_argument("--round", type=int)
    s.add_argument("--style", choices=rprev.STYLES); s.set_defaults(f=cmd_revision_build)
    s = sub.add_parser("revision-done"); s.add_argument("project"); s.set_defaults(f=cmd_revision_done)
    s = sub.add_parser("tidy"); s.add_argument("project"); s.add_argument("--dry-run", action="store_true")
    s.add_argument("--margin", default="2cm")
    s.add_argument("--final", action="store_true", help="submission version: type the \\val numbers into the text")
    s.set_defaults(f=cmd_tidy)
    s = sub.add_parser("aisigns"); s.add_argument("project"); s.add_argument("--main")
    s.add_argument("--files", nargs="*", help="also check these files (e.g. the response letter or notes)")
    s.add_argument("--all", action="store_true", help="include the guide-point Introduction and Abstract")
    s.add_argument("--show", type=int, default=6); s.set_defaults(f=cmd_aisigns)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    import signal
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet when piped into head
    main()
