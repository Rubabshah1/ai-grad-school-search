#!/usr/bin/env python3
"""Write one read-only CSV per country from grad_tracker.csv (the master).

Usage: python3 tools/split_tracker.py
Output: trackers/grad_tracker_<country>.csv, sorted by intake then deadline.
Edit grad_tracker.csv, never the per-country files; rerun this after any change.
"""
import csv, os, re, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(root, "grad_tracker.csv")
out = os.path.join(root, "trackers")
os.makedirs(out, exist_ok=True)
with open(src, newline="") as f:
    r = csv.DictReader(f); cols = r.fieldnames; rows = list(r)
groups = {}
for row in rows:
    groups.setdefault(row["country"].strip() or "Unknown", []).append(row)
for old in os.listdir(out):
    if old.startswith("grad_tracker_") and old.endswith(".csv"):
        os.remove(os.path.join(out, old))
for country, rs in sorted(groups.items()):
    rs.sort(key=lambda x: (x["intake"], x["deadline"] or "9999"))
    slug = re.sub(r"[^a-z0-9]+", "_", country.lower()).strip("_")
    path = os.path.join(out, f"grad_tracker_{slug}.csv")
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rs)
    print(f"{path.replace(root + os.sep, '')}: {len(rs)} rows")
