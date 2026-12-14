# /funding - Find Fellowships, Scholarships and Fee Waivers

`$ARGUMENTS` (optional): a country, a named scholarship, or "waivers".

1. Read `12-funding.md`, CLAUDE.md (citizenship, targets, funding requirement), and `grad_tracker.csv`.
2. **Named scholarship:** fetch its official page (gate it), extract eligibility, deadline, coverage, documents, selection criteria, bonds/return requirements; check the applicant against each eligibility rule; report pass / check / fail with reasons.
3. **General search:** for each target country and the applicant's citizenship, search official sites for current-cycle awards; include program-internal fellowships with separate deadlines for programs in the tracker.
4. **Waivers:** for each US program in the tracker, find its fee-waiver policy and deadline on the official site.
5. Present the table from `12-funding.md`, sorted by deadline. Highlight anything closing within 60 days.
6. On the user's selection, add rows to `grad_tracker.csv` (`type=funding`, `status=shortlisted`) and offer to draft essays (scholarship criteria mapped paragraph by paragraph).
