# Connect your AI app to Aurspire

The files in this repository are a snapshot. With a connection, your app can also read newer days.

You need one address and a free account. You do not need an API key. The access is read-only.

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

## What you can ask

| Question | What you get |
| --- | --- |
| Do gold and Bitcoin move as they usually do? | Their link now, compared with what is usual, and since when it changed |
| Was this move large for this asset? | Ordinary or unusual, compared with its own past |
| Is it only this asset, or the full market? | How many assets are unusual on that day |

## Limits

- A free account can read Bitcoin, SPY, GLD and UUP for the last 30 days. For older days, use the [data in this repository](../data/README.md). Other assets need [Pro access](https://www.aurspire.com/pricing).
- The data is daily and comes after the close.
- Aurspire does not forecast prices, does not read news and cannot place an order.
