# Aurspire — Market Behavior Research

**When has the market looked like this before?**

Free financial market behavior datasets, research and experiments for investors, developers and AI agents.

## 1. Explore the research

![On December 28, 2026, Bitcoin, US stocks, gold and the US dollar moved together almost as they did on August 16, 2024](research/06-similar-periods/latest.png)

**On December 28, 2026, the market looked most like August 16, 2024.** We compared how Bitcoin, US stocks, gold and the US dollar moved together on more than 2,500 earlier days. A similar day does not tell what comes next. We [tested that](research/06-similar-periods/README.md).

| Question | Short answer |
| --- | --- |
| [When did Bitcoin start to move like stocks?](research/01-bitcoin-and-us-stocks/README.md) | In March 2020. Before, there was almost no relation. |
| [Does Bitcoin move like gold?](research/02-bitcoin-and-gold/README.md) | In most years, no. In 2026 they were closer for some months. |
| [Do gold and the US dollar move in opposite directions?](research/03-gold-and-the-us-dollar/README.md) | Yes, in each year since 2015. But not in each month. |
| [What did other assets do when US stocks fell?](research/04-seven-declines/README.md) | Gold went up in three of seven declines. Bitcoin went down in six. |
| [Did a mix of assets stay different in a decline?](research/05-diversification/README.md) | Not always. In 2020, Bitcoin changed from no relation to a strong one. |
| [When has the market looked like this before?](research/06-similar-periods/README.md) | You can ask this for each day since October 2017. |

Each page has the data, the script and the limits.

