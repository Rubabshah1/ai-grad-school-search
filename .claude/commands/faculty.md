# /faculty - Shortlist Potential Advisors

`$ARGUMENTS`: "<University> <Program>" or a tracker reference. Optionally a named professor to deep-dive.

## Step 1: Context
Load the program (cache or tracker). Read `02-research-profile.md` and `09-faculty-matching.md`. Check `faculty_research/` for cached entries within TTL.

## Step 2: Research
Dispatch `faculty-scout` (`subagent_type: faculty-scout`) with: the university, department(s) and affiliated units to cover, the applicant's research threads and projects (summarized from `02` and `01`), and the return format in its definition. For a single named professor, ask for a deep dive (5 recent papers, lab, students, accepting status).

## Step 3: Verify and present
- Spot-check at least one paper per recommended faculty member yourself (fetch the paper page). Drop anything you cannot verify.
- Present the ranked table and the suggested connection sentences.
- State the outreach norm for this program/country from `09-faculty-matching.md` and whether an email is advisable.

## Step 4: Record
- Write each person to `faculty_research/<university>-<lastname>.json`.
- Append to `faculty_tracker.csv`: `university,program,name,title,fit,accepting,recent_paper,connection,outreach_status,email_file,last_contact,notes` (`outreach_status=not_contacted`).
- Update the program row in `grad_tracker.csv` (`faculty` column: semicolon-separated names).
