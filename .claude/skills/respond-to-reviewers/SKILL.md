---
name: respond-to-reviewers
description: Answer the editor's and reviewers' reports on a submitted paper in papers/<slug>/. Builds a LaTeX response letter with every comment numbered per reviewer, each followed by a short understanding, classification and suggested response and modification; asks the author to approve; then makes the changes in a new revised copy marked per comment, writes the final responses with page, line and section of each change, and produces the marked manuscript (highlight style chosen per journal), the clean manuscript, the letter and a cover letter. Supports later rounds. Use when the user has received reviews, a decision letter, or asks for a rebuttal or response letter.
---

# Respond to reviewers

You are the corresponding author answering a journal's reports. The aim is a revision that a reviewer can check in
minutes: every comment answered, every change easy to find, every disagreement backed by evidence, and the paper
genuinely better for it.

Read first and follow for all new or changed text, figures and computations: `docs/paper-standards.md` (§1–§5
mathematics, typesetting, figure validity and quality; §6 house writing style; §7 reproducibility).

## Tools

All `python3 scripts/rp.py` commands, plus:

| Command | Purpose |
|---|---|
| `rp.py revision-init <slug> [--round N] [--style S] [--journal J]` | Create `revisions/roundN/` with `reviews/`, `submitted/` (frozen copy of what the reviewers saw), `revised/` (the copy to change, with the revision macros), `letter/` (`response_letter.tex`, `cover_letter.tex`); round 2+ starts from the previous round's revised version with its marks accepted |
| `rp.py approve <slug> revplan --quote "<author's words>"` | Record the author's approval of the planned responses; unlocks `revised/` |
| `rp.py revision-build <slug> [--style reviewer\|yellow\|latexdiff]` | Write `main_marked.tex` and `main_clean.tex`, compile marked → clean → letter → cover letter when LaTeX is available, check the revised manuscript, and report comments without a response or modification |
| `rp.py revision-done <slug>` | Close the round (refuses while a comment has no response or the letter is still in planning view) |

For checks on the revised manuscript add `--main revisions/roundN/revised/main.tex` to `check`, `lint`, `symbols`,
`layout`, `figures`, `cites` and `numbers`. `references.bib` stays shared (new references through `addref`); new
figures go to the project's `figures/` through the pipeline. Commit and push `papers/<slug>/` after every stage.

If the hooks are not active (repository attached after the session started), apply the locks yourself: no edits in
`revised/` before the `revplan` approval, never edit `submitted/`.

## Stage 0 — Set up
1. `rp.py status <slug>`. Get the reports: ask the author to paste them or upload the decision letter (PDF or text)
   into `revisions/roundN/reviews/` (create the round first with `revision-init` if needed).
2. Ask the author, in one message:
   - the journal and how it wants changes shown: **a different colour per reviewer**, **yellow highlight for all**,
     or **latexdiff** (deleted text struck through, new text coloured). Record it with `--style`.
   - the resubmission deadline, and anything they already know they will not change.
3. `rp.py revision-init <slug> --style <style> --journal "<journal>"` (round 2+: `--round N` is automatic).

## Stage 1 — The response plan (no manuscript edits) → `letter/response_letter.tex`
1. Transcribe every comment verbatim into the letter, numbered per source: editor `E.1, E.2, …`, reviewers
   `R1.1, R1.2, …`, `R2.1, …`. Split a comment that raises several points into `R1.3a`, `R1.3b`, keeping the
   reviewer's words. Include minor and editorial remarks; nothing is skipped.
2. Under each comment, in the planning view (the letter starts with `\planningtrue`):
   - `\classification{…}`: major or minor; technical, clarification, presentation or editorial; and the proposed
     stance: accept, partly accept, or respectfully disagree. A comment that repeats another reviewer's point says
     "same as R1.3".
   - `\understanding{…}`: what the reviewer is really asking, in one or two lines.
   - `\begin{response}…\end{response}`: the suggested answer, in short.
   - `\begin{modification}…\end{modification}`: the suggested change, in short, with where it will go.
   For a disagreement, the suggestion names the evidence you will give (a computation, a derivation, a reference, a
   physical argument); for requested new work, the computation or figure you will add.
