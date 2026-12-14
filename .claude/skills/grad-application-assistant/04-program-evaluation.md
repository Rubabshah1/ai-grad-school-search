# Program Evaluation Framework

Score every program before drafting anything. The point is a balanced list: every application costs a fee, a tailored SOP, and a favor from each recommender.

## Hard gates (check first; any fail = stop or flag)
| Gate | Check |
|---|---|
| **Eligibility** | Degree background accepted (field, number of years); minimum GPA met; prerequisite courses |
| **English** | Test required? Minimum score? Waiver via English-medium instruction accepted? |
| **GRE** | Required / optional / not considered. If required and not taken, flag cost + timeline |
| **Deadline** | Still reachable with time for recommenders (>= 4 weeks) and tests (official scores take 1-3 weeks) |
| **Funding** | Matches the funding requirement in CLAUDE.md (e.g. "fully funded only" fails a self-funded MS) |
| **Visa** | Program leads to a study visa the applicant can get; note post-study work options |
| **Intake** | Program admits for the target intake |

## Scored dimensions (0-100 overall)
| Dimension | Weight | What earns points |
|---|---|---|
| **Research fit** | 30 | Program has active work in 2+ of the applicant's threads (`02-research-profile.md`) |
| **Faculty fit** | 25 | >= 2 current faculty with recent (last 3 years) work linked to the applicant's record; evidence they take students |
| **Admission competitiveness** | 15 | Applicant's record vs typical admits (see tiers). Higher score = more realistic, not more prestigious |
| **Funding & cost** | 15 | Guaranteed funding, stipend vs local cost of living, fee waiver availability |
| **Outcomes & environment** | 10 | Placement of graduates; cohort size; collaborations (hospitals, institutes); quality of advising signals |
| **Location & visa** | 5 | Visa ease, post-study work rights, cost of living, the applicant's own preferences |

## Tiers
Label each program and keep the list balanced (roughly 3 reach / 5 match / 3 safer):
- **Reach:** top-ranked, acceptance < ~10% for international applicants, or faculty fit dependent on one person
- **Match:** record is at or above typical admits; 2+ faculty fits
- **Safer:** record clearly above typical admits, or MS programs with large cohorts; still must pass the gates

Be honest about reach: a strong undergraduate record (high GPA, a few publications) is still a long shot at top-10 programs, which admit many applicants with first-author papers at top venues. Say so plainly.

## MS vs PhD advice
- PhD (US/Canada) is usually funded; MS usually is not. A strong-record applicant who needs funding should apply mainly to PhDs plus funded/scholarship-backed MS options.
- Europe: MSc often cheap (Germany, Nordics for some) or scholarship-backed; PhD is a salaried position applied to per project.
- Note MS-to-PhD pipelines where a program has them.

## Output format
```
## <University> — <Program> (<Degree>, <Country>)
Source: <program page URL> · guard: <posting_guard verdict>

### Gates
| Gate | Status | Detail |

### Fit
| Dimension | Score | Evidence |
Research fit ... /30
...
**Overall: NN/100 · Tier: reach|match|safer**

### Requirements & deadlines
- Deadline: YYYY-MM-DD (time zone) | Fee: | Waiver: |
- Documents: SOP (limit), PS (limit), CV, transcripts, N letters, tests, writing sample
- Short-answer prompts: (verbatim)

### Faculty to look at
(names only here; /faculty does the deep work)

### Recommendation
Apply / apply if X / skip — one paragraph.
```

## Research cache
Program research lives in `program_research/<normalized-name>.json` and faculty research in `faculty_research/<normalized-name>.json`.
- **Normalization:** lowercase; spaces and punctuation to `-`; collapse repeats; e.g. `cmu-computational-biology-phd`, `harvard-jane-doe`.
- **TTL:** 30 days. Deadlines and faculty-accepting-students status are re-verified on any use after 14 days.
- **Schema (program):**
```json
{
  "program": "", "university": "", "degree": "", "country": "",
  "url": "", "fetched_date": "YYYY-MM-DD",
  "deadline": "", "deadline_tz": "", "fee": "", "fee_waiver": "",
  "gre": "", "english": {"toefl_min": "", "ielts_min": "", "waiver": ""},
  "documents": [], "prompts": [], "letters": 3,
  "funding": "", "stipend": "", "faculty_candidates": [],
  "notes": "", "sources": []
}
```
- **Schema (faculty):** `{"name","university","department","url","fetched_date","current":true,"accepting":"yes|no|unknown","areas":[],"recent_papers":[{"title","venue","year","url"}],"connection_to_applicant":"","sources":[]}`
