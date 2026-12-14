#!/usr/bin/env python3
"""Print a deadline and progress dashboard from grad_tracker.csv and recommenders.csv.

Usage:
    python3 tools/status.py [--today YYYY-MM-DD] [--all]

By default, only active rows are shown (not rejected/withdrawn/declined/accepted).
"""
from __future__ import annotations

import argparse
import csv
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKER = ROOT / "grad_tracker.csv"
RECS = ROOT / "recommenders.csv"
CLOSED = {"rejected", "withdrawn", "declined-offer", "accepted-offer", "skipped"}
DOC_COLS = ["sop_file", "ps_file", "answers_file", "cv_file"]


def parse_date(s: str) -> date | None:
    s = (s or "").strip()
    if not s:
        return None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%b %d %Y", "%d %b %Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return None


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD)")
    ap.add_argument("--all", action="store_true", help="include closed rows")
    args = ap.parse_args()
    today = parse_date(args.today) if args.today else date.today()

    rows = read_csv(TRACKER)
    recs = read_csv(RECS)
    if not rows:
        print("grad_tracker.csv has no rows yet. Run /scout or /program to add programs.")
        return 0

    active = [r for r in rows if args.all or r.get("status", "").strip() not in CLOSED]
    active.sort(key=lambda r: parse_date(r.get("deadline", "")) or date.max)

    print(f"Status as of {today.isoformat()}  ({len(active)} active of {len(rows)} rows)\n")
    hdr = f"{'Deadline':<11} {'Days':>5}  {'Tier':<6} {'Status':<14} {'Docs':<5} {'Letters':<8} Program"
    print(hdr)
    print("-" * len(hdr))
    tiers: dict[str, int] = {}
    fees = 0.0
    urgent = []
    for r in active:
        d = parse_date(r.get("deadline", ""))
        days = (d - today).days if d else None
        prog = f"{r.get('university', '').strip()} - {r.get('program', '').strip()}"
        docs_done = sum(1 for c in DOC_COLS if (r.get(c) or "").strip())
        docs_need = sum(1 for c in DOC_COLS if (r.get(c) or "").strip() or c in ("sop_file", "cv_file"))
        key = (r.get("university", "").strip().lower(), r.get("program", "").strip().lower())
        mine = [x for x in recs if (x.get("university", "").strip().lower(), x.get("program", "").strip().lower()) == key]
        sub = sum(1 for x in mine if (x.get("submitted") or "").strip().lower() in {"yes", "y", "true", "1"})
        need = int((r.get("letters_required") or "0").strip() or 0) or len(mine)
        letters = f"{sub}/{need}" if need else "-"
        tier = (r.get("tier") or "").strip() or "-"
        tiers[tier] = tiers.get(tier, 0) + 1
        try:
            fees += float((r.get("fee") or "0").replace("$", "").replace(",", "").split()[0] or 0)
        except (ValueError, IndexError):
            pass
        status = (r.get("status") or "").strip()
        print(f"{(d.isoformat() if d else '?'):<11} {(str(days) if days is not None else '?'):>5}  {tier:<6} {status:<14} {docs_done}/{docs_need:<3} {letters:<8} {prog}")
        if days is not None and 0 <= days <= 14 and status not in {"submitted", "interview", "admitted", "admitted-funded", "waitlisted"}:
            urgent.append((days, prog))
        if days is not None and days < 0 and status in {"shortlisted", "evaluated", "drafted"}:
            urgent.append((days, prog + " (DEADLINE PASSED, not submitted)"))

    print()
    print("Tier balance: " + ", ".join(f"{k}={v}" for k, v in sorted(tiers.items())))
    if fees:
        print(f"Application fees listed (numeric only, mixed currencies not converted): {fees:,.0f}")

    pending = [x for x in recs if (x.get("submitted") or "").strip().lower() not in {"yes", "y", "true", "1"}]
    due_soon = []
    for x in pending:
        d = parse_date(x.get("deadline", ""))
        if d and 0 <= (d - today).days <= 14:
            due_soon.append(f"{x.get('recommender', '?')} -> {x.get('university', '?')} {x.get('program', '')} ({(d - today).days}d)")
    if due_soon:
        print("\nLetters due within 14 days, not yet submitted:")
        for s in due_soon:
            print(f"  - {s}")
    if urgent:
        print("\nNeeds attention:")
        for days, prog in sorted(urgent):
            print(f"  - {prog}: {days} days")
    return 0


if __name__ == "__main__":
    sys.exit(main())
