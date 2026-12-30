"""Check the search for similar periods.

python research/06-similar-periods/check.py

1. A different measurement: do the found dates also have similar 60-day correlations?
2. Later: is the relationship still similar 20 sessions after the two dates?
3. A forecast? Only if you ran examples/check_with_prices.py before: does SPY move the same way after the two dates?
"""
from pathlib import Path
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"examples"))
from find_similar_periods import BEFORE, similar  # noqa: E402
from market import DATA, load, matrix  # noqa: E402

STEP = 20
w = matrix()
x = w.to_numpy()
raw = load("rolling_correlations.csv").set_index("session").loc[w.index].to_numpy()
file = DATA.parent/"private/prices.csv"
spy = np.log(pd.read_csv(file, index_col=0).SPY.reindex(w.index)).to_numpy() if file.exists() else None
rows = []
for t in range(1000, len(w)-STEP, STEP):  # Dates that are 20 sessions apart. Each search uses earlier dates only.
    (i,), d = similar(w, t, 1)
    gap = lambda v, k: np.abs(v[:len(d)]-v[k]).mean(1)
    after = np.abs(x[STEP:len(d)+STEP]-x[t+STEP]).mean(1)
    rows.append((d[i], d.mean(), gap(raw, t)[i], gap(raw, t).mean(), after[i], after.mean(),
                 *((spy[i+STEP]-spy[i], spy[t+STEP]-spy[t]) if spy is not None else (0, 0))))
r = np.array(rows)
print(f"{len(r)} dates from {w.index[1000]} to {w.index[-STEP-1]}. Average difference of the most similar date and of a typical earlier date:")
for name, k in (("Alignment, used for the search", 0), ("60-day correlation, not used for the search", 2), ("Alignment 20 sessions later", 4)):
    print(f"  {name}: {r[:, k].mean():.2f} and {r[:, k+1].mean():.2f}. The similar date is closer in {np.mean(r[:, k] < r[:, k+1]):.0%} of the cases.")
if spy is None:
    print("The forecast check needs prices. Run python examples/check_with_prices.py first.")
else:
    print(f"  SPY change in the next 20 sessions, similar date and real date: correlation {np.corrcoef(r[:, 6], r[:, 7])[0, 1]:.2f}. This is no useful forecast.")
