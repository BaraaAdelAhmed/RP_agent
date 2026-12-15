"""Detect signs of AI-generated writing in a paper's prose (standard library only).

The catalogue follows Wikipedia's "Signs of AI writing" (WP:AISIGNS, read December 2026), adapted to scientific
papers, response letters and theses. Each check returns candidates with their location; the writer judges each one.
Mathematics, citations, labels and commands are removed before matching, so only the prose is checked.
"""

from __future__ import annotations

import re

from .texscan import TexLine

# Words that large language models overuse (WP:AIVOCAB), by era. Taken literally: synonyms are not flagged.
AI_VOCAB = {
    "2023-2024": ["additionally", "boasts", "bolstered", "crucial", "delve", "delves", "delving", "emphasizing",
                  "emphasising", "enduring", "garner", "garnered", "intricate", "intricacies", "interplay",
                  "landscape", "meticulous", "meticulously", "pivotal", "underscore", "underscores", "underscoring",
                  "tapestry", "testament", "vibrant"],
    "2024-2025": ["align with", "aligns with", "enhance", "enhances", "enhancing", "fostering", "foster", "fosters",
                  "highlighting", "showcasing", "showcase", "showcases"],
    "2026": ["clearer", "dependable", "echoed", "echoes", "leverage", "leverages", "leveraging", "multifaceted",
             "prioritize", "prioritise", "quietly", "universally", "seamless", "seamlessly", "holistic",
             "groundbreaking", "cutting-edge", "game-changer", "paradigm shift", "realm", "navigate", "navigating",
             "embark", "unlock", "unlocks", "elevate", "elevates", "empower", "empowers", "harness", "harnessing",
             "robust framework", "comprehensive framework", "nuanced", "noteworthy", "notably"],
}

