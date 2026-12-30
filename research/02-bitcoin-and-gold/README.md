# Does Bitcoin move like gold?

**Short answer:** In most years, no. The yearly correlation was near zero in nine of the twelve years. It was higher in 2019, 2020 and 2026.

![Correlation of Bitcoin and gold from 2015 to 2026](chart.png)

| | |
| --- | --- |
| **Assets** | Bitcoin (`BTC-USD`) and gold (`GLD`) |
| **Period** | 2015-01-02 to 2026-12-28, on days with a US session |
| **Method** | Correlation of daily returns for each year, and for the last 60 sessions |
| **Data** | [annual_correlations.csv](../../data/annual_correlations.csv), [rolling_correlations.csv](../../data/rolling_correlations.csv), [relationship_events.csv](../../data/relationship_events.csv) |
| **Status** | Calculated in December 2026, from past prices (historical reconstruction) |

## Results

- **2015 to 2018, and 2021 to 2025:** the yearly correlation was between −0.05 and 0.14.
- **2020:** 0.30, the highest year. The 60-day correlation stayed above 0.40 from August to November.
- **2026:** 0.29. The 60-day correlation was above 0.40 from the end of June to the start of December. The highest value was 0.65 on August 28.
- **December 2026:** the relation became weaker again.

Some people call Bitcoin "digital gold". In this data, the two moved together only for some months, and then apart again.

## Limitations

- The data does not show why the relation changed.
- Two similar moves can have a third cause, for example the US dollar.
- 2026 is not complete.

## Do it yourself

Run these commands in the main folder of the repository, after `pip install -r examples/requirements.txt`.

```bash
python examples/compare_assets.py BTC-USD GLD
```

```text
BTC-USD and GLD

Correlation of daily returns, by year:
 year  correlation  days same direction
 2015        -0.02   252            54%
 2016         0.09   252            53%
 2017        -0.03   251            52%
 2018        -0.05   251            47%
 2019         0.22   252            56%
 2020         0.30   253            62%
 2021        -0.01   252            51%
 2022         0.14   251            56%
 2023         0.10   250            56%
 2024         0.08   252            57%
 2025         0.11   250            54%
 2026         0.29   248            60%

Last session, 2026-12-28: alignment 0.11, usual 0.28. This is usual.
Unusual periods since 2016-10-21: 35 closer, 35 less close or more opposite.

The yearly values are correlations. The last session uses the Aurspire alignment. Do not mix the two.
Period calculated later from past prices (reconstructed).
```

```bash
python examples/relationship_history.py BTC-USD GLD --start 2026-01-01
```

This command draws all charts again:

```bash
python research/charts.py
```

[All research](../../README.md#1-explore-the-research) · [Data guide](../../data/README.md)
