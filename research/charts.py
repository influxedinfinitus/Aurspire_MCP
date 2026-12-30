"""Draw all charts from data/. python research/charts.py"""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"examples"))
from find_similar_periods import similar  # noqa: E402
from market import PAIRS, load, matrix  # noqa: E402

BACK, INK, SOFT, LINE = "#f8fafc", "#1e293b", "#475569", "#cbd5e1"
UP, DOWN = "#087e7b", "#c45c34"
MAP = LinearSegmentedColormap.from_list("both", [DOWN, "#f1f5f9", UP])
NAME = {"BTC-USD": "Bitcoin", "SPY": "US stocks", "GLD": "Gold", "UUP": "US dollar"}
both = lambda a, b: f"{NAME[a]} and {NAME[b]}".replace("and US", "and the US").replace("and Gold", "and gold").replace("the US stocks", "US stocks")
NOTE = "Daily closes, {}. Calculated later from past prices."
plt.rcParams.update({"figure.facecolor": BACK, "axes.facecolor": BACK, "savefig.facecolor": BACK, "font.size": 11, "text.color": INK, "axes.edgecolor": LINE,
                     "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False, "axes.spines.right": False})


def save(fig, where, title, note, room=.09):
    """Title at the top left, the source and the method at the lower left, and a small attribution at the lower right."""
    h = fig.get_figheight()
    fig.text(.02, 1-.12/h, title, fontsize=14, weight="bold", va="top")
    fig.text(.02, .1/h, note, fontsize=8.5, color=SOFT)
    fig.text(.985, .1/h, "Aurspire", fontsize=8.5, color="#64748b", ha="right")
    fig.savefig(HERE/where, dpi=150)
    plt.close(fig)


def history(a, b, where, title):
    """The 60-day correlation and the correlation of each year."""
    y, r = load("annual_correlations.csv"), load("rolling_correlations.csv")
    y = y[(y.symbol_a == a) & (y.symbol_b == b)]
    fig, ax = plt.subplots(figsize=(9, 4.4))
    fig.subplots_adjust(left=.13, right=.98, top=.8, bottom=.17)
    ax.axhline(0, color="#64748b", lw=1)
    ax.plot(pd.to_datetime(r.session), r[f"{a}_{b}"], color="#94a3b8", lw=1.2)
    for x in y.itertuples():
        first, last = pd.Timestamp(f"{x.year}-01-06"), pd.Timestamp(f"{x.year}-12-26")
        ax.plot([first, last], [x.correlation]*2, color=UP if x.correlation >= 0 else DOWN, lw=4, solid_capstyle="round")
        ax.text(first+(last-first)/2, x.correlation+(.06 if x.correlation >= 0 else -.06), f"{x.correlation:.2f}", ha="center", va="bottom" if x.correlation >= 0 else "top",
                fontsize=9.5, weight="bold", bbox=dict(facecolor=BACK, edgecolor="none", alpha=.75, pad=.6))
    ax.set_ylim(-1, 1)
    ax.set_yticks([-1, -.5, 0, .5, 1], ["opposite  −1", "−0.5", "no relation  0", "0.5", "together  1"])
    ax.set_xlim(pd.Timestamp("2014-12-15"), pd.Timestamp("2027-01-15"))
    ax.grid(axis="y", color="#e2e8f0", lw=.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    fig.text(.02, 1-.47/4.4, "Thick line: correlation of the year. Thin line: correlation of the last 60 sessions.", fontsize=10, color=SOFT, va="top")
    save(fig, where, title, NOTE.format(f"{r.session.min()} to {r.session.max()}"))


def grid(table, where, title, sub, note, scale, text, size, marks=None):
    """A table with colors: green = up or together, orange = down or opposite."""
    fig, ax = plt.subplots(figsize=size)
    fig.subplots_adjust(left=.27, right=.98, top=1-(1.05+.22*max("\n" in c for c in table.columns.astype(str)))/size[1], bottom=.45/size[1])
    ax.imshow(table.to_numpy()/scale, cmap=MAP, vmin=-1, vmax=1, aspect="auto")
    for (i, j), v in np.ndenumerate(table.to_numpy()):
        ax.text(j, i, text(v) if np.isfinite(v) else "no data", ha="center", va="center", color="white" if abs(v/scale) > .62 else INK, fontsize=10.5 if np.isfinite(v) else 9)
    ax.set_xticks(range(table.shape[1]), table.columns)
    ax.set_yticks(range(table.shape[0]), table.index, color=INK)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.set_xticks(np.arange(.5, table.shape[1]-1), minor=True)
    ax.set_yticks(np.arange(.5, table.shape[0]-1), minor=True)
    ax.grid(which="minor", color=BACK, lw=2)
    ax.tick_params(which="minor", length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.text(.02, 1-.47/size[1], sub, fontsize=10, color=SOFT, va="top")
    save(fig, where, title, note)


def periods(date, where):
    """The six relationships on one date and on the most similar earlier date."""
    w = matrix()
    t = w.index.get_loc(date) if date else len(w)-1
    (i,), d = similar(w, t, 1)
    v = w.iloc[[t, i]].iloc[:, ::-1]
    say = lambda s: f"{pd.Timestamp(s):%B} {pd.Timestamp(s).day}, {s[:4]}"
    fig, ax = plt.subplots(figsize=(9, 4.4))
    fig.subplots_adjust(left=.26, right=.95, top=.76, bottom=.19)
    ax.axvline(0, color="#64748b", lw=1)
    for k in range(6):
        ax.axhline(k, color="#e2e8f0", lw=1, zorder=0)
        ax.plot(v.iloc[:, k], [k, k], color="#94a3b8", lw=3, zorder=1)
    ax.scatter(v.iloc[0], range(6), s=110, color=UP, zorder=3, edgecolor=BACK, lw=1.5, label=say(w.index[t]))
    ax.scatter(v.iloc[1], range(6), s=110, facecolor=BACK, edgecolor=DOWN, lw=2.4, zorder=2, label=say(w.index[i]))
    ax.set_yticks(range(6), [both(a, b) for a, b in PAIRS[::-1]], color=INK)
    ax.set_xlim(-.8, .8)
    ax.set_ylim(-.6, 5.6)
    ax.set_xticks([-.7, 0, .7], ["more opposite", "no relation", "more together"])
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.legend(loc="upper left", bbox_to_anchor=(.01, 1-.37/4.4), ncol=2, frameon=False, handletextpad=.2)
    save(fig, where, f"{say(w.index[t])} looked most like {say(w.index[i])}", f"Aurspire alignment of six pairs. Average difference {d[i]:.2f}; a typical earlier date has {np.median(d):.2f}. Not a forecast.")


def main():
    y = load("annual_correlations.csv")
    y["pair"] = [both(a, b) for a, b in zip(y.symbol_a, y.symbol_b)]
    table = y.pivot(index="pair", columns="year", values="correlation").loc[[both(a, b) for a, b in PAIRS]]
    last = y.end_date.max()
    grid(table, "relationships/all-pairs.png", "How the relationship of each pair changed, year by year", "Correlation of daily returns. Green: together. Orange: opposite.",
         NOTE.format(f"{y.start_date.min()} to {last}")+f" {last[:4]} is not complete.", .7, lambda v: f"{v:.2f}".replace("-", "−"), (10, 4.2))
    for a, b, where, title in (
            ("BTC-USD", "SPY", "01-bitcoin-and-us-stocks/chart.png", "Bitcoin started to move with US stocks in March 2020"),
            ("BTC-USD", "GLD", "02-bitcoin-and-gold/chart.png", "Bitcoin and gold: almost no relation in most years"),
            ("GLD", "UUP", "03-gold-and-the-us-dollar/chart.png", "Gold and the US dollar moved in opposite directions every year"),
            ("BTC-USD", "UUP", "relationships/bitcoin-and-the-us-dollar.png", "Bitcoin and the US dollar: clearly opposite only in 2022"),
            ("SPY", "GLD", "relationships/us-stocks-and-gold.png", "US stocks and gold: opposite before 2020, often together since"),
            ("SPY", "UUP", "relationships/us-stocks-and-the-us-dollar.png", "US stocks and the US dollar: opposite in most recent years")):
        history(a, b, where, title)
    f = load("historical_drawdowns.csv")
    index = [f"{pd.Timestamp(a):%b %Y} to {pd.Timestamp(b):%b %Y}" for a, b in zip(f.peak_date, f.trough_date)]
    moves = f[["SPY_return", "BTC_return", "GLD_return", "UUP_return"]].set_axis(["US stocks", "Bitcoin", "Gold", "US dollar"], axis=1).set_axis(index)
    grid(moves, "04-seven-declines/chart.png", "What four assets did in the seven declines of US stocks", "Change from the highest to the lowest close of SPY. Green: up. Orange: down.",
         "Declines of 10% or more since 2015. Closes without dividends. Seven cases are too few for a rule.", 45, lambda v: f"{v:+.0f}%".replace("-", "−"), (9, 5))
    link = pd.DataFrame({f"{NAME[k]}\n{n}": f[f"SPY_{k.split('-')[0]}_correlation_{c}"].to_numpy() for k in ("BTC-USD", "GLD", "UUP") for n, c in (("year before", "year_before"), ("in the decline", "during"))}, index)
    grid(link, "05-diversification/chart.png", "Did the relation to US stocks change during the decline?", "Correlation of daily returns with SPY. Green: together. Orange: opposite.",
         "Declines of 10% or more since 2015. They have 23 to 195 sessions, so the short ones are less certain.", .7, lambda v: f"{v:.2f}".replace("-", "−"), (10, 5.2))
    periods(None, "06-similar-periods/latest.png")
    periods("2022-10-12", "06-similar-periods/2022-10-12.png")


if __name__ == "__main__":
    (HERE/"relationships").mkdir(exist_ok=True)
    main()
