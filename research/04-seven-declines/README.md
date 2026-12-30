# What did other assets do when US stocks fell?

**Short answer:** It was different each time. Bitcoin went down in six of seven declines. Gold went up in three. The US dollar went up in five.

![Change of four assets in the seven declines of US stocks since 2015](chart.png)

| | |
| --- | --- |
| **Assets** | US stocks (`SPY`), Bitcoin (`BTC-USD`), gold (`GLD`) and the US dollar (`UUP`) |
| **Period** | The seven declines of `SPY` of 10% or more, 2015-01-02 to 2026-12-28 |
| **Method** | Change from the highest close of SPY to the lowest close before the next high |
| **Data** | [historical_drawdowns.csv](../../data/historical_drawdowns.csv), [relationship_history.csv](../../data/relationship_history.csv) |
| **Status** | Calculated in December 2026, from past prices (historical reconstruction) |

## Results

- **Bitcoin** went down more than US stocks in five declines, and about the same in 2020. In 2015 and 2016 it went up.
- **Gold** did not always protect. It lost 7% in 2022 and 11% in 2026.
- **The US dollar** gained most in 2022, with 18%.

### Why was gold different in 2022 and in 2025?

We can show what was different, but not the cause.

| | 2022 decline | 2025 decline |
| --- | --- | --- |
| US stocks | −25% | −19% |
| US dollar | +18% | −3% |
| Gold | −7% | +2% |
| Correlation of gold and the US dollar in that year | −0.52 | −0.42 |

In both years, gold and the US dollar moved in opposite directions. In 2022 the dollar became much stronger, and gold went down. In 2025 the dollar became weaker, and gold went up a little. This agrees with [their usual relation](../03-gold-and-the-us-dollar/README.md).

### Did the relationships change before the declines?

Yes, but that is not a sign. In all six declines that we can check, at least one pair was unusual in the 20 sessions before the high. But this is true for 99% of all periods of 20 sessions. So it does not tell that a decline comes.

## Limitations

- Seven declines are too few for a general rule.
- The dates come from the highest and the lowest close. Nobody knows these dates on the day itself.
- The changes do not have dividends or costs.

## Do it yourself

Run these commands in the main folder of the repository, after `pip install -r examples/requirements.txt`.

```bash
python examples/historical_drawdowns.py
```

```text
Change from the highest SPY close to the lowest close:
      peak     trough  SPY  BTC  GLD  UUP
2015-05-21 2016-02-11 -14% +61%  +3%  -1%
2018-01-26 2018-04-02 -10% -37%  -1%  +2%
2018-09-20 2018-12-24 -20% -37%  +5%  +3%
2020-02-19 2020-03-23 -34% -33%  -4%  +4%
2022-01-03 2022-10-12 -25% -59%  -7% +18%
2025-02-19 2025-04-08 -19% -21%  +2%  -3%
2026-10-06 2026-12-15 -12% -48% -11%  +5%

Correlation of daily returns with SPY, in the year before and during the decline:
      peak  BTC before  BTC during  GLD before  GLD during  UUP before  UUP during
2015-05-21           -       -0.01           -       -0.15           -        0.34
2018-01-26        0.05        0.25       -0.20        0.10        0.18       -0.26
2018-09-20        0.11        0.05        0.07       -0.24       -0.14        0.08
2020-02-19       -0.15        0.60       -0.31        0.00        0.08        0.62
2022-01-03        0.28        0.57        0.19        0.10       -0.27       -0.47
2025-02-19        0.38        0.22        0.25        0.28       -0.17        0.04
2026-10-06        0.48        0.52        0.34        0.53       -0.27        0.01

Method: closes of the source, without dividends. These are 7 declines. That is too few for a general rule.
```

```bash
python research/04-seven-declines/check.py
```

```text
Number of unusual pairs, of 6:
decline from  pairs unusual in the 20 sessions before  on the day of the high  on the day of the low
  2018-01-26                                        1                       0                      1
  2018-09-20                                        5                       2                      2
  2020-02-19                                        3                       2                      2
  2022-01-03                                        3                       0                      3
  2025-02-19                                        3                       2                      0
  2026-10-06                                        2                       1                      0

All 2614 sessions from 2016-08-04: at least one pair was unusual in 99% of all periods of 20 sessions. The average is 3.0 pairs.
```

This command draws all charts again:

```bash
python research/charts.py
```

[All research](../../README.md#1-explore-the-research) · [Data guide](../../data/README.md)
