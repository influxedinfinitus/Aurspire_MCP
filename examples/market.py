"""Read the datasets in data/. The other scripts use these functions. No script here needs a network or an account."""
from pathlib import Path
import sys

import pandas as pd

DATA = Path(__file__).resolve().parent.parent/"data"
SYMBOLS = ["BTC-USD", "SPY", "GLD", "UUP"]
PAIRS = [("BTC-USD", "SPY"), ("BTC-USD", "GLD"), ("BTC-USD", "UUP"), ("SPY", "GLD"), ("SPY", "UUP"), ("GLD", "UUP")]
LABELS = {"more_aligned_than_usual": "closer than usual", "less_aligned_than_usual": "less close or more opposite than usual",
          "usual": "usual", "too_early_to_compare": "too early to compare"}
CALCULATED = "Period calculated later from past prices (reconstructed)."


def load(name):
    path = DATA/name
    if not path.exists():
        sys.exit(f"The file {path} is missing. Download the complete repository.")
    return pd.read_csv(path)


def pair(a, b):
    """Return the two symbols in the order of the files."""
    a, b = a.upper(), b.upper()
    for s in (a, b):
        if s not in SYMBOLS:
            sys.exit(f"{s} is not in this dataset. Use two of these: {', '.join(SYMBOLS)}.")
    if a == b:
        sys.exit("Give two different symbols.")
    return (a, b) if (a, b) in PAIRS else (b, a)


def of(table, a, b):
    return table[(table.symbol_a == a) & (table.symbol_b == b)].reset_index(drop=True)


def day(text):
    """Check a date and return it as YYYY-MM-DD."""
    try:
        return pd.Timestamp(text).strftime("%Y-%m-%d")
    except ValueError:
        sys.exit(f"{text!r} is not a date. Use this form: 2025-04-08.")


def session(sessions, text):
    """The session of this date, or the last session before it."""
    want, sessions = day(text), sorted(sessions)
    if not sessions[0] <= want <= sessions[-1]:
        sys.exit(f"There is no data for {want}. The data starts on {sessions[0]} and ends on {sessions[-1]}.")
    found = [s for s in sessions if s <= want][-1]
    if found != want:
        print(f"{want} was not a US trading day. This is the session before it: {found}.")
    return found


def matrix(column="alignment"):
    """One row for each session that has all six pairs, and one column for each pair."""
    h = load("relationship_history.csv")
    h["pair"] = h.symbol_a+" / "+h.symbol_b
    return h.pivot(index="session", columns="pair", values=column)[[f"{a} / {b}" for a, b in PAIRS]].dropna()


def show(table):
    print(table.to_string(index=False, na_rep="-"))
