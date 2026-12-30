# Did a mix of assets stay different in a decline?

**Short answer:** Not always. Bitcoin moved much closer to US stocks in 2020 and 2022, but not in 2018 or 2025. Gold stayed more different, with an exception in 2026.

![Correlation with US stocks in the year before each decline and in the decline](chart.png)

| | |
| --- | --- |
| **Assets** | Bitcoin (`BTC-USD`), gold (`GLD`) and the US dollar (`UUP`), each compared with US stocks (`SPY`) |
| **Period** | The seven declines of `SPY` of 10% or more since 2015 |
| **Method** | Correlation with SPY in the 250 sessions before the high, and in the decline |
| **Data** | [historical_drawdowns.csv](../../data/historical_drawdowns.csv), [relationship_history.csv](../../data/relationship_history.csv) |
| **Status** | Calculated in December 2026, from past prices (historical reconstruction) |

## Results

- **2020:** Bitcoin went from −0.15 to 0.60. The US dollar went from 0.08 to 0.62.
- **2022:** Bitcoin went from 0.28 to 0.57. The US dollar moved more in the opposite direction, from −0.27 to −0.47.
- **2025:** Bitcoin went from 0.38 to 0.22. It moved less like stocks on a typical day, but it still lost 21%.
- **2026:** gold went from 0.34 to 0.53, and it lost 11%.

A low correlation does not prevent a loss. And a mix that was different in a calm year can become less different in a decline.

### One example with more assets

![How seven assets moved with US stocks at the high in February 2025 and at the low in April 2025](../../images/before-after.png)

This picture uses the Aurspire alignment, and not the correlation. Between these two dates, US stocks fell by 19%. Six of the seven assets moved closer to stocks. Gold moved away from stocks. It is one example, and not a rule. The data of the four company stocks in this picture is not in this repository.

## Limitations

- The short declines have only 23 to 65 sessions. One large day can change such a correlation much.
- Most changes are not large compared with this uncertainty. The change of 2020 is the clearest.
- All seven declines are replays, also the last one. No decline was measured on the day itself.

## Do it yourself

Run these commands in the main folder of the repository, after `pip install -r examples/requirements.txt`.

```bash
python examples/historical_drawdowns.py
```

```bash
python examples/relationship_matrix.py --date 2025-04-08
```

```text
Relationships on 2025-04-08. 1 = same direction, 0 = no relation, -1 = opposite direction.
         pair  alignment  usual status unusual since
BTC-USD / SPY       0.13   0.31  usual             -
BTC-USD / GLD      -0.06   0.07  usual             -
BTC-USD / UUP      -0.05  -0.10  usual             -
    SPY / GLD       0.19   0.23  usual             -
    SPY / UUP      -0.04  -0.18  usual             -
    GLD / UUP      -0.35  -0.31  usual             -

Method: Aurspire alignment of returns.
Period calculated later from past prices (reconstructed).
```

This command draws all charts again:

```bash
python research/charts.py
```

[All research](../../README.md#1-explore-the-research) · [Data guide](../../data/README.md)
