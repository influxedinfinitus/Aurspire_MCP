# Aurspire MCP

**Ask your AI app: do my assets still move together as they usually do?**

Aurspire compares each asset, and each pair of assets, with its own history. It covers US stocks and funds, gold, the US dollar and cryptocurrencies. Your app gets a plain answer with a date.

> **You:** Do gold and Bitcoin move as they usually do?
>
> **Aurspire:** No. They move together less than usual, since December 21, 2026.

*Real answer for December 24, 2026, without the numbers.*

## Connect

You need one address and a free account. You do not need an API key, and the access is read-only.

```text
https://www.aurspire.com/api/mcp
```

| App | Steps |
| --- | --- |
| **Claude** | Open Connectors. Select Add, then Add custom connector. Type the name Aurspire and paste the address. |
| **Claude Code** | Run the command below. Then type `/mcp` and select aurspire. |
| **ChatGPT** | You need a paid plan. In Settings, open Apps, then Advanced settings, and turn on Developer mode. Create an app, paste the address and select OAuth. |
| **Other apps** | Add a remote MCP server with this address. Select Streamable HTTP and OAuth. |

```bash
claude mcp add --transport http aurspire https://www.aurspire.com/api/mcp
```

Then sign in to Aurspire, select **Allow read access** and ask a question. The [setup page](https://www.aurspire.com/api#mcp) has pictures of each step.

## What it shows: the same assets, before and after

![How seven assets moved with US stocks at the high in February 2025 and at the low in April 2025](images/before-after.png)

Between these two dates, US stocks fell by 19%. We asked the same question for both days:

- **Six of the seven moved closer to stocks.** For JPMorgan and Exxon, Aurspire marked the link as unusually strong at the low.
- **Gold moved away from stocks.**

A list of different names can become less different when the market falls. A price chart does not show that directly.

*This is a replay that was calculated later from past prices. It describes one period and is not a rule.*

## What you can ask

| Question | What you get |
| --- | --- |
| Which of my holdings started to move together? | The pairs that changed, and since when |
| I want to add an asset. How does it behave with the rest? | Its link to each holding, compared with what is usual |
| Was this move large for this asset? | Ordinary or unusual, compared with its own past |
| Is it only this asset, or the full market? | How many assets are unusual on that day |
| What did it look like on an earlier date? | A replay of that day |

## How people can use it

1. **Look:** ask what changed in your list this week.
2. **Check:** see if the change is usual for these assets, and when it started.
3. **Decide:** review your strategy or your list yourself. Aurspire shows when to look, and not what to buy.

## From our research

- **Banks:** US stocks fell 10% or more seven times since 2015. Four large US banks fell more than the market on average, all seven times.
- **Bitcoin and gold:** in most years, they had almost no relation. In 2026 they moved much closer together, and then apart again.
- **Bitcoin score:** its large changes often come on days when Bitcoin moves more. They do not tell what comes next. See the [demo](https://github.com/influxedinfinitus/Aurspire-demo).

## Good to know

- A free account can read Bitcoin, SPY, GLD and UUP for the last 30 days. Other assets and older dates, such as the example above, need [Pro access](https://www.aurspire.com/pricing).
- The data is daily and comes after the close.
- Aurspire does not forecast prices, does not read news and cannot place an order.

For research only. Not financial advice.
