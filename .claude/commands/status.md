# /status - Deadline and Progress Dashboard

Run:
```bash
python3 tools/status.py
```
It reads `grad_tracker.csv` and `recommenders.csv` and prints upcoming deadlines, days left, per-program checklist state, and letter status.

Then add judgment on top:
- Anything due in 14 days with missing pieces: name the exact next action (draft SOP, enter recommenders, send scores, pay or request waiver).
- Recommenders who need a reminder (deadline within 14 days, not submitted) -> offer `/recommenders remind`.
- Faculty emails sent > 14 days ago with no reply -> offer one follow-up via `/email`.
- List balance: count of reach / match / safer among active applications; warn if skewed.
- Total fees committed so far.

Keep it to one screen. End with the single most important thing to do today.
