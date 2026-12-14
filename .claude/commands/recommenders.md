# /recommenders - Plan, Brief and Track Letter Writers

`$ARGUMENTS`: empty (overview), "add <name>", "packet <name>", "remind", or "ask <name>".

Read `11-recommenders.md` first.

- **Overview (no args):** list recommenders from CLAUDE.md and `recommenders.csv`; for each, which programs, deadlines, portal-sent, submitted. Flag anything due within 14 days and unsubmitted. If fewer than 3 recommenders are set, advise on choosing (ranked by the criteria in `11`, using the supervisors in `01-applicant-profile.md`).
- **add <name>:** collect name, title, institution, email, relationship, what they supervised. Write to CLAUDE.md Recommenders and `01-applicant-profile.md` if new facts. Add rows to `recommenders.csv` for each program in `grad_tracker.csv` with status drafted or later.
- **ask <name>:** draft the request email to `emails/recommender_<lastname>_request.md` (asks whether they can write a strong letter, lists program count and first deadline, offers a packet). Never sends.
- **packet <name>:** write `recommenders/<lastname>_packet.md` per `11`, with the programs table pulled from `recommenders.csv` and `grad_tracker.csv`, and a "what you can speak to" section built only from facts tied to that recommender.
- **remind:** draft one consolidated reminder per recommender listing pending programs and deadlines (`emails/recommender_<lastname>_reminder_<date>.md`).

Never draft the letter itself unless the user says the recommender asked for a draft; then mark it clearly as a draft for the recommender's own revision.
