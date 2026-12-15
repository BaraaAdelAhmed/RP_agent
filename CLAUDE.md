# RP Agent

This repository helps an academic author turn a research idea into a structured LaTeX paper.

- When the user wants to start, continue or revise a paper (or shares an idea, a PDF or an image of one), use the
  `research-paper` skill (`.claude/skills/research-paper/SKILL.md`) and follow its stages and gates.
- When the user wants a first draft, a polish, or a language/consistency revision of an existing paper, use the
  `1st-draft-paper` skill (`.claude/skills/1st-draft-paper/SKILL.md`).
- When the user wants a second draft or a referee-level revision, use the `2nd-draft-paper` skill
  (`.claude/skills/2nd-draft-paper/SKILL.md`).
- When the user wants to turn a finished paper into a thesis chapter, use the `paper-to-chapter` skill
  (`.claude/skills/paper-to-chapter/SKILL.md`); the chapter lives in `papers/<slug>/chapter/`.
- When the user has received reviewers' reports or a decision letter, use the `respond-to-reviewers` skill
  (`.claude/skills/respond-to-reviewers/SKILL.md`); revision rounds live in `papers/<slug>/revisions/`.
- When the user wants an interactive explanatory figure of how something works (an isometric illustration of a
  mechanism, system or algorithm, or an A4 PDF of one), use the `anatomy` skill
  (`.claude/skills/anatomy/SKILL.md`, third-party, MIT, from github.com/wheresryan22/anatomy). It needs Node.js
  20.10+ and Chrome/Chromium. Only publish to its community gallery if the user explicitly asks.
- When the user wants the skills in another repository, follow `docs/INSTALL_IN_ANOTHER_REPO.md`
  (`python3 scripts/install_toolkit.py <target>`).
- All writing in this repository (papers, letters, chapters, reports, notes) and every reply to the author follows
  the `human-writing` skill (`.claude/skills/human-writing/SKILL.md`): none of the signs of AI writing from Wikipedia's catalogue, and all of the author's writing rules. Check
  texts with `python3 scripts/rp.py aisigns <slug>`.
- Papers live in `papers/<slug>/`. When resuming, run `python3 scripts/rp.py status <slug>` first.
- `app.py` + `rp_agent/agent.py` are an alternative standalone web app that needs an Anthropic API key; the skill
  doesn't use them (it reuses only `rp_agent/literature.py` and `rp_agent/project.py`).
