# When did Bitcoin start to move like US stocks?

**Short answer:** In March 2020. From 2015 to 2019 there was almost no relation. Since 2020 the correlation was positive in each year, but it was not equally strong.

![Correlation of Bitcoin and US stocks from 2015 to 2026](chart.png)

| | |
| --- | --- |
| **Assets** | Bitcoin (`BTC-USD`) and US stocks (`SPY`) |
| **Period** | 2015-01-02 to 2026-12-28, on days with a US session |
| **Method** | Correlation of daily returns for each year, and for the last 60 sessions |
| **Data** | [annual_correlations.csv](../../data/annual_correlations.csv), [rolling_correlations.csv](../../data/rolling_correlations.csv), [relationship_events.csv](../../data/relationship_events.csv) |
| **Status** | Calculated in December 2026, from past prices (historical reconstruction) |

## Results

- **2015 to 2019:** the yearly correlation was between −0.12 and 0.08. That is almost no relation.
- **March 12, 2020:** the 60-day correlation went from 0.28 to 0.58 in one day. US stocks fell very fast in that month.
- **2022:** the strongest year, with 0.56.
- **2023:** much weaker again, with 0.15.
- **2024 to 2026:** 0.37, 0.42 and 0.47.
- Since 2015, both went in the same direction on 58% of the days in an average year.

The change was fast, and it was not complete or permanent. One very large day can change a 60-day correlation. But the yearly values also stayed higher after 2020.

## Limitations

- The data shows when the relation changed. It does not show why.
- A correlation of 0.47 is not a strong rule. On many days the two assets went in different directions.
- 2026 is not complete.

## Do it yourself

Run these commands in the main folder of the repository, after `pip install -r examples/requirements.txt`.

```bash
python examples/compare_assets.py BTC-USD SPY
```

```text
BTC-USD and SPY

Correlation of daily returns, by year:
 year  correlation  days same direction
 2015         0.06   252            48%
 2016        -0.03   252            47%
 2017         0.06   251            55%
 2018         0.08   251            51%
 2019        -0.12   252            54%
 2020         0.45   253            57%
 2021         0.26   252            58%
 2022         0.56   251            71%
 2023         0.15   250            62%
 2024         0.37   252            62%
 2025         0.42   250            64%
 2026         0.47   248            66%

Last session, 2026-12-28: alignment 0.37, usual 0.43. This is usual.
Unusual periods since 2016-07-14: 41 closer, 31 less close or more opposite.

The yearly values are correlations. The last session uses the Aurspire alignment. Do not mix the two.
Period calculated later from past prices (reconstructed).
```

```bash
python examples/relationship_history.py BTC-USD SPY --years 5
```

This command draws all charts again:

```bash
python research/charts.py
```

[All research](../../README.md#1-explore-the-research) · [Data guide](../../data/README.md)
