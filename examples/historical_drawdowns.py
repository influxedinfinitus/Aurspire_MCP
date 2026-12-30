"""Show what the four assets did each time US stocks fell 10% or more since 2015.

python examples/historical_drawdowns.py
"""
from market import load, show

d = load("historical_drawdowns.csv")
t = d[["peak_date", "trough_date", "SPY_return", "BTC_return", "GLD_return", "UUP_return"]].copy()
for c in t.columns[2:]:
    t[c] = t[c].map("{:+.0f}%".format)
print("Change from the highest SPY close to the lowest close:")
show(t.rename(columns=lambda c: c.replace("_return", "").replace("_date", "")))
print("\nCorrelation of daily returns with SPY, in the year before and during the decline:")
c = d[["peak_date"]].rename(columns=dict(peak_date="peak"))
for k in ("BTC", "GLD", "UUP"):
    c[k+" before"], c[k+" during"] = d[f"SPY_{k}_correlation_year_before"], d[f"SPY_{k}_correlation_during"]
show(c)
print(f"\nMethod: closes of the source, without dividends. These are {len(d)} declines. That is too few for a general rule.")
