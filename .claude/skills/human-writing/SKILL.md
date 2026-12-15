---
name: human-writing
description: Write and revise text so it carries none of the signs of AI writing catalogued by Wikipedia (WP:AISIGNS), and follows every writing rule the author has given. Use for all writing in this repository (papers, abstracts, response letters, cover letters, thesis chapters, reports and notes) and for replies to the author, and when the user asks to remove AI-sounding text, humanize, de-AI, or check a text for AI signs.
---

# Writing without the signs of AI

This skill has three parts: the catalogue of AI-writing signs from Wikipedia's "Signs of AI writing" page (read
December 2026), the author's own writing rules collected over all sessions, and a procedure with a checker. Every
text produced in this repository, and every reply to the author, avoids all of the signs in Part A and follows all of
the rules in Part B.

Wikipedia's caution applies: the signs are evidence, not proof, and no detector is reliable. The goal is not to fool a
detector but to write the way a careful scientist writes: specific, plain, sourced and honest about what is shown.

## Part A: Signs of AI writing, and what to write instead

### Content
1. **Undue emphasis on significance, legacy and broader trends.** "plays a crucial role", "represents a significant
   shift", "contributes to the broader …", "lasting impact", "enduring legacy", "transformative". Instead: state the
   specific effect and its size ("the drag falls by 40% when α_p drops from 50 to 5").
