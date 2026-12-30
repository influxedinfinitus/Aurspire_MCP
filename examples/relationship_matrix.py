"""Show all six relationships on one date.

python examples/relationship_matrix.py --date 2025-04-08
"""
import argparse

from market import CALCULATED, LABELS, load, session, show

p = argparse.ArgumentParser(description="Show all six relationships on one date.")
p.add_argument("--date", help="for example 2025-04-08 (default: the last session)")
q = p.parse_args()
h = load("relationship_history.csv")
at = session(h.session.unique(), q.date) if q.date else h.session.max()
t = h[h.session == at]
print(f"Relationships on {at}. 1 = same direction, 0 = no relation, -1 = opposite direction.")
show(t.assign(pair=t.symbol_a+" / "+t.symbol_b, status=t.classification.map(LABELS))[["pair", "alignment", "usual_alignment", "status", "since"]].rename(columns=dict(usual_alignment="usual", since="unusual since")))
if len(t) < 6:
    print(f"Only {len(t)} of 6 pairs have data on this date. The Bitcoin pairs start on {h[h.symbol_a == 'BTC-USD'].session.min()}.")
print(f"\nMethod: Aurspire alignment of returns.\n{CALCULATED}")
