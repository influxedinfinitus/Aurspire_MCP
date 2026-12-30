"""Show how the relationship of two assets changed, and when it was unusual.

python examples/relationship_history.py BTC-USD SPY --years 5
python examples/relationship_history.py GLD UUP --start 2025-01-01 --end 2025-12-31
"""
import argparse
import sys

import pandas as pd

from market import CALCULATED, LABELS, day, load, of, pair, show

p = argparse.ArgumentParser(description="Show the history of one relationship.")
p.add_argument("symbols", nargs=2, metavar="SYMBOL", help="BTC-USD, SPY, GLD or UUP")
size = p.add_mutually_exclusive_group()
size.add_argument("--days", type=int, help="the last calendar days, for example 7, 30 or 90")
size.add_argument("--years", type=int, help="the last years, for example 1, 3 or 5")
p.add_argument("--start", help="first date, for example 2022-01-01")
p.add_argument("--end", help="last date")
p.add_argument("--rows", type=int, default=5, help="number of longest unusual periods to show (default 5)")
q = p.parse_args()
if (q.days or q.years) and q.start:
    sys.exit("Use --start, --days or --years. Do not use two of them.")
if any(n is not None and n < 1 for n in (q.days, q.years, q.rows)):
    sys.exit("--days, --years and --rows must be 1 or more.")
a, b = pair(*q.symbols)
h, e = of(load("relationship_history.csv"), a, b), of(load("relationship_events.csv"), a, b)
end = min(day(q.end), h.session.max()) if q.end else h.session.max()
back = pd.DateOffset(days=q.days) if q.days else pd.DateOffset(years=q.years) if q.years else None
start = (pd.Timestamp(end)-back).strftime("%Y-%m-%d") if back is not None else day(q.start) if q.start else h.session.min()
part = h[(h.session >= start) & (h.session <= end)]
if part.empty:
    sys.exit(f"There is no data from {start} to {end}. This pair has data from {h.session.min()} to {h.session.max()}.")
known = part[part.classification != "insufficient_history"]
print(f"{a} and {b}\nPeriod with data: {part.session.min()} to {part.session.max()}, {len(part)} sessions.")
if start < h.session.min():
    print(f"You asked for data from {start}. The data starts later.")
print(f"Alignment: average {part.alignment.mean():.2f}, lowest {part.alignment.min():.2f}, highest {part.alignment.max():.2f}.")
if len(known):
    share = known.classification.value_counts(normalize=True)
    for name in ("usual", "more_aligned_than_usual", "less_aligned_than_usual"):
        print(f"  {LABELS[name]}: {share.get(name, 0):.0%} of the sessions")
if len(known) < len(part):
    print(f"  {len(part)-len(known)} sessions do not have enough earlier history for a comparison.")
found = e[(e.end_date >= start) & (e.start_date <= end)]
print(f"\nSeparate unusual periods: {len(found)}."+(" The longest:" if len(found) else ""))
if len(found):
    t = found.sort_values(["duration_sessions", "start_date"], ascending=[False, True]).head(q.rows)
    show(t.assign(change=t.classification.map(LABELS))[["start_date", "end_date", "duration_sessions", "maximum_deviation", "change"]].rename(columns=dict(duration_sessions="sessions", maximum_deviation="largest gap")))
print(f"\nMethod: Aurspire alignment of returns, compared with the earlier history of this pair.\n{CALCULATED}")
