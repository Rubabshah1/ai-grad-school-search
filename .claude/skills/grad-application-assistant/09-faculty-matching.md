# Faculty Matching and Outreach

For PhD applications, faculty fit is usually the single biggest controllable factor. For MS, it matters mainly for thesis tracks and RA funding.

## Finding candidates
1. Department faculty directory (fetch from the university's own domain).
2. Research-area pages, affiliated centers and institutes (e.g. a cancer center's computational group, an NLP lab).
3. Google Scholar / Semantic Scholar / DBLP / PubMed for **papers in the last 3 years**. Use the paper itself (abstract at least) to describe the work.
4. Cross-department: comp bio, biostatistics, biomedical informatics, and CS often share students. Check affiliate lists.
5. Check: listed as current faculty; not emeritus; "accepting students" notes on lab pages; recent student graduations (signals active advising); junior faculty (assistant professors) often have more openings.

## Scoring a faculty member
| Signal | Weight |
|---|---|
| Recent work directly linked to one of the applicant's threads | High |
| Methods the applicant has used or wants to learn | Medium |
| Accepting students / has funding (stated) | High if stated |
| Lab size and advising signals (student outcomes, lab page) | Medium |
| Only historic (>5 years) work in the area | Low: they may have moved on |

## Writing the connection
Format: **their work** (paper, year) -> **link to the applicant's work** -> **what the applicant would want to do / ask**.
Example shape (not facts): "Their 2025 paper on cell-to-cell variability in single-cell RNA-seq treats noise as signal, which is the question I ran into when building variability metrics from bulk data; I want to test whether those metrics hold at single-cell resolution."

## Outreach norms
| Context | Email before applying? |
|---|---|
| US CS/ML PhD (top programs) | Optional; many faculty say don't. Short email only with a real, specific question or if the lab page invites it. Never required |
| US biomedical / comp bio PhD (rotation-based) | Not expected; rotations pick advisors later |
| Canada PhD/thesis MS | **Often expected**: many programs need a supervisor to agree |
| UK / Europe / Australia PhD | **Expected** for self-proposed projects; for advertised projects, contact the named supervisor with questions |
| Germany / NL / Nordics PhD positions | Apply to the advertised position; a short question email is fine |
| Faculty page says "don't email" | Don't |

## Outreach email rules (`/email`)
- Subject: specific ("Prospective PhD student: transcriptional noise in single-cell data")
- 150-200 words. Paragraph 1: who you are + one-line record. Paragraph 2: the specific connection (one paper, real). Paragraph 3: the ask (are you taking students for Fall 2027? / one specific question). Attach CV.
- No mass-mail tells: no "Dear Professor" without name, no generic praise, no attachment of the SOP unless asked.
- One follow-up after ~2 weeks, then stop.
- Log every email in `faculty_tracker.csv` (status: drafted -> sent (by user) -> replied/no reply).
- Claude drafts only; the applicant sends.
