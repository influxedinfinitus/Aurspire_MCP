"""Calculate the yearly correlations and the declines again from prices, and compare them with data/.

python examples/check_with_prices.py

This script needs the network. It downloads daily closes from Yahoo Finance to private/prices.csv on your computer, for your own use.
Git ignores this folder. Read the terms of the source before you share its prices.
"""
import json
import sys
from urllib.error import URLError
from urllib.request import Request, urlopen

import numpy as np
import pandas as pd

from market import DATA, SYMBOLS, load, of

FILE = DATA.parent/"private/prices.csv"


def download(symbol, last):
    start, end = (int(pd.Timestamp(t, tz="UTC").timestamp()) for t in ("2014-01-01", pd.Timestamp(last)+pd.Timedelta(days=1)))
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?period1={start}&period2={end}&interval=1d"
    with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
        x = json.load(r)["chart"]["result"][0]
    day = pd.to_datetime(x["timestamp"], unit="s", utc=True).tz_convert(x["meta"]["exchangeTimezoneName"]).strftime("%Y-%m-%d")
    return pd.Series(x["indicators"]["quote"][0]["close"], day, dtype=float).dropna().groupby(level=0).last()


y, falls = load("annual_correlations.csv"), load("historical_drawdowns.csv")
try:
    p = pd.DataFrame({s: download(s, y.end_date.max()) for s in SYMBOLS}).dropna()
except (URLError, KeyError, TypeError) as e:
    sys.exit(f"The download did not work: {e}. Try again later. The other scripts do not need it.")
FILE.parent.mkdir(exist_ok=True)
p.to_csv(FILE, index_label="session")
r = np.log(p).diff()
bad = [f"{x.year} {x.symbol_a} {x.symbol_b}" for x in y.itertuples()
       if abs(r[x.symbol_a][x.start_date:x.end_date].corr(r[x.symbol_b][x.start_date:x.end_date])-x.correlation) > .011]
for f in falls.itertuples():
    for s in SYMBOLS:
        if abs(100*(p[s][f.trough_date]/p[s][f.peak_date]-1)-getattr(f, s.split("-")[0]+"_return")) > .11:
            bad.append(f"{f.period} {s}")
print(f"Checked {len(y)} yearly correlations and {4*len(falls)} price changes against new prices.")
print("All values agree." if not bad else "Different (the source can correct old prices): "+", ".join(bad))
