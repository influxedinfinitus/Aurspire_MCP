# Do gold and the US dollar move in opposite directions?

**Short answer:** Yes, in each of the twelve years. It is the most stable relation of the six pairs. But it stopped for some weeks, four times.

![Correlation of gold and the US dollar from 2015 to 2026](chart.png)

| | |
| --- | --- |
| **Assets** | Gold (`GLD`) and the US dollar (`UUP`) |
| **Period** | 2015-01-02 to 2026-12-28, on days with a US session |
| **Method** | Correlation of daily returns for each year, and for the last 60 sessions |
| **Data** | [annual_correlations.csv](../../data/annual_correlations.csv), [rolling_correlations.csv](../../data/rolling_correlations.csv), [relationship_events.csv](../../data/relationship_events.csv) |
| **Status** | Calculated in December 2026, from past prices (historical reconstruction) |

## Results

- The yearly correlation was between −0.65 (2018) and −0.31 (2024). It was never positive.
- The 60-day correlation was above zero on only 3.5% of the days. That occurred in four periods: July to September 2016, June and July 2020, March to May 2022, and February 2025.
- In these periods, gold and the US dollar did not move in opposite directions.

A relation that is true for each year can be absent for weeks. That is why we also look at shorter periods.

## Limitations

- Gold has its price in US dollars. A part of this relation is therefore expected.
- `UUP` is a fund that follows the US dollar against six currencies. It is not the dollar against all currencies.
- 2026 is not complete.

## Do it yourself

Run these commands in the main folder of the repository, after `pip install -r examples/requirements.txt`.

```bash
python examples/compare_assets.py GLD UUP
```

```text
GLD and UUP

Correlation of daily returns, by year:
 year  correlation  days same direction
 2015        -0.36   252            32%
 2016        -0.37   252            33%
 2017        -0.56   251            27%
 2018        -0.65   251            21%
 2019        -0.47   252            31%
 2020        -0.35   253            38%
 2021        -0.51   252            31%
 2022        -0.52   251            33%
 2023        -0.45   250            28%
 2024        -0.31   252            38%
 2025        -0.42   250            34%
 2026        -0.41   248            32%

Last session, 2026-12-28: alignment -0.19, usual -0.40. This is usual.
Unusual periods since 2016-01-20: 34 closer, 41 less close or more opposite.

The yearly values are correlations. The last session uses the Aurspire alignment. Do not mix the two.
Period calculated later from past prices (reconstructed).
```

```bash
python examples/relationship_history.py GLD UUP --start 2022-01-01 --end 2022-12-31
```

This command draws all charts again:

```bash
python research/charts.py
```

[All research](../../README.md#1-explore-the-research) · [Data guide](../../data/README.md)
