# Data guide

All files are CSV. Dates use the form `2025-04-08`. An empty field means that the value is not known.

**Coverage.** The last day is 2026-12-28. `manifest.json` has the first day, the last day and the number of rows of each file. It also has the version of the calculation (`recipe`), which is the same for all files. All values use daily returns.

**Reconstruction.** We calculated all values in December 2026, from past prices. Each value uses only prices up to its own day. But the source can correct old prices, so a value is not a record of what you could read on that day.

**Two measurements.** *Correlation* is the standard statistic. *Alignment* is the Aurspire measurement. Do not compare the numbers of one with the numbers of the other.

## annual_correlations.csv

| Column | Meaning |
| --- | --- |
| `year`, `symbol_a`, `symbol_b` | The year and the pair |
| `correlation` | Pearson correlation of the daily log returns, on days with a US session |
| `same_direction_share` | Part of the days on which both assets went up, or both went down |
| `observation_count`, `start_date`, `end_date` | The days in the calculation |
| `partial_year` | `True` if the year is not complete |

## rolling_correlations.csv

One row for each session. Each column is a pair, for example `BTC-USD_SPY`. The value is the correlation of the last 60 daily returns.

## relationship_history.csv

| Column | Meaning |
| --- | --- |
| `session`, `symbol_a`, `symbol_b` | The day and the pair |
| `alignment` | How the two assets move together now, from −1 to 1 |
| `usual_alignment` | What was normal for this pair before this day |
| `alignment_difference` | `alignment` minus `usual_alignment` |
| `rarity` | Position of the alignment among its last 365 values. 0 = lowest, 1 = highest |
| `classification` | `more_aligned_than_usual`: rarity of 0.95 or more. `less_aligned_than_usual`: 0.05 or less. `usual`: between them. `too_early_to_compare`: see below |
| `since` | First day of the unusual period, if the day is unusual |

**Too early to compare.** The first 180 days of each pair have an alignment, but nothing to compare it with. Aurspire must first see enough days to know what is usual for the pair. For these days, `usual_alignment`, `alignment_difference` and `rarity` are empty, and `classification` is `too_early_to_compare`. The value itself is correct. Bitcoin pairs have a comparison from 2016-07-08, and the other pairs from 2015-10-22.

## relationship_events.csv

One row for each unusual period of a pair.

| Column | Meaning |
| --- | --- |
| `classification` | The type of change |
| `start_date`, `end_date` | First and last unusual day |
| `duration_sessions` | Sessions from the first to the last day |
| `unusual_sessions` | Sessions in this period that were unusual |
| `maximum_deviation` | The largest `alignment_difference` |
| `ongoing` | `True` if the period can continue after the last day in the data |

**Rule:** one or two usual sessions between unusual sessions do not end a period. A missing session always ends it. The days in one period are not independent events.

## historical_drawdowns.csv

One row for each decline of SPY of 10% or more, from its highest close to its lowest close before the next high. The study starts in 2015.

| Column | Meaning |
| --- | --- |
| `period`, `peak_date`, `trough_date` | The decline |
| `SPY_return` to `UUP_return` | Change in percent between the two dates, without dividends |
| `sessions` | Sessions in the decline |
| `SPY_BTC_correlation_year_before` and similar | Correlation with SPY in the 250 sessions before the decline |
| `SPY_BTC_correlation_during` and similar | Correlation with SPY in the decline |
| `recovered_date` | First day with a new high. Empty if there was none |

## asset_behavior.csv

| Column | Meaning |
| --- | --- |
| `session`, `symbol`, `direction` | The day, the asset, and up or down. Bitcoin also has weekends |
| `times_usual_size` | Size of the move. 1 = a typical move of this asset, 2 = two times as large |
| `move_rarity` | Position of this size among earlier moves. 1 = the largest |
| `classification` | `ordinary`, `new_information` (the move itself was unusual), `continued_filter_movement` (an effect of earlier moves that continues) or `reference_too_short` |
| `movement_rarity` | Position of the movement of the last days among earlier values |

## market_breadth.csv

Counts for two larger lists: 41 US stocks and funds, and 12 cryptocurrencies. The file starts in 2022. It has counts and averages only, and no names.

| Column | Meaning |
| --- | --- |
| `asset_group`, `assets` | The list, and the number of assets with data |
| `closed_up`, `closed_down` | Assets that went up or down |
| `unusual_moves` | Assets with an unusual move |
| `unusual_moves_expected_by_chance` | Number that you can expect on an ordinary day |
| `mean_alignment`, `usual_alignment` | Average of all pairs in the list |

## Check the values

The files have no prices, because the prices belong to the source (Yahoo Finance). This script downloads prices to your computer for your own use. Then it calculates the yearly correlations and the declines again.

```bash
python examples/check_with_prices.py
```

```text
Checked 72 yearly correlations and 28 price changes against new prices.
All values agree.
```

You cannot calculate the alignment again with this repository.

## License

[LGPL 2.1](../LICENSE), as for the rest of this repository. Read the terms of the price source before you share its prices.