A separate experiment is the [Bitcoin instability score](https://github.com/influxedinfinitus/Aurspire-demo). It shows how unstable Bitcoin was, and it does not predict. It is a different measurement. Do not compare its numbers with the numbers here.

## 2. Explore asset relationships

![Correlation of six pairs of assets for each year from 2015 to 2026](research/relationships/all-pairs.png)

We use four assets: **Bitcoin** (`BTC-USD`), **US stocks** (`SPY`), **gold** (`GLD`) and **the US dollar** (`UUP`). They make six pairs.

| Pair | Yearly values from | Daily values from | Report |
| --- | --- | --- | --- |
| Bitcoin and US stocks | 2015-01-02 | 2015-10-20 | [Report](research/01-bitcoin-and-us-stocks/README.md) |
| Bitcoin and gold | 2015-01-02 | 2015-10-20 | [Report](research/02-bitcoin-and-gold/README.md) |
| Bitcoin and the US dollar | 2015-01-02 | 2015-10-20 | [Report](research/relationships/README.md#bitcoin-and-the-us-dollar) |
| US stocks and gold | 2015-01-02 | 2015-02-05 | [Report](research/relationships/README.md#us-stocks-and-gold) |
| US stocks and the US dollar | 2015-01-02 | 2015-02-05 | [Report](research/relationships/README.md#us-stocks-and-the-us-dollar) |
| Gold and the US dollar | 2015-01-02 | 2015-02-05 | [Report](research/03-gold-and-the-us-dollar/README.md) |

All values end on 2026-12-28. No session is missing between the first and the last day.

## 3. Download the data

| File | What it has |
| --- | --- |
| [annual_correlations.csv](data/annual_correlations.csv) | Correlation of each pair for each year |
| [rolling_correlations.csv](data/rolling_correlations.csv) | Correlation of the last 60 sessions, for each day |
| [relationship_history.csv](data/relationship_history.csv) | Alignment of each pair for each day, and if it was usual |
| [relationship_events.csv](data/relationship_events.csv) | Each period in which a pair was unusual, with start, end and length |
| [historical_drawdowns.csv](data/historical_drawdowns.csv) | The seven declines of US stocks of 10% or more since 2015 |
| [asset_behavior.csv](data/asset_behavior.csv) | How large each daily move was for this asset |
| [market_breadth.csv](data/market_breadth.csv) | How many assets of a larger list moved in an unusual way |
| [assets.csv](data/assets.csv) | The four assets and their coverage |

- **Columns:** the [data guide](data/README.md) explains each column.
- **Last day in the data:** 2026-12-28. This is a snapshot. It does not update each day.
- **License:** [LGPL 2.1](LICENSE), as for the rest of this repository.
- **Prices:** the files have measurements, and no source prices. You can [check the values with new prices](data/README.md#check-the-values).

## 4. Run an experiment

You need Python 3.9 or later. Download this repository and open its folder. Then install two packages:

```bash
pip install -r examples/requirements.txt
```

Ask when the market looked as it did on April 8, 2025, at the low of that decline:

```bash
python examples/find_similar_periods.py --date 2025-04-08
```

You get this result:

```text
When did the four assets look as they did on 2025-04-08?
Compared: 2130 sessions from 2015-10-20 to 2024-04-08.

      date difference  sessions in a row below 0.10
2018-06-20       0.05                             8
2021-01-27       0.06                             6
2024-02-12       0.08                             1

Alignment of each pair:
               2025-04-08  2018-06-20  2021-01-27  2024-02-12
BTC-USD / SPY        0.13        0.12        0.12        0.22
BTC-USD / GLD       -0.06        0.01       -0.03       -0.03
BTC-USD / UUP       -0.05        0.10        0.01       -0.12
SPY / GLD            0.19        0.17        0.25        0.26
SPY / UUP           -0.04       -0.10       -0.23       -0.24
GLD / UUP           -0.35       -0.33       -0.36       -0.38

For 2018-06-20, BTC-USD / SPY is the most similar and BTC-USD / UUP is the most different.
A typical earlier date has a difference of 0.21. 2.5% of the dates are below 0.10.

Similar does not mean that the same thing will follow. This is not a forecast and not a probability.
Period calculated later from past prices (reconstructed).
```

You need no account, and the scripts work without a network. More questions to try:

```bash
python examples/relationship_history.py BTC-USD SPY --years 5
```

```bash
python examples/compare_assets.py BTC-USD GLD
```

```bash
python examples/relationship_matrix.py --date 2025-04-08
```

```bash
python examples/historical_drawdowns.py
```

```bash
python examples/annual_relationships.py
```

## 5. Understand the measurements

| Word | Meaning |
| --- | --- |
| **Return** | The change of a price from one close to the next. |
| **Correlation** | How two assets moved together in one period. 1 = same direction, 0 = no relation, −1 = opposite direction. |
| **Alignment** | The Aurspire measurement of how two assets move together now. It has the same scale, but it is not a correlation. |
| **Usual alignment** | What is normal for this pair, from its own earlier history. |
| **Unusual movement** | A move that is large for this asset, compared with its own past. |
| **Relationship change** | The alignment of a pair is among the highest or lowest 5% of its last 365 values. |
| **Historical reference** | The earlier days that we compare a day with. It never has later days. |
| **Historical reconstruction** | A value for a past day that we calculated later, from past prices. All values here are reconstructions. |

## 6. Investigate with an AI agent

Give your AI app this repository, and ask for example:

- *"Read data/README.md. Then find the longest period in which gold and US stocks moved together more than usual."*
- *"Compare the relationships on 2022-10-12 and 2025-04-08. What was different?"*
- *"Which pair changed most often since 2020? Show the dates."*

You can also connect your app to Aurspire for newer days. [See how to connect](docs/connect.md).

## 7. Live research

For current market observations and personalized research, visit [Aurspire](https://www.aurspire.com/).

## 8. Limitations

- Four assets are not the entire market.
- The data shows what occurred. It does not show the cause, and it is not a forecast.
- All values are reconstructions. Nobody could read them on the day itself.
- Seven declines are too few for a general rule.
- Days that follow each other are not independent. One unusual period is one event, and not many.
- The source can correct old prices. Then small differences are possible.
- The Aurspire alignment is a result of our own calculation. You can check the correlations and declines yourself, but not the alignment.

For research only. Not financial advice.
