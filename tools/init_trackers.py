#!/usr/bin/env python3
"""Create the empty tracker CSVs (header row only) if they don't exist yet.

Usage: python3 tools/init_trackers.py
The trackers hold your personal application data, so they are git-ignored and a fresh
clone starts without them. Existing files are never touched.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADERS = {
    "grad_tracker.csv": "added_date,type,university,program,degree,country,intake,tier,fit_score,status,deadline,"
                        "deadline_tz,fee,fee_waiver,gre,english,letters_required,faculty,sop_file,ps_file,"
                        "answers_file,cv_file,submitted_date,decision_date,funding_offer,source,notes",
    "faculty_tracker.csv": "university,program,name,title,fit,accepting,recent_paper,connection,outreach_status,"
                           "email_file,last_contact,notes",
    "recommenders.csv": "recommender,university,program,deadline,requested_date,portal_sent,submitted,"
                        "reminder_dates,notes",
}


def ensure() -> list[str]:
    made = []
    for name, header in HEADERS.items():
        p = ROOT / name
        if not p.exists():
            p.write_text(header + "\n", encoding="utf-8")
            made.append(name)
    return made


if __name__ == "__main__":
    made = ensure()
    print("created: " + ", ".join(made) if made else "all trackers already exist")
