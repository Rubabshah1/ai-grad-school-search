# /program - Evaluate One Program

`$ARGUMENTS`: a program URL, or "<University> <Program>".

## Step 0: Fetch
- URL: dispatch `program-fetcher` (`subagent_type: program-fetcher`) with the URL only.
- Name only: WebSearch for the program on the university's own domain, confirm the official page with the user if more than one matches, then dispatch `program-fetcher`.
- Pasted text: write it to `$SCRATCHPAD/program.txt`, run `python3 tools/posting_guard.py --in "$SCRATCHPAD/program.txt" --text --json`, use the cleaned text.
- If the gate verdict carries ⚠, show the findings and ask whether to continue.
- Check the cache `program_research/<normalized>.json` first; use it if within TTL (re-verify deadline after 14 days).

## Step 1: Quick faculty scan
WebSearch / fetch the department faculty and research-area pages (official domain only). Note 3-6 names whose areas plausibly match `02-research-profile.md`. Do not deep-dive (that is `/faculty`).

## Step 2: Evaluate
Read `04-program-evaluation.md`, `01-applicant-profile.md`, `02-research-profile.md` and CLAUDE.md's Application Targets. Produce the evaluation in the output format from `04`. Be direct about reach programs.

## Step 3: Record
- Write `program_research/<normalized>.json` (schema in `04`).
- Add or update the `grad_tracker.csv` row: `status=evaluated`, fit score, tier, deadline, fee, requirements summary, source URL.
- Ask: "Shall I shortlist faculty (`/faculty`) and draft the application (`/apply`)?"
