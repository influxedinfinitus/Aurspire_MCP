"""Find earlier dates when the four assets moved together in a similar way.

python examples/find_similar_periods.py --date 2025-04-08

Method: the alignment of the six pairs gives six numbers for each session. The difference between two dates is the average gap
of these six numbers. 0 = equal. Only dates that are at least 250 sessions (about one year) before the date are compared, so that the
two dates do not use the same recent history. Two results are at least 60 sessions apart, so that one period cannot give all results.
"""
import argparse
import sys

import numpy as np
import pandas as pd

from market import CALCULATED, load, matrix, session, show

BEFORE, APART, NEAR = 250, 60, .1


def differences(w, t):
    """Difference between session number t and each session that ends before its reference period."""
    x = w.to_numpy()
    return np.abs(x[:max(0, t-BEFORE)]-x[t]).mean(1)


def similar(w, t, count=3):
    """Numbers of the most similar sessions, at most one for each period, and all differences."""
    d, found = differences(w, t), []
    for i in np.argsort(d, kind="stable"):
        if len(found) == count:
            break
        if all(abs(i-j) >= APART for j in found):
            found.append(int(i))
    return found, d


def length(d, i, limit=NEAR):
    """Number of sessions in a row around session i with a difference below the limit."""
    if d[i] >= limit:
        return 0
    a = b = i
    while a > 0 and d[a-1] < limit:
        a -= 1
    while b < len(d)-1 and d[b+1] < limit:
        b += 1
    return b-a+1


def main():
    p = argparse.ArgumentParser(description="Find earlier dates with similar relationships.")
    p.add_argument("--date", help="for example 2025-04-08 (default: the last session)")
    p.add_argument("--count", type=int, default=3, help="number of dates (default 3)")
    q = p.parse_args()
    if q.count < 1:
        sys.exit("--count must be 1 or more.")
    w = matrix()
    at = session(w.index, q.date) if q.date else w.index[-1]
    t = w.index.get_loc(at)
    if t < BEFORE+250:
        sys.exit(f"{at} has less than one year of earlier dates for a comparison. Use a date from {w.index[BEFORE+250]}.")
    found, d = similar(w, t, q.count)
    print(f"When did the four assets look as they did on {at}?")
    print(f"Compared: {len(d)} sessions from {w.index[0]} to {w.index[len(d)-1]}.\n")
    show(pd.DataFrame([{"date": w.index[i], "difference": f"{d[i]:.2f}", "sessions in a row below 0.10": length(d, i)} for i in found]))
    table = w.iloc[[t, *found]].T
    print("\nAlignment of each pair:")
    print(table.rename_axis(None).rename_axis(None, axis=1).to_string(float_format="%.2f"))
    best = (table.iloc[:, 1]-table.iloc[:, 0]).abs()
    print(f"\nFor {w.index[found[0]]}, {best.idxmin()} is the most similar and {best.idxmax()} is the most different.")
    falls = load("historical_drawdowns.csv")
    for i in found:
        for f in falls.itertuples():
            if f.peak_date <= w.index[i] <= f.trough_date:
                print(f"{w.index[i]} was in the decline of US stocks from {f.peak_date} to {f.trough_date}.")
    print(f"A typical earlier date has a difference of {np.median(d):.2f}. {np.mean(d < NEAR):.1%} of the dates are below 0.10.")
    print(f"\nSimilar does not mean that the same thing will follow. This is not a forecast and not a probability.\n{CALCULATED}")


if __name__ == "__main__":
    main()
