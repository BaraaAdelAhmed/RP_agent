# RP Agent — research paper structuring agent

A local web app that helps you turn a research idea into a structured LaTeX paper. You can start from a chat message, a PDF or an image. The agent is built on the Claude API (`claude-opus-5-5`) and runs on your own machine.

## Quick start with Claude Code (no API key needed)

If you have a Claude plan with Claude Code (for example a university Team seat), you don't need an API key:

1. Open **claude.ai/code** and start a session on this repository.
2. Type `/research-paper` followed by your idea, or attach a PDF or image of it. For example:
   `/research-paper I want to study ... ; I can run Python simulations; target: IEEE journal`
3. Follow the stages. Approve each gate in your own words, for example *"I approve the novelty assessment"* or
   *"use title 2 and this structure"*.
4. Claude commits the paper to `papers/<project>/` on the session branch. Download it from GitHub, or upload the
   folder to Overleaf.

To continue later, start a new session on that branch and say *"continue my paper <project>"*.

The skill lives in `.claude/skills/research-paper/SKILL.md`, its helper commands in `scripts/rp.py`. The hooks in
`.claude/settings.json` (`scripts/rp_hook.py`) block `.tex` writing until both gates are approved, and block
hand-editing `references.bib`.

### Turning the structured paper into a first draft

When the structured paper exists, type `/1st-draft-paper <project>` in a Claude Code session. It:
1. saves a snapshot of the sources and **audits** every line: a notation table, definitions of physical terms,
   dimensional checks, re-derivation of key steps and limiting cases, a claim–evidence map, equation and figure
   referencing, and language. It also proposes a plan to restructure the paper into **6–7 sections**. You approve the
   plan before anything is edited;
2. rewrites the Problem Formulation, Analysis and Results so every symbol and term is defined where it is first used
   and the narrative flows;
3. revises the language towards scientific-paper register (not a textbook), with equation and figure references used
   where they matter;
4. discusses the results by **main point** (a bold lead-in sentence, then evidence → mechanism → implication).
   **New physical insights are printed in blue** (`\finding{...}`) with a verified, well-established supporting
   reference. Set `\showfindingsfalse` in `main.tex` to print them in black for submission;
5. checks everything, writes a word diff against the snapshot, a change report and a simulated referee report.

The Introduction stays as guide points for you to write.

### Second draft

`/2nd-draft-paper <project>` reviews the paper like a severe referee:
- it verifies the key results independently, with a convergence study, an error budget, realistic parameter ranges,
  a check for new competing papers and a number-consistency check;
- it fixes what it finds;
- it extracts the paper's 5 strongest points and places them in the title, abstract, conclusion and body;
- it adds figures: streamlines with at least 4 panels, error analysis, a regime map, asymptotic-vs-exact overlays and
  a comparison with published data;
- it audits where every reference is cited;
- it checks the text for verbatim overlap with your earlier papers and rewrites or cites the overlapping passages;
- it moves non-essential mathematics to appendices.

### Thesis chapter

`/paper-to-chapter <project>` expands the finished paper into a thesis chapter in `papers/<project>/chapter/`. It
compiles on its own (`main_chapter.tex`) and can be `\include`d in a thesis. The chapter contains:
- a declaration, a chapter overview with learning outcomes, and a nomenclature;
- an Introduction with a step-by-step literature evolution, a physical-concepts and insights subsection, and an
  overview of the methods;
- a teaching-level Mathematical Method section with a fully worked warm-up problem;
- a detailed Formulation: coordinate systems and the relations between them, the meaning and history of each boundary
  condition, a Buckingham-Π analysis, and a table of realistic parameter values;
- an Analysis with an algorithm flowchart and pseudo-code;
- systematic Results and Discussion, Applications, a summary, future work and appendices.

All the skills follow `docs/paper-standards.md`, which covers:
- the applied-mathematics standard, with long derivations moved to appendices in full;
- equations and tables that fit their column, with crowded equation blocks split;
- a **physical-validity review of every figure** before it is discussed;
- figure quality: smooth curves, legends outside the data, print-size fonts;
- a schematic without boundary conditions.

`rp.py layout` finds overflowing equations and tables from the LaTeX log (or an Overleaf `main.log`). `rp.py render`
turns pages and figures into images so Claude can look at them.

### Reproducibility (all skills)

Every paper can be rebuilt from scratch with one command, and every quoted number comes from the computation
(`docs/paper-standards.md` §7):
- **Solver tests:** `tests/test_*.py` check the classical limits. Run them with `rp.py test <project>`.
- **Recorded numbers:** scripts call `record("WocLow", value)`; the text uses `\valWocLow`, defined in a generated
  block in `main.tex` (no separate file); `rp.py numbers <project>` catches typed or stale numbers.
  `rp.py tidy <project> --final` types the values into the text for the version you submit.
- **Pipeline:** `pipeline.txt` lists the scripts in run order.
- **Rebuild:** `rp.py build <project>` runs tests → pipeline → figure check → numbers → LaTeX checks, and writes
  `notes/build_report.md` ending in REPRODUCED or NOT CLEAN.

### Responding to reviewers

`/respond-to-reviewers <project>` handles a revision round in `papers/<project>/revisions/roundN/`:
1. It numbers every comment (E.1, R1.1, R2.1, …) in a LaTeX response letter. Under each comment it writes a
   classification, a one-line understanding, and a suggested response and modification.
