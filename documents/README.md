# Documents

Your source materials. `/setup` reads everything here to build your profile. Nothing in this folder is committed (see `.gitignore`).

```
documents/
├── cv/               # Your current CV(s), PDF or .tex
├── transcripts/      # Unofficial transcripts, grading-scale explanation, English-medium instruction letter
├── test_scores/      # GRE / TOEFL / IELTS / Duolingo score reports
├── references/       # Any reference letters you have copies of (not confidential ones)
├── writing_samples/  # Papers, theses, reports a program may ask for
├── program_pages/    # Program pages saved by hand when Claude can't fetch them
│   └── <school>_<program>.txt
└── applications/     # Written by /apply, /interview, /outcome
    └── <school>_<program>/
        ├── program_page.md     # Cleaned program page as evaluated, with URL + date
        ├── checklist.md        # Documents, limits, letters, fee, tests
        ├── interview_prep.md
        ├── interview_notes.md
        └── outcome.md
```

Folder names for `<school>_<program>` are lowercase, `[a-z0-9-]` only, e.g. `toronto_cs-phd`.
