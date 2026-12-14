#!/usr/bin/env python3
"""Measure a statement against a program's limits, and check for cross-school leaks.

Counts the body text of a .tex statement (LaTeX commands and comments stripped),
a .md/.txt file, or a compiled .pdf (via pypdf or pdftotext).

Usage:
    python3 tools/statement_check.py statements/sop_x.tex --words 1000
    python3 tools/statement_check.py statements/answers_x.md --chars 1500
    python3 tools/statement_check.py statements/sop_x.pdf --pages 2
    python3 tools/statement_check.py statements/sop_x.tex --leak-check grad_tracker.csv --school "Carnegie Mellon University"
    python3 tools/statement_check.py statements/answers_x.md --sections   # count each "## " section separately

Exit status: 0 all checks pass, 1 a limit is exceeded or a leak is found, 2 usage/input error.
"""
from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path


def tex_body(src: str) -> str:
    # Drop header blocks the template marks as not counted (before comments are stripped).
    src = re.sub(r"%\s*BEGIN-NOCOUNT.*?%\s*END-NOCOUNT", "", src, flags=re.S)
    src = re.sub(r"(?<!\\)%.*", "", src)
    m = re.search(r"\\begin\{document\}(.*?)\\end\{document\}", src, re.S)
    body = m.group(1) if m else src
    # Commands whose argument is text: keep the argument.
    for _ in range(3):
        body = re.sub(r"\\(?:textbf|textit|emph|underline|textsc|section\*?|subsection\*?|paragraph\*?|href\{[^}]*\})\{([^{}]*)\}", r"\1", body)
    body = re.sub(r"\\(?:vspace|hspace|setlength|addtolength|label|ref|cite[tp]?)\*?(\[[^\]]*\])?\{[^}]*\}(\{[^}]*\})?", " ", body)
    body = re.sub(r"\\(?:begin|end)\{[^}]*\}", " ", body)
    body = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", body)
    body = body.replace("~", " ").replace("\\\\", " ")
    body = re.sub(r"[{}$]", "", body)
    body = body.replace("``", '"').replace("''", '"').replace("---", " ").replace("--", "-")
    body = re.sub(r"\\([&%#_])", r"\1", body)
    return re.sub(r"[ \t]+", " ", body).strip()


def pdf_text(path: Path) -> tuple[str, int]:
    try:
        from pypdf import PdfReader  # type: ignore

        r = PdfReader(str(path))
        return "\n".join((p.extract_text() or "") for p in r.pages), len(r.pages)
    except ImportError:
        pass
    try:
        out = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(path), "-"], capture_output=True, text=True, check=True).stdout
        pages = out.count("\f") or 1
        return out, pages
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("error: install pypdf (pip install pypdf) or poppler pdftotext to read PDFs", file=sys.stderr)
        sys.exit(2)


def count(text: str) -> tuple[int, int, int]:
    words = len(re.findall(r"\S+", text))
    chars = len(text)
    chars_nospace = len(re.sub(r"\s", "", text))
    return words, chars, chars_nospace


def main() -> int:
    ap = argparse.ArgumentParser(description="Measure a statement against limits.")
    ap.add_argument("file")
    ap.add_argument("--words", type=int)
    ap.add_argument("--chars", type=int, help="limit on characters including spaces")
    ap.add_argument("--pages", type=int, help="maximum pages (PDF only)")
    ap.add_argument("--sections", action="store_true", help="count each '## ' section of a .md separately")
    ap.add_argument("--leak-check", metavar="TRACKER_CSV", help="flag names of other universities from the tracker")
    ap.add_argument("--school", help="the university this file is for (excluded from the leak check)")
    a = ap.parse_args()

    p = Path(a.file)
    if not p.exists():
        print(f"error: {p} not found", file=sys.stderr)
        return 2
    ok = True
    pages = None
    if p.suffix == ".pdf":
        text, pages = pdf_text(p)
    elif p.suffix == ".tex":
        text = tex_body(p.read_text(encoding="utf-8"))
    else:
        text = p.read_text(encoding="utf-8")

    if a.sections and p.suffix in {".md", ".txt"}:
        parts = re.split(r"^##\s+(.*)$", text, flags=re.M)
        for i in range(1, len(parts), 2):
            title, body = parts[i].strip(), parts[i + 1]
            body = re.sub(r"^\s*(>|Limit:|Count:|Prompt:).*$", "", body, flags=re.M).strip()
            w, c, _ = count(body)
            print(f"[{title}] words={w} chars={c}")
    w, c, cns = count(text)
    print(f"{p}: words={w} chars={c} chars_no_spaces={cns}" + (f" pages={pages}" if pages is not None else ""))

    def check(name: str, value: int, limit: int | None) -> None:
        nonlocal ok
        if limit is None:
            return
        pct = 100 * value / limit
        flag = "PASS" if value <= limit else "FAIL"
        note = " (under 85% of limit: consider using more of the space)" if flag == "PASS" and pct < 85 and name != "pages" else ""
        print(f"  {flag} {name}: {value}/{limit} ({pct:.0f}%){note}")
        if value > limit:
            ok = False

    check("words", w, a.words)
    check("chars", c, a.chars)
    if a.pages is not None:
        if pages is None:
            print("  note: --pages needs the compiled .pdf", file=sys.stderr)
        else:
            check("pages", pages, a.pages)

    if a.leak_check:
        tp = Path(a.leak_check)
        if not tp.exists():
            print(f"error: {tp} not found", file=sys.stderr)
            return 2
        with tp.open(newline="", encoding="utf-8") as f:
            unis = {(r.get("university") or "").strip() for r in csv.DictReader(f)}
        unis.discard("")
        if a.school:
            unis.discard(a.school.strip())
        raw = p.read_text(encoding="utf-8", errors="ignore") if p.suffix != ".pdf" else text
        hits = sorted(u for u in unis if re.search(re.escape(u), raw, re.I))
        if hits:
            ok = False
            print("  FAIL leak: mentions other tracked universities: " + "; ".join(hits))
        else:
            print(f"  PASS leak: no other tracked university named ({len(unis)} checked)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
