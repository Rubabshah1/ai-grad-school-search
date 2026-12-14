# /scout - Find Programs and Build a Balanced List

`$ARGUMENTS` (optional): narrowing hints, e.g. "PhD comp bio Canada", "funded MS Europe", "add 3 safer options".

## Step 1: Read the targets
From CLAUDE.md (Application Targets, Constraints) and `02-research-profile.md`. If degree, field, countries or funding requirement are still TODO, ask for them first (one compact question set) and write the answers to CLAUDE.md.

## Step 2: Search
Use WebSearch to find candidate programs, mixing:
- Programs with strong groups in each research thread (search by topic + "PhD" + country, by lab, by recent papers of interest and where their authors are)
- Interdisciplinary homes: CS, Computational Biology, Bioinformatics, Biomedical Informatics, Biostatistics, Health Data Science, as the profile suggests
- Funded MS / scholarship-backed options if the funding requirement allows MS
- Programs from `grad_tracker.csv` are skipped (already known)

Aggregators and rankings (CSRankings, FindAPhD, Studyportals) are for discovery only; confirm each program on its official page.

## Step 3: Triage
For each candidate (aim for 15-25), a light check from the official page: degree, deadline, GRE, English, funding statement, 1-3 plausible faculty. Gate fetched pages with `tools/posting_guard.py`.
Score roughly with `04-program-evaluation.md` (gates + research/faculty fit) and assign a tier.

## Step 4: Present
A table sorted by tier then deadline:
| # | University | Program | Degree | Country | Deadline | Funding | GRE | Tier | Fit | Why (one line) |
Then a recommended list of ~10-12 with the reach/match/safer balance, plus estimated total application fees.

## Step 5: Record
Ask which to add. For each accepted, add a `grad_tracker.csv` row with `status=shortlisted`. Suggest running `/program` on each for the full evaluation.