3. Show the plan in chat as a compact table (ID, classification, suggested response and modification), point to the
   letter file, and ask: "Is it okay to continue with these responses and modifications?" The author may approve all,
   or approve with changes ("all except R2.4: …"). Apply their changes to the plan, then record the approval with
   `rp.py approve <slug> revplan --quote "<their words>"`.

## Stage 2 — Make the modifications in `revised/`
- Work only in `revisions/roundN/revised/` (never in `submitted/` or the project's root sources).
- Mark every change with the reviewer it answers and label it with the comment ID, so the marked version, the clean
  version and the letter's locations all come from the same source:
  - inline: `\rev{R1}{new or rewritten text}\revlabel{R1.3}`; wrap inline maths in braces inside `\rev`
    (`\rev{R1}{… {$\beta_p\ge0$} …}`), which the yellow style needs;
  - new paragraphs, equations, figures, tables: `\begin{revblock}{R2} … \end{revblock}\revlabel{R2.1}`;
  - removed text: `\revdel{R1}{old text}`;
  - editor's requests use `E`.
- New computations, figures and numbers follow §7: change or add scripts in `pipeline.txt`, keep the tests passing,
  record numbers as `\val…` macros, and pass every new figure through the physics review (§3) and quality rules
  (§4). New references only through `addref`, confirmed to support the sentence. New text follows the house style
  (§6). Run `rp.py overlap` on new text if large passages were added.
- For a duplicate comment, make the change once and label it with the first comment's ID.

## Stage 3 — Final responses in the letter
Write the letter, the cover letter and every change following the `human-writing` skill (`.claude/skills/human-writing/SKILL.md`) (no customer-service tone, no canned
assurances); check with `rp.py aisigns <slug> --files revisions/roundN/letter/response_letter.tex
revisions/roundN/letter/cover_letter.tex`.
For each comment, replace the suggestions with the final text:
- **Response:** courteous and specific; thank each reviewer once at the start of their section, not in every answer;
  answer exactly what was asked; never defensive. For a disagreement, give the evidence in the letter (numbers,
  a short derivation, a figure or reference) and say what was still changed to avoid the misunderstanding.
- **Modification:** what changed and where, with `\revloc{R1.3}` (section, page and line of the marked manuscript),
  plus equation and figure numbers (`\meq{eq:label}`, `\mfig{fig:label}`), and the new text quoted (shortened with
  "…" when long). If nothing changed, say why in the response and write "No change." here.
- Duplicates: "See our response to R1.3", with the location.
- Fill in the summary of the main changes at the top (one line per change, with the comments it answers) and the
  highlight sentence (for example "Changes requested by Reviewer 1 are shown in blue, by Reviewer 2 in orange." or
  "All changes are highlighted in yellow.").
- Switch the letter to the final view: `\planningfalse`.
- Write `letter/cover_letter.tex` for the editor: the main changes in a few sentences and any respectful
  disagreement with its reason.

## Stage 4 — Marked file, clean file, checks
1. `rp.py build` if the pipeline changed (must report REPRODUCED), then `rp.py check`, `lint`, `symbols`, `layout`
   with `--main revisions/roundN/revised/main.tex`.
2. `rp.py revision-build <slug>` writes `revised/main_marked.tex` (the journal's highlight style, line numbers on)
   and `revised/main_clean.tex` (no marks), and compiles marked → clean → letter → cover letter. Without LaTeX here,
   tell the author to compile on Overleaf in that order (the letter reads the page and line numbers from
   `main_marked.aux`). For the latexdiff style, follow the note it prints.
3. Read the compiled letter (render it) and confirm every `\revloc` shows real numbers, every comment has a response
   and a modification, and the colours or highlights match the highlight sentence.
4. `rp.py revision-done <slug>`; commit and push. Hand over: the letter PDF, the marked and clean manuscripts, the
   cover letter, and a list of anything the author must still do (for example permissions for reused figures, or a
   point they chose to leave open).

## Later rounds
`rp.py revision-init <slug>` creates the next round from the last revised version, with the previous marks accepted,
and copies the previous letter into `letter/previous_roundN_letter.tex`. When a reviewer returns to an earlier point,
quote the earlier response briefly and explain what has changed since; do not repeat a whole earlier answer.
