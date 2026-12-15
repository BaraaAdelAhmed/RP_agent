#!/usr/bin/env python3
"""Install (or update) the research-paper toolkit from this repository into another repository.

    python3 scripts/install_toolkit.py /path/to/other-repo

What it copies: the four skills, the approval hooks, the rp.py helpers, the paper standards, and a section of
CLAUDE.md that tells Claude when to use each skill. Run it again at any time to update: toolkit files are
overwritten with the current version; your papers (papers/), your own CLAUDE.md text, your own hooks and
your .gitignore entries are kept. Standard library only.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent

SKILLS = ["research-paper", "1st-draft-paper", "2nd-draft-paper", "paper-to-chapter", "respond-to-reviewers",
          "human-writing"]
FILES = [
    "scripts/rp.py",
    "scripts/rp_hook.py",
    "scripts/install_toolkit.py",
    "rp_agent/__init__.py",
    "rp_agent/config.py",
    "rp_agent/literature.py",
    "rp_agent/project.py",
    "rp_agent/texscan.py",
    "rp_agent/curves.py",
    "rp_agent/numbers.py",
    "rp_agent/overlap.py",
    "rp_agent/revision.py",
    "rp_agent/tidy.py",
    "rp_agent/aisigns.py",
    "docs/paper-standards.md",
]
GITIGNORE = [
    "__pycache__/",
    "*.pyc",
    ".claude/last_user_prompt.txt",
    ".claude/settings.local.json",
    "papers/**/*.aux", "papers/**/*.log", "papers/**/*.out", "papers/**/*.bbl", "papers/**/*.blg",
    "papers/**/*.fls", "papers/**/*.fdb_latexmk", "papers/**/*.synctex.gz", "papers/**/*.toc",
    "papers/**/*Notes.bib",
    "papers/**/notes/render/",
]
START, END = "<!-- rp-toolkit:start -->", "<!-- rp-toolkit:end -->"
CLAUDE_BLOCK = """{start}
## Research-paper toolkit (installed from rp_agent, version {version})

This repository contains the research-paper toolkit. Use its skills:

- Start, continue or revise a paper (or the user shares an idea, a PDF or an image of one): `research-paper` skill
  (`.claude/skills/research-paper/SKILL.md`); follow its stages and approval gates.
- First draft, polish, or language/consistency revision of an existing paper: `1st-draft-paper` skill.
- Second draft or referee-level revision: `2nd-draft-paper` skill.
- Turn a finished paper into a thesis chapter: `paper-to-chapter` skill (the chapter lives in `papers/<slug>/chapter/`).
- Answer reviewers' reports (response letter, marked and clean revision): `respond-to-reviewers` skill (rounds live
  in `papers/<slug>/revisions/`).
- All writing (papers, letters, chapters, notes) and every reply follows the `human-writing` skill; check with
  `python3 scripts/rp.py aisigns <slug>`.
- Papers live in `papers/<slug>/`. When resuming, run `python3 scripts/rp.py status <slug>` first.
- All skills follow `docs/paper-standards.md`. Toolkit files are updated by re-running
  `scripts/install_toolkit.py` from rp_agent; edit them there, not here.
{end}
"""


def source_version() -> str:
    try:
        out = subprocess.run(["git", "-C", str(SRC), "log", "-1", "--format=%h %cs"], capture_output=True,
                             text=True, check=True).stdout.strip()
        return out or "unknown"
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def copy(rel: str, dst_root: Path, done: list[str]) -> None:
    src, dst = SRC / rel, dst_root / rel
    if src.is_dir():
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    done.append(rel)


def merge_settings(dst_root: Path) -> str:
    """Add the toolkit's hooks to .claude/settings.json, keeping anything already there."""
    ours = json.loads((SRC / ".claude" / "settings.json").read_text())
    path = dst_root / ".claude" / "settings.json"
    theirs = json.loads(path.read_text()) if path.exists() else {}
    hooks = theirs.setdefault("hooks", {})
    added = 0
    for event, groups in ours.get("hooks", {}).items():
        existing = hooks.setdefault(event, [])
        for g in groups:
            if g not in existing:
                existing.append(g)
                added += 1
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(theirs, indent=2) + "\n")
    return f".claude/settings.json ({added} hook group(s) added)" if added else ".claude/settings.json (hooks already present)"


def merge_claude_md(dst_root: Path, version: str) -> str:
    path = dst_root / "CLAUDE.md"
    text = path.read_text() if path.exists() else ""
    block = CLAUDE_BLOCK.format(start=START, end=END, version=version)
    if START in text and END in text:
        before, rest = text.split(START, 1)
        after = rest.split(END, 1)[1].lstrip("\n")
        text = before + block + ("\n" + after if after else "")
        how = "updated"
    else:
        text = (text.rstrip() + "\n\n" if text.strip() else "") + block
        how = "added"
    path.write_text(text)
    return f"CLAUDE.md (toolkit section {how}; the rest of the file untouched)"


def merge_gitignore(dst_root: Path) -> str:
    path = dst_root / ".gitignore"
    lines = path.read_text().splitlines() if path.exists() else []
    new = [l for l in GITIGNORE if l not in lines]
    if new:
        path.write_text("\n".join(lines + (["", "# research-paper toolkit"] if lines else ["# research-paper toolkit"]) + new) + "\n")
    return f".gitignore ({len(new)} line(s) added)"


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) == 2 else 1)
    dst = Path(sys.argv[1]).expanduser().resolve()
    if not dst.is_dir():
        sys.exit(f"ERROR: {dst} is not a folder. Clone the target repository first.")
    if dst == SRC:
        sys.exit("ERROR: the target is rp_agent itself.")
    if not (dst / ".git").exists():
        print(f"Note: {dst} is not a git repository root; installing anyway.")

    version = source_version()
    done: list[str] = []
    for s in SKILLS:
        copy(f".claude/skills/{s}", dst, done)
    for f in FILES:
        copy(f, dst, done)
    (dst / "papers").mkdir(exist_ok=True)
    keep = dst / "papers" / ".gitkeep"
    if not any((dst / "papers").iterdir()):
        keep.write_text("")
    notes = [merge_settings(dst), merge_claude_md(dst, version), merge_gitignore(dst)]
    (dst / ".claude" / "rp-toolkit-version").write_text(version + "\n")

    print(f"Installed the research-paper toolkit (rp_agent {version}) into {dst}\n")
    for d in done:
        print("  copied   " + d)
    for n in notes:
        print("  merged   " + n)
    print("\nNext: commit and push these files in the target repository, then start a NEW Claude Code session on it\n"
          "(skills and hooks load when a session starts) and type /research-paper.")


if __name__ == "__main__":
    main()