2. It asks you to approve the plan before any change is made.
3. It makes the changes in a new `revised/` copy, marking each change with its reviewer and comment ID.
4. It writes the final responses, giving the page, line and section of every change.
5. It produces the marked manuscript in the journal's style (a colour per reviewer, yellow for all, or latexdiff),
   the clean manuscript and a cover letter.

Later rounds start from the previous revision.

### Submission-ready source

`rp.py tidy <project>` is the last step of every draft (`docs/paper-standards.md` §8). It:
- removes dead code, keeping the blue notes;
- joins hard-wrapped lines;
- writes tables directly into their section files;
- leaves only the used figure files in `figures/`, moving scripts and data to `figure_src/`;
- makes floats `[!htbp]`;
- sets 2 cm margins for standard classes and sizes figures from their natural width;
- aligns multi-line equations at the relation sign;
- numbers every appendix equation.

### Writing without the signs of AI

The `human-writing` skill applies to every text in the repository and to replies. It combines two sources:
- Wikipedia's catalogue of AI-writing signs (WP:AISIGNS): significance puffery, "-ing" analysis tails, vague
  attribution, AI vocabulary by era, "serves as" instead of "is", negative parallelisms, the rule of three, chatbot
  correspondence, hedging disclaimers, em dashes, placeholders and more;
- all of the author's own writing rules.

`rp.py aisigns <project>` lists each candidate by category with its location and what to write instead. Add
`--files` to check a response letter or note.

## Using the skills in another repository

Install the toolkit into any repository with `python3 scripts/install_toolkit.py <path-to-repo>`, and re-run the
same command to update it. Step-by-step instructions are in
[`docs/INSTALL_IN_ANOTHER_REPO.md`](docs/INSTALL_IN_ANOTHER_REPO.md).

## Standalone web app (needs an Anthropic API key)

### What it does

| Stage | What happens | Output |
|---|---|---|
| 1. Discuss the idea | You chat, upload a PDF (for example a paper to extend) or upload an image (a whiteboard or a figure). The agent sharpens the idea with you until it fits in one precise sentence. | — |
| 2. Verify novelty (**gate**) | The agent searches OpenAlex, arXiv and Semantic Scholar with 8+ differently worded queries, and the web for very recent preprints. It compares the closest prior work, gives a verdict with a confidence level and states the paper's **strong point**. If the idea isn't novel, it proposes pivots. | `notes/novelty_report.md` |
| 3. Titles & structure (**gate**) | It proposes 5 candidate titles and a section structure with headings that suit this paper rather than generic ones. It also plans the figures and tables. | `notes/title_options.md`, `notes/outline.md` |
| 4. Write LaTeX + .bib | **Problem Formulation**, **Analysis** and **Results & Discussion** are written in full. The **Introduction** gets only headings and guide points. The Abstract and Conclusion get guide bullets. | `main.tex`, `sections/*.tex`, `references.bib`, `figures/` |
| 5. Check & hand over | The agent compiles the paper if LaTeX is installed, then fixes undefined citations and references. It ends with a list of what you still have to write. | `main.pdf` |

The two **gates** are enforced in code: the agent cannot write any `.tex` file until you approve the novelty assessment and then the titles and structure. It records an approval only when the quote comes word for word from your latest message. You can also tick the gates in the sidebar.

### Trustworthy references and results
- `references.bib` can only be changed through `add_reference`. That tool downloads the official BibTeX from doi.org, arXiv or OpenAlex, so the agent can't make up a reference. When a claim needs a citation it couldn't find, it writes `\TODO{citation needed}`.
- Numbers in the Results section come only from Python scripts the agent actually ran (if you turn that on) or from data you uploaded. Otherwise the Results section gets clearly marked `\figplaceholder{}` / `\TODO{}` items and the expected trends. Every script that made a figure is saved under `figures/` so you can rerun it.

### Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...      # or: ant auth login
streamlit run app.py
```

Open http://localhost:8501. Create a project in the sidebar, then describe your idea or attach files using the 📎 button in the chat box.

Optional:
- **LaTeX** (`latexmk` or `pdflatex` + `bibtex`): lets the agent compile and check the paper.
- **numpy / matplotlib**: needed for figures if you turn on *Allow local Python*. That switch lets the agent run the scripts it writes on your machine, inside the project folder. It is off by default.
- `S2_API_KEY`: a Semantic Scholar key for more reliable searches there. Without it, the source is skipped when rate-limited.
- `RP_AGENT_EFFORT` (`medium`/`high`/`xhigh`/`max`), `RP_AGENT_MODEL` and `RP_AGENT_PAPERS_DIR`: environment overrides.

### Project layout

```
app.py                 Streamlit UI (chat, file uploads, progress, file viewer, zip download)
rp_agent/agent.py      Agent loop: streaming Messages API, tool execution, pause/refusal/max-token handling
rp_agent/prompts.py    The workflow and per-section writing rules (edit this to change how papers are built)
rp_agent/tools.py      Tools: literature search, add/remove reference, read/write files, stage and approval gates,
                       run_python, compile_latex
rp_agent/literature.py OpenAlex / arXiv / Semantic Scholar search, DOI/arXiv BibTeX retrieval
papers/<project>/      One folder per paper; .session/ holds the saved conversation so you can resume it
```

### Notes
- No literature search can prove novelty with 100% certainty. The novelty report lists every query and source used, so you can judge how thorough the search was and extend it.
- The agent also uses Anthropic's server-side `web_search`/`web_fetch` tools. Web searches are billed per use on top of tokens.
- If a safety classifier declines a request, it is retried on a fallback model (`fallbacks: "default"`).
