# /setup - Applicant Profile Onboarding

Fill every TODO in `CLAUDE.md` (Application Targets, Tests, Recommenders, Narrative, Constraints), `01-applicant-profile.md` and `02-research-profile.md`, so the rest of the workflow has real facts to draw on. Re-runnable: read before write; never overwrite confirmed content without asking.

`$ARGUMENTS`: empty for the full flow, or `--section targets|tests|research|recommenders|constraints` for one section.

## Step 0: Privacy check
Run `git remote get-url origin`. If it points at a public GitHub repo, warn that the profile files are tracked and personal; suggest a private repo. Wait for confirmation.

## Step 1: Read sources
Glob `documents/**/*`. Read CVs, transcripts, test score reports, reference letters, writing samples. List what was found and any conflicts between sources (dates, GPA) for the user to resolve. Never take facts from documents that are not the applicant's own (e.g. a saved program page).

## Step 2: Interview for what is missing
Ask in small batches (AskUserQuestion where options make sense, free text otherwise). Order:
1. **Targets:** degree (MS / PhD / both), fields, countries, intake, funding requirement, budget, number of applications.
2. **Tests:** GRE (taken? scores?), English test or English-medium-instruction waiver.
3. **Research depth** (the most important part, do not rush): for each project in `01`, ask what the applicant personally did, one decision they made and why, what was hard, what result, and what question it left open. Then draft 2-3 research threads and the connecting bridge for `02-research-profile.md` and have the applicant correct them in their own words.
4. **Long-term goal** and what they do NOT want to work on.
5. **Recommenders:** who supervised what; who has agreed.
6. **Personal statement material:** context, service, mentoring, outreach, challenges they are willing to write about (optional; never press).
7. **Constraints / deal-breakers.**

## Step 3: Write
Update `CLAUDE.md`, `01-applicant-profile.md`, `02-research-profile.md`. Update `cv/cv_master.tex` if new facts belong on the CV (new supervisor names, results), then compile it with lualatex and inspect the PDF.

## Step 4: Confirm
Summarize what was filled and what is still TODO. Suggest next: `/scout` to build the program list, `/funding` for scholarships with early deadlines, `/recommenders` to plan letters.
