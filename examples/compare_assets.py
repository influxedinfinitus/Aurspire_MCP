"""Compare two assets: each year, the last session, and the number of unusual periods.

python examples/compare_assets.py BTC-USD GLD
"""
import argparse

from market import CALCULATED, LABELS, load, of, pair, show

p = argparse.ArgumentParser(description="Compare two assets.")
p.add_argument("symbols", nargs=2, metavar="SYMBOL", help="BTC-USD, SPY, GLD or UUP")
a, b = pair(*p.parse_args().symbols)
y, h, e = (of(load(f), a, b) for f in ("annual_correlations.csv", "relationship_history.csv", "relationship_events.csv"))
print(f"{a} and {b}\n\nCorrelation of daily returns, by year:")
t = y[["year", "correlation", "observation_count"]].copy()
t["same direction"] = (100*y.same_direction_share).round().astype(int).astype(str)+"%"
show(t.rename(columns=dict(observation_count="days")))
now = h.iloc[-1]
print(f"\nLast session, {now.session}: alignment {now.alignment:.2f}, usual {now.usual_alignment:.2f}. This is {LABELS[now.classification]}.")
closer = e.classification == "more_aligned_than_usual"
print(f"Unusual periods since {e.start_date.min()}: {closer.sum()} closer, {(~closer).sum()} less close or more opposite.")
print(f"\nThe yearly values are correlations. The last session uses the Aurspire alignment. Do not mix the two.\n{CALCULATED}")
