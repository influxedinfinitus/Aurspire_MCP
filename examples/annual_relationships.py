"""Show the correlation of all six pairs for each year.

python examples/annual_relationships.py
"""
from market import PAIRS, load

y = load("annual_correlations.csv")
y["pair"] = y.symbol_a+" / "+y.symbol_b
table = y.pivot(index="year", columns="pair", values="correlation")[[f"{a} / {b}" for a, b in PAIRS]]
table.columns = [c.replace("-USD", "") for c in table.columns]
print("Correlation of daily returns, by year. 1 = same direction, 0 = no relation, -1 = opposite direction.")
print(table.rename_axis(None).to_string(float_format="%.2f"))
part = y[y.partial_year].end_date
if len(part):
    print(f"\n{part.iloc[0][:4]} is not complete. It ends on {part.max()}.")
print("Method: Pearson correlation of daily log returns on US sessions. This is not the Aurspire alignment.")