2. **Claims that a topic shaped discussions or debates** ("has sparked debate about X, Y and Z", "raises questions
   about …"). Instead: say what was found.
3. **Undue emphasis on notability, coverage and media attention**; stressing that sources "identify" or "report" a
   fact. Instead: state the fact and cite the source once.
4. **Superficial analysis in an "-ing" tail**: "…, highlighting the …", "…, underscoring …", "…, reflecting …",
   "…, ensuring …". Instead: end the sentence at the fact; give a consequence as its own claim with its evidence.
5. **Vague connection or association** ("is associated with", "in connection with", "linked to"). Instead: the actual
   relation (causes, equals, scales as, is bounded by, vanishes when).
6. **Vague attribution and overgeneralised opinion** ("researchers have noted", "it is widely believed", "many
   studies", "experts agree"), or one or two sources presented as a consensus. Instead: name the authors and cite
   them; claim a consensus only with several cited works.
7. **Outline-like "challenges and future prospects" formula** ("Despite these challenges, …", "faces challenges
   and opportunities", "continues to evolve", "paves the way", "opens new avenues"). Instead: concrete limitations
   and concrete next problems, each with its reason.
8. **"X and Y" headings such as "Awards and recognition"**, and headings that announce importance. Instead: headings
   that name the content.

### Language and grammar
9. **AI vocabulary.** Words overused by language models, era by era (taken literally; their synonyms are fine):
   - 2023–2024: additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate /
     intricacies, interplay, key (as an adjective of importance), landscape (figurative), meticulous(ly), pivotal,
     underscore, tapestry, testament, valuable, vibrant;
   - 2024–2025: align with, enhance, fostering, highlighting, showcasing;
   - 2025–2026: emphasizing, enhance, highlighting, showcasing;
   - 2026: challenge (as a noun of struggle), clearer, dependable, echoed, foster, leverage, matters, multifaceted,
     practical, prioritize, quietly, steady, universally;
   - also: seamless, holistic, groundbreaking, cutting-edge, game-changer, paradigm shift, realm, navigate, embark,
     unlock, elevate, empower, harness, robust framework, nuanced, noteworthy, notably.
   Grok-style pseudo-scientific overuse (causal, empirical, correlate) is avoided unless the word is literally meant.
10. **Avoiding "is" and "are"**: "serves as a", "stands as", "functions as", "marks the", "refers to", and marketing
    verbs (boasts, features, offers) where "has" fits. Instead: "is", "are", "has".
11. **Negative parallelisms**: "not only … but also …", "it is not X, it is Y", "no X, no Y, just Z", "Y rather than
    X" used for effect. Instead: state the positive claim.
12. **Rule of three**: lists of three adjectives or three short phrases used to sound complete. Instead: list exactly
    the items there are; two or four are fine.
13. **A title or list treated as a proper noun** in an opening sentence. Instead: start with the subject itself.
14. **Elegant variation** (calling one thing by several names to avoid repetition). Instead: one term for one thing,
    repeated as often as needed; this is also the house rule for symbols.
15. **Uniform rhythm**: sentences all inside a narrow 8–20 word band with heavy comma and period use. Instead: vary
    sentence length with the argument.

### Style
16. Title Case in section headings (use sentence case unless the journal requires otherwise).
17. Bold in running text, and inline-header lists ("**Term**: explanation"). Bold and italic are not used in prose
    at all (house rule).
18. Wrong heading levels; emoji in headings or lists; curly quotes (use LaTeX `` '' quotes and straight
    apostrophes).
19. Em dashes used for punch ("— a pivotal finding"). Instead: comma, colon, parentheses or a new sentence.

### Communication meant for a user, left in the text
20. Chatbot correspondence: "I hope this helps", "Certainly!", "Of course!", "You're absolutely right", "Would you
    like …", "Let me know", "Feel free to", "Here is a …", "Is there anything else".
21. Customer-service tone in letters and replies: "we have carefully reviewed", "we apologize for any inconvenience
    this may have caused", "please point out any remaining issues and we will resolve them". In a response letter,
    thank once and answer exactly what was asked.
22. Hedging disclaimers about sources and use: "X should be treated as … rather than …", "the available information
    does not establish …", "should not be confused with …", "it is important to note", "not publicly available",
    knowledge-cutoff statements. Instead: give a limitation once, with its reason, where it matters.
23. Phrasal templates and placeholders: "[insert …]", "xx-xx" dates, INSERT_URL, example.com, "[Your name]".
24. Editing instructions or annotations left in comments ("% add a source here", "% verify this").

### Markup and citations
25. Markdown in LaTeX (`**bold**`, `#` headings, backticks, `[text](url)`), exposed citation artefacts
    (contentReference, oaicite, ↩, utm_source=chatgpt.com, referrer=grok.com).
26. Citations that do not exist or do not support the sentence: broken links, DOIs that resolve to unrelated papers,
    book citations without pages, references listed but never cited. Here every reference comes from `rp.py addref`
    and is checked against its abstract.

### Reporting style (edit summaries, reports to the author, change logs)
27. Canned assurances of compliance ("revised for clarity and compliance with the style guide", "improved
    neutrality and sourcing").
28. Statements about what was preserved, retained or avoided ("while preserving the original meaning"), unless the
    author asked for that information.
29. Over-emphasis on citations ("added sourced content with independent reliable sources") and itemised parameter or
    template names. Instead: say plainly what changed and why, briefly.

### Historical signs, still avoided
30. Promotional, travel-brochure language; section-ending summaries and "Conclusion" paragraphs that restate;
    refusals and apologies; abrupt cut-offs; outdated access dates.

### What human writing looks like (to emulate)
Plain "is / has / there is" sentences; plain words (wrote, used, tried, moved, died, not authored, utilized,
attempted, relocated, passed away); definite statements where the evidence supports them ("the only", "the first");
honest qualifiers where it does not ("perhaps", "tends to"); a writer who can explain every editorial choice.

## Part B: The author's writing rules (all sessions)

These come from the author's instructions in earlier sessions; `docs/paper-standards.md` holds the details.
1. Write as a scientific paper, not a textbook: report and argue; build well-constructed sentences with logical
   connections (complex sentences where the logic is complex), with real variation in length.
2. Open every section with a strong paragraph on the question it answers and why it matters there; never list the
   section's contents.
3. Define every symbol at its first appearance, including familiar ones (p for pressure, t, ρ, μ, i, Re, ∇, d).
4. Spell out every acronym at its first use in the main text ("atomic force microscopy (AFM)").
5. Cite as a writer: "as shown by Faltas et al. [12]", "studied by Ochoa-Tapia and Whitaker [7]"; never "Ref. [12]",
   "in [12]" or a citation as the subject. One citation style and one cross-reference style throughout.
6. Use equation and figure references in the right amount: where their content is used, not decoratively.
7. No titled paragraphs and no fragmentation: one or two substantial paragraphs per topic, linked by transitions.
8. No bold or italic in the running text (not even "et al.").
9. No remark, lemma, proposition, theorem, definition or assumption environments or labels; say what is needed in
   prose and move heavy mathematics to an appendix.
10. No step carried by a word alone ("by symmetry", "by superposition", "can be expressed as", "it follows that",
    "clearly"): give the justification next to it, or state the step as an assumption.
11. Discuss results by their main points in flowing prose; new physical insights backed by well-established,
    verified references (blue in drafts).
12. Never justify a figure's behaviour without checking that the physics is right.
13. At most three subsections per section; six or seven sections in total; few appendices, mathematics only; never
    delete necessary mathematical working; appendices are referred to as "Appendix A".
14. Keep the Introduction as guide points for the authors to write (papers, not thesis chapters).
15. Humanize the English: the patterns of Part A never appear.

## Part C: Procedure

When writing or revising any text:
1. Write it following Parts A and B from the start.
2. Run `python3 scripts/rp.py aisigns <slug>` (add `--files <file>` for a letter, report or note; add `--all` to
   include the guide-point Introduction and Abstract). It lists every candidate by category with its location.
3. For each candidate, decide whether it is a real sign. Rewrite the real ones with the specific fact, the plain
   word, the named source, or nothing. Keep a word only when it is the precise term (an "interplay" of two named
   terms in an equation is still better said as the equation).
4. Re-run until no unjustified candidate remains, together with `rp.py lint` (house style).
5. Read the text aloud once: if a sentence could be pasted into a paper on a different topic unchanged, it is too
   generic; replace it with something only this paper can say.

Examples:
- "The permeable layer plays a crucial role in the dynamics, highlighting the intricate interplay between inertia
  and porosity." → "Near a permeable layer the in-phase drag falls by 40% at Wo = 2, because fluid escapes into the
  pores instead of being squeezed out of the gap (Fig. 4)."
- "Researchers have noted that the drag decreases." → "Faltas et al. [12] found the same decrease for a slip sphere
  in steady motion."
- "Despite these challenges, the method paves the way for future work." → "The reflection series diverges for gaps
  below 0.1 b; a bispherical formulation would remove this restriction."