PATTERNS: list[tuple[str, str, str]] = [
    # (category, regex on lower-cased prose, advice)
    ("significance puffery", r"\b(plays? an? (?:crucial|key|vital|pivotal|important|central|significant) role|"
     r"(?:represents?|marks?|signals?) a (?:significant|major|key|pivotal) (?:shift|step|milestone|advance)|"
     r"broader (?:trend|movement|context|implications?|significance)|lasting (?:impact|influence|legacy)|"
     r"enduring (?:relevance|legacy|impact)|transformative|far-reaching implications|"
     r"is (?:crucial|vital|essential|paramount) for|of paramount importance|cannot be overstated)",
     "state the specific effect and its size instead of asserting importance"),
    ("shaped discussions", r"\b(sparked|generated|fuel(?:s|led|ed)?|prompted|shaped|raises?d?) (?:a )?(?:broader )?"
     r"(?:debates?|discussions?|questions?|reflection|conversations?) (?:about|on|regarding)",
     "say what was found, not that it started a discussion"),
    ("superficial -ing tail", r",\s+(?:highlighting|underscoring|emphasizing|emphasising|showcasing|reflecting|"
     r"demonstrating|illustrating|signifying|reinforcing|cementing|solidifying|contributing to|paving the way|"
     r"further (?:enhancing|highlighting|underscoring)|ensuring|enabling|fostering)\b",
     "end the sentence at the fact, or give the consequence as its own claim with evidence"),
    ("vague association", r"\b(?:is|are|was|were|became|be|being) (?:closely )?(?:associated with|connected to|"
     r"linked to|tied to)\b|\bin connection with\b",
     "state the actual relation (causes, equals, scales as, is bounded by, …)"),
    ("vague attribution", r"\b(?:researchers|scholars|experts|studies|scientists|observers|critics|the literature) "
     r"(?:have |has )?(?:noted|suggested|shown|argued|observed|highlighted|emphasized|agree|believe|consider)\b|"
     r"\b(?:it is (?:widely|generally|commonly) (?:believed|accepted|known|recognized))|\bmany (?:studies|authors|"
     r"researchers) (?:have )?\b|\bwidely (?:regarded|recognized|considered)\b",
     "name the authors and cite them (\"as shown by Faltas et al. [12]\")"),
    ("challenges-and-future formula", r"\b(?:despite (?:these|its|the) (?:challenges|limitations)|"
     r"faces? (?:several |many |new |significant )?challenges|challenges and opportunities|"
     r"continues? to (?:evolve|thrive|grow)|the future of .{0,40} lies in|paves? the way|opens? (?:up )?new avenues|"
     r"promising avenue|exciting (?:opportunities|prospects|avenues))",
     "state concrete limitations and concrete next problems"),
    ("copula avoidance", r"\b(?:serves? as (?:a|an|the)|stands? as (?:a|an|the)|functions? as (?:a|an|the)|"
     r"acts? as a testament|refers to the)\b",
     "use \"is\" / \"are\" / \"has\""),
    ("marketing verb", r"\b(?:boasts?|features?|offers?) (?:a|an|the)? ?(?:unique|wide|rich|diverse|remarkable|"
     r"robust|powerful)\b",
     "use \"has\" or state the property plainly"),
    ("negative parallelism", r"\bnot (?:only|just|merely|simply) .{1,80}?\bbut (?:also )?|\bit(?:'s| is) not .{1,60}?"
     r"(?:,|;) it(?:'s| is)\b|\bno .{1,30}?, no .{1,30}?, just\b|\brather than (?:merely|simply|just)\b",
     "state the positive claim directly"),
    ("hedging disclaimer", r"\bshould (?:not|n't) be (?:confused|conflated) with\b|\bdoes not (?:by itself )?"
     r"(?:establish|prove|imply) (?:that|a)\b|\bshould be (?:treated|interpreted|read|viewed) as .{0,40}rather than\b|"
     r"\bit is (?:important|worth|crucial) (?:to note|noting|mentioning)\b|\bit should be noted\b|"
     r"\bimportantly,|\bnotably,|\binterestingly,",
     "remove the disclaimer; give the limitation once, with its reason, where it matters"),
    ("chatbot correspondence", r"\b(?:i hope this helps|certainly!|of course!|you'?re absolutely right|great question|"
     r"would you like|let me know|feel free to|is there anything else|here is a|here's a|as an ai|"
     r"i (?:have )?carefully reviewed|we have carefully reviewed|we apologi[sz]e for any inconvenience|"
     r"please (?:do not hesitate|point them out))",
     "remove: this is correspondence, not paper text"),
    ("summary/conclusion formula", r"^(?:in conclusion|in summary|to summarize|to sum up|overall|in essence|"
     r"ultimately|all in all),", "end the section on its last result; the Conclusion section does the summary"),
    ("filler transition", r"^(?:additionally|furthermore|moreover|consequently|notably|importantly|interestingly|"
     r"crucially|significantly),", "link sentences through their content, not through a stock transition"),
    ("stiff synonym", r"\b(?:utili[sz]e[sd]?|utili[sz]ation|commence[sd]?|facilitate[sd]?|endeavou?r(?:s|ed)?|"
     r"in order to|due to the fact that|a (?:wide|broad) (?:range|array|variety|spectrum) of|a myriad of|"
     r"a plethora of|plethora|in the realm of|in today'?s|ever-(?:evolving|changing|growing))\b",
     "use the plain word (use, start, help, try, to, because, many)"),
    ("knowledge-cutoff / source-gap note", r"\b(?:as of my (?:last|knowledge)|not (?:publicly )?(?:available|"
     r"documented) in (?:the )?(?:available|provided) sources|no (?:specific )?information (?:is )?available)\b",
     "delete; if data are missing, say which and why it does not affect the result"),
    ("placeholder", r"\[(?:insert|add|citation needed|todo|your|author name|journal)[^\]]*\]|\bxx(?:/|-)xx\b|"
     r"insert_[a-z_]+|example\.com|\blorem ipsum\b", "fill in or remove"),
]

TYPOGRAPHY = [
    ("em dash", r"—|(?<!-)---(?!-)", "use a comma, colon, parentheses or a new sentence"),
    ("curly quotes", r"[“”‘’]", "use LaTeX quotes `` '' and a straight apostrophe"),
    ("markdown in LaTeX", r"\*\*[^*]+\*\*|^#{1,4} |```|\[[^\]]+\]\(https?://", "use LaTeX markup"),
    ("emoji", r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", "remove"),
    ("chatbot citation artefact", r"contentReference\[|oaicite|utm_source=|referrer=grok|↩", "remove"),
]


def _prose(text: str) -> str:
    t = re.sub(r"(?<!\\)%.*", "", text)
    t = re.sub(r"\$[^$]*\$|\\\(.*?\\\)", " X ", t)
    t = re.sub(r"\\(?:cite\w*|onlinecite|c?ref|Cref|eqref|label|includegraphics|input|url|val[A-Za-z]+)\*?"
               r"(?:\[[^\]]*\])*(?:\{[^{}]*\})?", " ", t)
    t = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\[[^\]]*\])?(?:\{[^}]*\})?", " ", t)
    t = re.sub(r"\\(?:textbf|textit|emph|finding|rev|section|subsection|caption|item)\*?(?:\{[A-Za-z0-9]*\})?", " ", t)
    t = re.sub(r"\\[A-Za-z]+\*?", " ", t)
    t = t.replace("{", " ").replace("}", " ").replace("~", " ")
    return re.sub(r"[ \t]+", " ", t)


