"""Files and helpers for the respond-to-reviewers skill (standard library only).

Layout of one round (papers/<slug>/revisions/roundN/):
    reviews/       the decision letter and reports as received (pasted text, PDF, …)
    submitted/     frozen copy of the version the reviewers saw (never edited; base for latexdiff)
    revised/       the revised manuscript: main.tex + sections/ + revision_macros.tex
                   main_marked.tex / main_clean.tex are thin wrappers that set the highlight style
    letter/        response_letter.tex, cover_letter.tex, macros.tex (the paper's notation)
    config.json    highlight style, journal, round
"""

from __future__ import annotations

import re

STYLES = ("reviewer", "yellow", "latexdiff")

REVISION_MACROS = r"""% Revision marks for the respond-to-reviewers skill. Do not edit by hand.
% Mark every change with the reviewer it answers (E = editor, R1, R2, ...) and label it with the comment ID:
%   \rev{R1}{new or rewritten text}\revlabel{R1.3}     inline text (wrap inline maths in braces: {$x$})
%   \begin{revblock}{R2} ... \end{revblock}\revlabel{R2.1}   new paragraphs, equations, figures, tables
%   \revdel{R1}{removed text}                           text removed (struck through when marked, absent when clean)
% \revstyle (set by main_marked.tex / main_clean.tex): clean | reviewer | yellow | lines (latexdiff mode)
\providecommand{\revstyle}{clean}
\makeatletter
\def\rev@clean{clean}\def\rev@yellow{yellow}\def\rev@lines{lines}
\definecolor{revE}{HTML}{7B3294}
\definecolor{revR1}{HTML}{0072B2}
\definecolor{revR2}{HTML}{D55E00}
\definecolor{revR3}{HTML}{009E73}
\definecolor{revR4}{HTML}{CC79A7}
\definecolor{revR5}{HTML}{E69F00}
\definecolor{revR6}{HTML}{56B4E9}
\ifx\revstyle\rev@clean
  \newcommand{\rev}[2]{#2}
  \newcommand{\revdel}[2]{}
  \newenvironment{revblock}[1]{}{}
  \newcommand{\revlabel}[1]{}
\else
  \usepackage{soul}
  \usepackage[mathlines]{lineno}
  \usepackage{tcolorbox}
  \tcbuselibrary{breakable}
  \AtBeginDocument{\linenumbers}
  \soulregister{\cite}{7}\soulregister{\ref}{7}\soulregister{\eqref}{7}\soulregister{\pageref}{7}
  \@ifpackageloaded{cleveref}{\soulregister{\cref}{7}\soulregister{\Cref}{7}}{}
  \ifx\revstyle\rev@lines   % latexdiff marks the changes; only line numbers and labels here
    \newcommand{\rev}[2]{#2}
    \newcommand{\revdel}[2]{}
    \newenvironment{revblock}[1]{}{}
  \else\ifx\revstyle\rev@yellow
    \sethlcolor{yellow}
    \newcommand{\rev}[2]{\hl{#2}}
    \newcommand{\revdel}[2]{\st{#2}}
    \newenvironment{revblock}[1]{\begin{tcolorbox}[breakable,colback=yellow!45,frame hidden,boxrule=0pt,
      left=1pt,right=1pt,top=1pt,bottom=1pt,arc=0pt]}{\end{tcolorbox}}
  \else
    \newcommand{\rev}[2]{\textcolor{rev#1}{#2}}
    \newcommand{\revdel}[2]{{\color{rev#1}\setstcolor{rev#1}\st{#2}}}
    \newenvironment{revblock}[1]{\par\color{rev#1}}{\par}
  \fi\fi
  \newcommand{\revlabel}[1]{\linelabel{line:#1}\label{loc:#1}}
\fi
\makeatother
"""

