# Academic CV Template

The master is `cv/cv_master.tex` (moderncv, banking style, compiled with **lualatex**). Tailored variants are `cv/cv_<school>_<program>.tex`.

## How an academic CV differs from an industry CV
- **Education first**, with GPA, honors, relevant coursework and FYP.
- **Research Experience** is its own section, above any other work. Each entry: lab, PI, dates, 2-4 bullets on what *you* did and what came of it.
- **Publications** in full citation format, applicant's name in bold, numbered, newest first. Separate "Under review" / "In preparation" only if real.
- **Teaching** as its own section.
- **No profile statement** by default (the SOP does that job). A one-line "Research interests" line under the header is fine.
- **References** list named referees (name, title, institution, email) when the program asks; otherwise omit the section.
- **Length:** 2 pages is normal for this record. Never pad to fill.

## Section order (default)
1. Research Interests (one line)
2. Education
3. Publications
4. Research Experience
5. Projects (selected)
6. Teaching Experience
7. Honors and Awards
8. Technical Skills
9. Test Scores (only if strong and the program wants them)
10. References (optional)

Move **Publications** below Research Experience for MS applications to programs that are coursework-focused.

## Tailoring per program (light touch)
- Rewrite the Research Interests line in the program's terms (hard keywords only, see `10-echo-traps.md`).
- Reorder bullets so the thread closest to the program leads.
- Add relevant coursework the program lists as prerequisite.
- Never change facts. Never add a section the record cannot fill.

## LaTeX rules
- `\needspace{5\baselineskip}` before every `\cventry` so no entry title is orphaned.
- Bold the applicant's name in publications: `\textbf{R. Shah}`.
- Keep URLs and email as literal text (portals and some readers extract text).
- Compile: `lualatex -interaction=nonstopmode cv_<school>_<program>.tex` from `cv/`, then inspect the PDF with Read.
- Verify: `python3 tools/verify_pdf.py cv/<file>.pdf --pages 2 --contains "<your email>"`.
