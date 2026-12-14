"""Capacity check for the research note: weekend hours vs. estimated issue hours.
Run: python analysis/capacity.py
"""
import datetime as dt

START = dt.date(2026, 12, 19)          # first Saturday
HOURS_PER_WEEKEND = 6                  # Sat + Sun, 1-4 pm
DEADLINE = dt.date(2027, 6, 30)        # submission target

# (milestone, issue, low, high) in working order
TASKS = [
    ("M1", 1, 3, 4), ("M1", 2, 2, 3), ("M1", 4, 3, 4), ("M1", 3, 10, 12), ("M1", 5, 2, 3), ("M1", 23, 4, 4),
    ("M2", 6, 6, 10), ("M2", 7, 8, 12), ("M2", 8, 3, 4), ("M2", 9, 3, 5), ("M2", 10, 2, 3),
    ("M3", 11, 8, 12), ("M3", 12, 12, 18), ("M3", 14, 5, 6),
    ("M4", 15, 10, 12),
    ("M5", 17, 5, 8),
    ("M6", 18, 18, 24), ("M6", 19, 6, 12),
    ("M7", 20, 5, 6),
]
DEFERRED = {13: "LTSA bylaws (H4)", 16: "Analysis H4", 21: "Research agent (ADK)"}

def weekend_of(hours):
    """Saturday of the weekend in which cumulative `hours` is reached."""
    n = -(-hours // HOURS_PER_WEEKEND)
    return START + dt.timedelta(days=7 * (n - 1))

def weekends_until(day):
    n, d = 0, START
    while d + dt.timedelta(days=1) <= day:
        n, d = n + 1, d + dt.timedelta(days=7)
    return n

lo = sum(t[2] for t in TASKS); hi = sum(t[3] for t in TASKS)
cap = weekends_until(DEADLINE) * HOURS_PER_WEEKEND
print(f"Research note: {lo}-{hi} h; available by {DEADLINE}: {cap} h at {HOURS_PER_WEEKEND} h/weekend")
print(f"Submission weekend: {weekend_of(lo)} (low) to {weekend_of(hi)} (high)")
print("Milestone finish (high estimate):")
cum = 0; last = {}
for m, i, a, b in TASKS:
    cum += b; last[m] = (cum, weekend_of(cum) + dt.timedelta(days=1))
for m, (c, d) in last.items():
    print(f"  {m}: {c} h cumulative, done by Sun {d}")
print("Deferred to paper #2:", ", ".join(f"#{k} {v}" for k, v in DEFERRED.items()))
