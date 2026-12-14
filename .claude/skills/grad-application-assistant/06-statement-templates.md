# Statement Templates

Template file: `statements/statement_example.tex` (article class, 11pt, 1-inch margins, compiled with **lualatex**). Copy it to `statements/sop_<school>_<program>.tex` (or `ps_`, `rs_`). When the portal takes pasted text, also write `statements/sop_<school>_<program>.txt` with plain text (no LaTeX) so the applicant can paste it.

**Always answer the program's actual prompt.** Paste the prompt verbatim as a comment at the top of the file and check every clause is answered.

---

## Statement of Purpose (research-focused, US/Canada PhD default)

Target ~1000 words unless the program states otherwise.

1. **Opening + direction (1 paragraph, ~120 words).** Start with the research question or a concrete moment *from the research itself* (a result that did not fit, a design choice that mattered). End the paragraph with the direction: "I want to pursue a PhD in X focused on Y."
2. **Research experience (2-3 paragraphs, ~450 words).** One paragraph per major project, using the research-story unit from `03-writing-style.md`. Lead with the project closest to the program. Each paragraph ends with what it opened up, so the projects form a line, not a list.
3. **Why this program (1-2 paragraphs, ~250 words).** 2-3 named faculty, each with a specific verified connection (paper/project + what the applicant would bring or ask). Then 1-2 program resources (center, hospital partnership, dataset, course) that are real and relevant. Mention flexibility ("I would also be glad to work with...") so the SOP does not hang on one advisor.
4. **Goals + close (1 paragraph, ~100 words).** Concrete long-term goal; why this degree is the step to it. No thank-you, no pleading.

Optional short paragraph (2-3 sentences) for a gap or context the committee needs (e.g. a weak semester), only if it is not covered in the personal statement.

## Statement of Purpose (MS, coursework-heavy)
Same skeleton, but section 3 weighs courses, tracks, capstones and career outcomes more than faculty; still name 1-2 faculty if there is a thesis option.

## Personal / Diversity Statement (US)
Purpose: who you are, what shaped your path, and how you will contribute to the academic community (mentoring, outreach, broadening participation). Not a second SOP.
1. A specific experience or context that shaped your path (not a hardship inventory).
2. What you did with it: actions, not feelings (TA work, tutoring, community or volunteer projects, mentoring).
3. What you will do in the program community (concrete: mentoring programs, outreach groups that exist there, verified).
Length ~500-800 words or the stated limit. Map to the NSF-style "broader impacts" language where the prompt asks.

## Research Statement / Proposal (UK / Europe / some fellowships)
1. Title and one-paragraph summary
2. Background and gap (cite 3-6 real papers, verified)
3. Research questions / aims (2-3)
4. Methods and data (feasible ones; name the datasets)
5. Expected contribution and fit with the supervisor's group
6. Timeline (if asked)
7. References
Do not invent preliminary results. Frame aims as questions the applicant could plausibly start on.

## UK / Europe Personal Statement (MSc)
~500-700 words / 4000 chars: why this subject, academic preparation (modules, projects), relevant experience, why this university and course (named modules), career goals.

## Motivation letter (EU PhD positions)
One page, closer to a cover letter: the advertised project, why you fit its requirements point by point, what you would bring, availability. Use `06` structure with the project as the "posting"; echo-trap rules apply to the advertisement.

---

## Reuse across programs
The research section (part 2) can stay largely constant across programs; parts 1, 3 and 4 are rewritten for each. Keep a `statements/sop_core.md` with the strongest research paragraphs; tailored SOPs start from it. Never let a school's name or faculty survive into another school's SOP: grep before finalizing.
