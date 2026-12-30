# When has the market looked like this before?

**Short answer:** You can ask this for each day since October 2017. December 28, 2026 looked most like August 16, 2024. A similar day was not a useful forecast.

![The six relationships on December 28, 2026 and on August 16, 2024](latest.png)

| | |
| --- | --- |
| **Assets** | All six pairs of Bitcoin (`BTC-USD`), US stocks (`SPY`), gold (`GLD`) and the US dollar (`UUP`) |
| **Period** | 2015-10-20 to 2026-12-28, on days with a US session |
| **Method** | Average gap between the alignments of the six pairs on two dates |
| **Data** | [relationship_history.csv](../../data/relationship_history.csv), [rolling_correlations.csv](../../data/rolling_correlations.csv), [historical_drawdowns.csv](../../data/historical_drawdowns.csv) |
| **Status** | Calculated in December 2026, from past prices (historical reconstruction) |

## Results

**December 28, 2026.** On both days, Bitcoin and US stocks moved together, and gold and US stocks too. Gold and the US dollar moved a little in opposite directions. The largest difference is Bitcoin and the US dollar.

![The six relationships on October 12, 2022 and on October 8, 2020](2022-10-12.png)

**October 12, 2022**, the low of that decline. The most similar earlier date was October 8, 2020. But the difference is 0.10, so the two days are not very similar. No earlier day was closer. A search always finds a date, also when nothing is really similar. Look at the difference.

### How often do similar conditions occur?

Not often. For December 28, 2026, 2.3% of the earlier days have a difference below 0.10. For October 12, 2022, no day has.

## How the search works

1. Each day has six numbers: the alignment of each pair.
2. The difference of two days is the average gap of these six numbers. 0 = equal.
3. The search compares only days that are at least 250 sessions (about one year) before the date. So the two days do not use the same recent history, and the search never uses later days.
4. Two results are at least 60 sessions apart. So one period cannot give all results.

## Is the result useful?

We checked 90 dates, each with earlier days only.

| Check | Most similar day | Typical earlier day |
| --- | --- | --- |
| Difference of the 60-day correlations, which the search does not use | 0.19 | 0.29 |
| Difference 20 sessions later | 0.24 | 0.30 |

- **The search finds days that are really more similar.** A different measurement agrees in 91% of the cases.
- **The similarity becomes weaker with time.** After 20 sessions it is a small advantage.
- **It is not a forecast.** The change of US stocks after the similar day and after the real day had a correlation of 0.00.

The last check needs prices. Run `python examples/check_with_prices.py` first.

## Limitations

- Similar relationships do not mean similar prices, news or causes.
- Four assets do not show the entire market.
- The measure gives the same weight to all six pairs. The pairs are not independent, because each asset is in three pairs.
- The limits (250 and 60 sessions) are our choice. Other limits can give other dates.

## Do it yourself

Run these commands in the main folder of the repository, after `pip install -r examples/requirements.txt`.

```bash
python examples/find_similar_periods.py
```

```text
When did the four assets look as they did on 2026-12-28?
Compared: 2562 sessions from 2015-10-20 to 2025-12-26.

      date difference  sessions in a row below 0.10
2024-08-16       0.05                            10
2025-01-30       0.07                             6
2022-02-14       0.07                             5

Alignment of each pair:
               2026-12-28  2024-08-16  2025-01-30  2022-02-14
BTC-USD / SPY        0.37        0.44        0.42        0.36
BTC-USD / GLD        0.11        0.12        0.11        0.11
BTC-USD / UUP       -0.06        0.13       -0.11        0.04
SPY / GLD            0.33        0.32        0.24        0.21
SPY / UUP            0.00        0.02       -0.14       -0.06
GLD / UUP           -0.19       -0.20       -0.13       -0.31

For 2024-08-16, BTC-USD / GLD is the most similar and BTC-USD / UUP is the most different.
2022-02-14 was in the decline of US stocks from 2022-01-03 to 2022-10-12.
A typical earlier date has a difference of 0.25. 2.3% of the dates are below 0.10.

Similar does not mean that the same thing will follow. This is not a forecast and not a probability.
Period calculated later from past prices (reconstructed).
```

```bash
python examples/find_similar_periods.py --date 2022-10-12
```

```bash
python research/06-similar-periods/check.py
```

This command draws all charts again:

```bash
python research/charts.py
```

[All research](../../README.md#1-explore-the-research) · [Data guide](../../data/README.md)
