# Application Forms and Short Answers

Portals (Slate, ApplyWeb, CollegeNET, UCAS, uni-assist, DreamApply) ask the same things in different words. Draft every free-text answer into `statements/answers_<school>_<program>.md` with the prompt verbatim, the limit, and the measured count.

## Common prompts and how to answer
| Prompt | Approach |
|---|---|
| **Research interests (short, 100-300 words)** | Compressed SOP part 1 + 3: direction, one evidence sentence, 2 faculty |
| **Faculty you'd like to work with** (dropdown/list) | Same faculty as the SOP, in the same order |
| **Why this program (250 words)** | Faculty + resources, no research recap |
| **Describe a research experience** | One research-story unit, the strongest project |
| **Challenges / adversity** | One specific situation, actions taken, what changed; no inventory |
| **Contributions to diversity / community** | Concrete acts (TA work, tutoring, community projects) and concrete plans |
| **Career goals** | Specific role + sector + why this degree is the step |
| **Anything else the committee should know** | Use only for real context (grading scale, a gap); otherwise leave blank |
| **Interdisciplinary background** | The bridge from `02-research-profile.md` |

## Mechanical fields (get these exactly right)
- **GPA:** report on the native scale (e.g. 3.6/4.00). Do not convert unless asked; if asked to convert, follow the program's rule exactly and note it.
- **Transcripts:** unofficial upload first; official copies (WES evaluation sometimes required for Canada/US) take weeks: flag early.
- **Course lists:** some portals want course code, title, grade; pull from `documents/transcripts/`, never from memory.
- **Publications field:** paste full citations from `01-applicant-profile.md`.
- **Recommender entry:** name, title, institution, email; entering them triggers the request email immediately, so enter only after the recommender has agreed (see `11-recommenders.md`).
- **Fee waiver:** request before submitting; many US schools have a form or an email process with an earlier deadline.

## Counting
Use `python3 tools/statement_check.py <file> --words N` or `--chars N`. Portals count differently (some count spaces, some strip line breaks); stay 2-3% under the limit to absorb differences.

Echo-trap rules (`10-echo-traps.md`) apply to every answer.
