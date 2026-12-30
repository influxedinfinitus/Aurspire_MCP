# The six relationships

This page has the three pairs without a report of their own. The other pairs have one:

- [Bitcoin and US stocks](../01-bitcoin-and-us-stocks/README.md)
- [Bitcoin and gold](../02-bitcoin-and-gold/README.md)
- [Gold and the US dollar](../03-gold-and-the-us-dollar/README.md)

![Correlation of six pairs of assets for each year from 2015 to 2026](all-pairs.png)

**Period:** 2015-01-02 to 2026-12-28, on days with a US session. 2026 is not complete.

**Method:** correlation of daily returns, for each year and for the last 60 sessions.

**Data:** [annual_correlations.csv](../../data/annual_correlations.csv), [rolling_correlations.csv](../../data/rolling_correlations.csv). Calculated in December 2026, from past prices.

## Bitcoin and the US dollar

![Correlation of Bitcoin and the US dollar from 2015 to 2026](bitcoin-and-the-us-dollar.png)

**Almost no relation in most years.** In 2022 they moved more in opposite directions, with −0.35. In the other years the value was between −0.17 and 0.06.

The low point of the 60-day correlation was −0.57 on November 2, 2022. In that year, the US dollar was much stronger and Bitcoin fell.

```bash
python examples/compare_assets.py BTC-USD UUP
```

## US stocks and gold

![Correlation of US stocks and gold from 2015 to 2026](us-stocks-and-gold.png)

**From 2015 to 2019 the yearly correlation was below zero. Since 2020 it was about zero or above.** The strongest year is 2026, with 0.40.

The 60-day correlation was 0.81 on June 24, 2026. That is the highest value since 2015. But the relation is not stable. In 2023 and 2025 the yearly value was almost zero.

```bash
python examples/compare_assets.py SPY GLD
```

## US stocks and the US dollar

![Correlation of US stocks and the US dollar from 2015 to 2026](us-stocks-and-the-us-dollar.png)

**No clear relation until 2020. Then opposite in most years.** The strongest year is 2022, with −0.53. In 2025 the value was a little above zero, with 0.10.

In March 2020 the two moved together for some weeks. The 60-day correlation was 0.61 on March 17, 2020.

```bash
python examples/compare_assets.py SPY UUP
```

## Limitations

- The data shows when a relation changed. It does not show why.
- One very large day can change a 60-day correlation much.
- Four assets are not the entire market.

[All research](../../README.md#1-explore-the-research) · [Data guide](../../data/README.md)