LETTER = r"""\documentclass[11pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[margin=2.4cm]{geometry}
\usepackage{amsmath,amssymb,mathtools,bm}
\usepackage{xcolor}
\usepackage{enumitem}
\usepackage{xr-hyper}
\usepackage[colorlinks=true,linkcolor=black,citecolor=black,urlcolor=blue!50!black]{hyperref}
\input{macros}
% Page, line and section numbers of the changes come from the compiled marked manuscript.
\IfFileExists{../revised/main_marked.aux}{\externaldocument[M-]{../revised/main_marked}}{}
\newcommand{\revloc}[1]{Sec.~\ref{M-loc:#1}, p.~\pageref{M-loc:#1}, line~\ref{M-line:#1}}
\newcommand{\meq}[1]{Eq.~(\ref{M-#1})}
\newcommand{\mfig}[1]{Fig.~\ref{M-#1}}

% Planning view (understanding, classification, suggestions) for the author; switch off for the final letter.
\newif\ifplanning \planningtrue
\definecolor{plan}{HTML}{6A6A6A}

\newcommand{\reviewer}[1]{\section*{#1}}
\newenvironment{rcomment}[1]{\par\medskip\noindent\textbf{Comment #1.}\ \itshape}{\par}
\newcommand{\understanding}[1]{\ifplanning\par\smallskip\noindent{\color{plan}\textbf{Understanding.}\ #1}\fi}
\newcommand{\classification}[1]{\ifplanning\par\noindent{\color{plan}\textbf{Classification.}\ #1}\fi}
\newenvironment{response}{\par\smallskip\noindent\textbf{Response.}\ }{\par}
\newenvironment{modification}{\par\smallskip\noindent\textbf{Modification.}\ }{\par}

\begin{document}
\noindent\textbf{Response to the reviewers}\\
Manuscript: TITLE (ID: MANUSCRIPT-ID), round ROUND\\[1em]

Dear Editor, dear Reviewers,

We thank the editor and the reviewers for their careful reading of our manuscript. Below, each comment is
reproduced in italics and followed by our response and the corresponding modification of the manuscript. Locations
refer to the marked revised manuscript (page, line, section). HIGHLIGHT-SENTENCE

\section*{Summary of the main changes}
\begin{itemize}[leftmargin=*]
  \item % one line per main change, with the comments it answers
\end{itemize}

% ---------------------------------------------------------------- comments
% For each comment (IDs: E.1, R1.1, R1.2, ... ; split compound comments as R1.3a, R1.3b):
% \begin{rcomment}{R1.1} verbatim comment \end{rcomment}
% \classification{major | minor; technical | clarification | presentation | editorial; accept | partly accept | respectfully disagree; same as R2.4 (if a duplicate)}
% \understanding{what the reviewer asks, in one or two lines}
% \begin{response} ... \end{response}
% \begin{modification} what changed and where (\revloc{R1.1}), with the new text quoted \end{modification}

\reviewer{Editor}

\reviewer{Reviewer 1}

\end{document}
"""

COVER = r"""\documentclass[11pt]{letter}
\usepackage[margin=2.5cm]{geometry}
\signature{CORRESPONDING AUTHOR\\ on behalf of all authors}
\begin{document}
\begin{letter}{The Editor\\ JOURNAL}
\opening{Dear Editor,}

We are pleased to submit the revised version of our manuscript ``TITLE'' (ID: MANUSCRIPT-ID). We thank you and
the reviewers for the constructive reports. % Summarise in a few sentences what the revision achieves, the main
% changes (new analysis, figures, clarifications), and any point where we respectfully disagree, with the reason.

The response letter answers every comment point by point and gives the location of each change. We submit the
revised manuscript in a clean version and a marked version showing all changes.

\closing{Yours sincerely,}
\end{letter}
\end{document}
"""


def find_brace_group(text: str, start: int) -> int:
    """Index just after the brace group that opens at text[start] == '{'."""
    depth = 0
    for i in range(start, len(text)):
        c = text[i]
        if c == "\\":
            continue
        if c == "{" and (i == 0 or text[i - 1] != "\\"):
            depth += 1
        elif c == "}" and text[i - 1] != "\\":
            depth -= 1
            if depth == 0:
                return i + 1
    raise ValueError("unbalanced braces")


def accept_marks(tex: str) -> str:
    """Accept all revision marks of a previous round: keep new text, drop deletions, remove labels and blocks."""
    out, i = [], 0
    pat = re.compile(r"\\(rev|revdel|revlabel)(?![A-Za-z])")
    while True:
        m = pat.search(tex, i)
        if not m:
            out.append(tex[i:])
            break
        out.append(tex[i:m.start()])
        j = m.end()
        while j < len(tex) and tex[j].isspace():
            j += 1
        if m.group(1) == "revlabel":
            i = find_brace_group(tex, j)
            continue
        k = find_brace_group(tex, j)          # reviewer tag
        while k < len(tex) and tex[k].isspace():
            k += 1
        end = find_brace_group(tex, k)       # content
        if m.group(1) == "rev":
            out.append(tex[k + 1:end - 1])
        i = end
    text = "".join(out)
    text = re.sub(r"\\begin\{revblock\}\{[^}]*\}[ \t]*\n?", "", text)
    text = re.sub(r"\\end\{revblock\}[ \t]*\n?", "", text)
    return text


def count_letter(tex: str) -> dict:
    body = re.sub(r"(?<!\\)%.*", "", tex)
    comments = re.findall(r"\\begin\{rcomment\}\{([^}]+)\}", body)
    blocks = re.split(r"\\begin\{rcomment\}\{[^}]+\}", body)[1:]
    missing_resp, missing_mod = [], []
    for cid, blk in zip(comments, blocks):
        r = re.search(r"\\begin\{response\}(.*?)\\end\{response\}", blk, re.S)
        m = re.search(r"\\begin\{modification\}(.*?)\\end\{modification\}", blk, re.S)
        if not r or not r.group(1).strip():
            missing_resp.append(cid)
        if not m or not m.group(1).strip():
            missing_mod.append(cid)
    planning_on = "\\planningtrue" in body
    return {"comments": comments, "missing_response": missing_resp, "missing_modification": missing_mod,
            "planning_on": planning_on}
