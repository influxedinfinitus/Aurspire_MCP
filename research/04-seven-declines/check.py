"""Did the relationships change before the declines? python research/04-seven-declines/check.py"""
from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"examples"))
from market import load, matrix, show  # noqa: E402

BEFORE = 20
c = matrix("classification")
c = c[(c != "too_early_to_compare").all(axis=1)]
odd = (c != "usual").astype(int)
recent = odd.rolling(BEFORE).max().dropna()  # 1 if a pair was unusual at least once in 20 sessions.
rows = []
for f in load("historical_drawdowns.csv").itertuples():
    if f.peak_date in recent.index:
        rows.append({"decline from": f.peak_date, "pairs unusual in the 20 sessions before": int(recent.loc[f.peak_date].sum()), "on the day of the high": int(odd.loc[f.peak_date].sum()), "on the day of the low": int(odd.loc[f.trough_date].sum())})
print("Number of unusual pairs, of 6:")
show(pd.DataFrame(rows))
n = recent.sum(axis=1)
print(f"\nAll {len(recent)} sessions from {recent.index[0]}: at least one pair was unusual in {(n > 0).mean():.0%} of all periods of 20 sessions. The average is {n.mean():.1f} pairs.")
