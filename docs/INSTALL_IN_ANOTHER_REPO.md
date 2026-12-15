# Using the paper skills in another repository

The six skills (`/research-paper`, `/1st-draft-paper`, `/2nd-draft-paper`, `/paper-to-chapter`, `/respond-to-reviewers`, `/human-writing`) live in
`rp_agent`. To use them in a different repository, install the toolkit into it once with
`scripts/install_toolkit.py`. Re-run the same command later to get updates.

## What gets installed

| Installed | Purpose |
|---|---|
| `.claude/skills/` (the 6 skills) | The slash commands |
| `.claude/settings.json` (merged) | The approval locks (hooks). Settings the repository already has are kept |
| `scripts/rp.py`, `scripts/rp_hook.py`, `scripts/install_toolkit.py` | Literature search, verified references, checks, the hook script |
| `rp_agent/` (11 small Python files) | Used by `rp.py`; standard library only, nothing to `pip install` |
| `docs/paper-standards.md` | House style, maths, figure and layout rules |
| `CLAUDE.md` (merged) | A marked toolkit section is added; the rest of the file is untouched |
| `.gitignore` (merged) | LaTeX build files and scratch output |
| `papers/` | Where the papers go |

## Option A: in Claude Code on the web (recommended)

**Step 1. Create the new repository on GitHub.** Tick "Add a README file" so it has at least one commit; an
empty repository can't be opened in a session.

**Step 2. Install the toolkit.** At claude.ai/code, start a session on the new repository and send:

> Attach the repository `baraaadelahmed/rp_agent` (branch `ccr-fc64db4a-ek8ku4`). Then run
> `python3 <path-to-rp_agent>/scripts/install_toolkit.py .` from the root of this repository, show me the output,
> and commit and push the installed files.

The output lists every file copied and merged.

**Step 3. Start a NEW session on the new repository.** Skills and approval locks load only when a session starts,
so the installing session itself can't use them. Then type `/research-paper` followed by your idea.

## Option B: on your own computer

```bash
git clone -b ccr-fc64db4a-ek8ku4 https://github.com/baraaadelahmed/rp_agent.git
git clone https://github.com/<you>/<new-repo>.git
python rp_agent/scripts/install_toolkit.py <new-repo>    # use py instead of python on Windows if needed
cd <new-repo>
git add -A && git commit -m "Install research-paper toolkit" && git push
```

Then open a Claude Code session on the new repository and type `/research-paper`.

## Updating later

When the skills in `rp_agent` improve, run the same install command again (Option A step 2 or Option B), then
commit and push. Toolkit files are replaced by the new version. Your papers, your own `CLAUDE.md` text, your own hooks
and settings, and your `.gitignore` entries are kept. The installed version is recorded in
`.claude/rp-toolkit-version`.

Make changes to the skills in `rp_agent` and re-install, not in the copies, or the next update will overwrite them.

## Troubleshooting

- **`/research-paper` is not available:** the session started before the toolkit was pushed. Start a new session on
  the repository.
- **Approvals are not being enforced automatically:** the repository was attached after the session started, so its
  hooks did not load. Start the session with the repository selected from the beginning. Until then the skills
  enforce the rules themselves.
- **"is not a folder":** the path to the target repository is wrong; run the command from its root and pass `.`.
