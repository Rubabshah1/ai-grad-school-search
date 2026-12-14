# Recommenders

Letters often weigh as much as the SOP for PhD admissions. The best letter comes from someone who supervised the applicant's research and can compare them to other students.

## Choosing (usually 3)
Rank candidates by:
1. Supervised your research directly and can speak to independence, ideas, persistence (a research supervisor or lab PI is usually the strongest choice)
2. Supervised a substantive project with a result (thesis or final-year project supervisor, a co-author who supervised you)
3. Taught you in an advanced course where you were top of class, and knows you beyond the grade
Avoid: famous names who barely know you; employers with no research context (unless for an industry-oriented MS); family friends.

## Timeline
| When | What |
|---|---|
| 8-10 weeks before first deadline | Ask (in person or call if possible, then email). Ask "can you write a *strong* letter?" |
| On yes | Send the packet (below) |
| 6 weeks before | Enter them in portals (this sends the request links) |
| 2 weeks before each deadline | Gentle reminder with the list of pending schools |
| 3 days before | Final reminder for any unsubmitted |
| After decisions | Thank-you + tell them the outcome |

## Packet (`recommenders/<lastname>_packet.md`)
1. One-paragraph summary of what the applicant is applying for and why
2. Table of programs: school, program, deadline, submission method, whether a portal link has been sent
3. **What they can speak to**, specific to their interaction: the project, the applicant's specific contributions, a moment of independence or difficulty overcome, results. Facts only, from `01-applicant-profile.md`, so the letter writer can be concrete.
4. The applicant's research direction (from `02-research-profile.md`) so letters align with the SOP
5. Attachments: CV, draft SOP, transcript (unofficial)
6. Any program-specific forms or rating grids they will face

**Never draft the letter itself unless the recommender explicitly asks the applicant to.** If they do, draft honestly from facts in the profile and mark clearly as a draft for their edit.

## Tracking
`recommenders.csv`: one row per (recommender, program): `recommender,program,university,deadline,requested_date,portal_sent,submitted,reminder_dates,notes`. `/status` reads it.