def _sentences(lines: list[TexLine]) -> list[tuple[str, str]]:
    """(location, sentence) for the prose, paragraph by paragraph."""
    out, buf, start = [], [], None
    for tl in lines + [TexLine("", 0, "", False)]:
        if tl.in_display:
            continue
        p = _prose(tl.text).strip()
        if not p or re.match(r"\s*\\(?:begin|end|section|subsection)", tl.text):
            if buf:
                para = " ".join(buf)
                for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(])", para):
                    if len(s.split()) > 2:
                        out.append((start, s.strip()))
            buf, start = [], None
            if not p:
                continue
        if start is None:
            start = f"{tl.file}:{tl.lineno}"
        buf.append(p)
    return out


def body_only(lines: list[TexLine]) -> list[TexLine]:
    """Drop the preamble (before \\begin{document}) and the author block, which are not prose."""
    out, in_body = [], not any("\\begin{document}" in tl.text for tl in lines)
    for tl in lines:
        if not in_body:
            in_body = "\\begin{document}" in tl.text
            continue
        if re.search(r"\\(?:author|affiliation|address|email|thanks|date|institute|orcid|title)\b", tl.text):
            continue
        out.append(tl)
    return out


def scan(lines: list[TexLine], skip_guide_points: bool = True) -> dict:
    """Return {category: [(location, matched text, sentence)]} plus densities."""
    lines = body_only(lines)
    sents = [(loc, s) for loc, s in _sentences(lines)
             if not (skip_guide_points and loc and ("introduction.tex" in loc or "abstract.tex" in loc)
                     and not loc.startswith("chapter/"))]
    found: dict[str, list[tuple[str, str, str]]] = {}
    words_total = sum(len(s.split()) for _, s in sents) or 1

    def add(cat, loc, m, s):
        found.setdefault(cat, []).append((loc, m, s[:160]))

    vocab_hits = 0
    for loc, s in sents:
        low = s.lower()
        for era, words in AI_VOCAB.items():
            for w in words:
                if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", low):
                    add(f"AI vocabulary ({era})", loc, w, s)
                    vocab_hits += 1
        for cat, rx, _ in PATTERNS:
            m = re.search(rx, low)
            if m:
                add(cat, loc, m.group(0), s)
        # rule of three: "a, b, and c" lists of short items, flagged when frequent
        if re.search(r"\b\w+(?: \w+)?, \w+(?: \w+)?,? and \w+(?: \w+)?\b", low) and len(s.split()) < 40:
            add("rule of three (check it is not padding)", loc, "X, Y and Z", s)
    raw = "\n".join(tl.text for tl in lines)
    for cat, rx, _ in TYPOGRAPHY:
        for tl in lines:
            m = re.search(rx, tl.text)
            if m and not tl.text.lstrip().startswith("%"):
                add(cat, f"{tl.file}:{tl.lineno}", m.group(0), tl.text.strip())
    # sentence-length uniformity (newer models keep sentences inside a narrow 8-20 word band)
    lengths = [len(s.split()) for _, s in sents]
    stats = {"sentences": len(lengths), "words": words_total,
             "ai_vocab_per_1000_words": round(1000 * vocab_hits / words_total, 1)}
    if len(lengths) > 20:
        band = sum(8 <= n <= 20 for n in lengths) / len(lengths)
        stats["share_8_to_20_words"] = round(band, 2)
        if band > 0.8:
            found.setdefault("uniform sentence length", []).append(
                ("(whole text)", f"{int(100 * band)}% of sentences are 8-20 words", "vary the rhythm"))
    return {"found": found, "stats": stats}


ADVICE = {cat: adv for cat, _, adv in PATTERNS + TYPOGRAPHY}
ADVICE["rule of three (check it is not padding)"] = "keep a list of three only when there really are three items"
ADVICE["uniform sentence length"] = "mix short and long sentences as the argument needs"
for era in AI_VOCAB:
    ADVICE[f"AI vocabulary ({era})"] = "replace with the plain, specific word (or delete)"
