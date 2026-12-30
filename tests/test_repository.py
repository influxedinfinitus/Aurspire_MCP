"""Check the data, the links and all published commands. python -m unittest tests.test_repository"""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT/"examples"))
import find_similar_periods as similar  # noqa: E402
from market import PAIRS, SYMBOLS, load, matrix  # noqa: E402

PAGES = [p for p in ROOT.rglob("*.md") if ".venv" not in p.parts]
NEEDS_NETWORK = "check_with_prices.py"


def run(args, cwd=ROOT):
    return subprocess.run([sys.executable, *args], cwd=cwd, capture_output=True, text=True, timeout=120)


class Data(unittest.TestCase):
    def test_all_pairs_and_coverage(self):
        h, m = load("relationship_history.csv"), json.loads((ROOT/"data/manifest.json").read_text())
        self.assertEqual(set(zip(h.symbol_a, h.symbol_b)), set(PAIRS))
        self.assertFalse(h.duplicated(["session", "symbol_a", "symbol_b"]).any())
        self.assertEqual(h.session.max(), m["data_through"])
        days = load("rolling_correlations.csv").session
        for (a, b), g in h.groupby(["symbol_a", "symbol_b"]):
            self.assertEqual(list(g.session), [d for d in days if g.session.min() <= d <= g.session.max()], (a, b))
        for name, x in m["files"].items():
            f = load(name)
            self.assertEqual((len(f), list(f.columns)), (x["rows"], x["columns"]))
        self.assertEqual(set(m["files"]), {p.name for p in (ROOT/"data").glob("*.csv")})

    def test_each_column_has_information(self):
        for p in (ROOT/"data").glob("*.csv"):
            f = pd.read_csv(p)
            self.assertEqual([c for c in f if f[c].nunique(dropna=False) == 1 and c != "last_available_date"], [], p.name)

    def test_values_agree_with_their_labels(self):
        h = load("relationship_history.csv")
        self.assertTrue(h.alignment.between(-1, 1).all())
        want = np.select([h.rarity.isna(), h.rarity >= .95, h.rarity <= .05], ["too_early_to_compare", "more_aligned_than_usual", "less_aligned_than_usual"], "usual")
        self.assertTrue((h.classification == want).all())
        unusual = h.classification.isin(["more_aligned_than_usual", "less_aligned_than_usual"])
        self.assertTrue((h.since.notna() == unusual).all())
        self.assertTrue((h.since[unusual] <= h.session[unusual]).all())
        self.assertTrue(((h.alignment-h.usual_alignment-h.alignment_difference).dropna().abs() < .006).all())

    def test_events_agree_with_the_days(self):
        h, e = load("relationship_history.csv"), load("relationship_events.csv")
        key = ["symbol_a", "symbol_b", "classification", "since"]
        days = h[h.since.notna()].groupby(key).session.agg(["max", "size"]).reset_index()
        both = e.merge(days, left_on=["symbol_a", "symbol_b", "classification", "start_date"], right_on=key)
        self.assertEqual((len(both), len(days)), (len(e), len(e)))
        self.assertTrue((both.end_date == both["max"]).all() and (both.unusual_sessions == both["size"]).all())

    def test_no_prices_secrets_or_other_assets(self):
        names = set()
        for p in (ROOT/"data").glob("*.csv"):
            f = pd.read_csv(p)
            names |= set(f.columns)
            for c in {"symbol", "symbol_a", "symbol_b"} & set(f.columns):
                self.assertLessEqual(set(f[c]), set(SYMBOLS), p.name)
        self.assertFalse({c for c in names if re.search("price|close$|volume|user|email|key", c)})
        for p in ROOT.rglob("*"):
            if p.is_file() and p.suffix in {".py", ".md", ".json", ".csv", ".txt"} and ".venv" not in p.parts and p != Path(__file__).resolve():
                self.assertIsNone(re.search(r"eyJ[A-Za-z0-9_-]{20,}|sk_(live|test)_|sb_secret|service_role\W|BEGIN [A-Z ]*PRIVATE", p.read_text()), p)


class Search(unittest.TestCase):
    def test_uses_earlier_days_only(self):
        w = matrix()
        for t in (800, 1500, 2300):
            found, d = similar.similar(w, t)
            self.assertLessEqual(max(found), t-similar.BEFORE-1)
            self.assertTrue(all(abs(a-b) >= similar.APART for a in found for b in found if a != b))
            changed = w.copy()
            changed.iloc[t+1:] = 9.
            changed.iloc[t-similar.BEFORE:t] = 9.
            again, e = similar.similar(changed, t)
            self.assertEqual(found, again)
            np.testing.assert_array_equal(d, e)
            self.assertEqual(found[0], int(np.argmin(d)))


class Pages(unittest.TestCase):
    def test_links(self):
        for page in PAGES:
            text = page.read_text()
            for link in re.findall(r"\]\(([^)\s]+)\)", text):
                if link.startswith("http"):
                    continue
                path, _, part = link.partition("#")
                target = (page.parent/path).resolve() if path else page
                self.assertTrue(target.exists(), f"{page}: {link}")
                if part:
                    heads = [re.sub(r"[^\w\- ]", "", h.lower()).strip().replace(" ", "-") for h in re.findall(r"^#+ (.+)$", target.read_text(), re.M)]
                    self.assertIn(part, heads, f"{page}: {link}")

    def test_commands(self):
        """Run each command in a copy without the private folder. If the page shows a result, it must be the real result."""
        jobs = {}
        for page in PAGES:
            for command, _, shown in re.findall(r"```bash\npython (.+?)\n```(\s*```text\n(.*?)\n```)?", page.read_text(), re.S):
                if NEEDS_NETWORK not in command:
                    jobs.setdefault(command, set()).update({shown} if shown else set())
        self.assertGreater(len(jobs), 10)
        with tempfile.TemporaryDirectory() as d:
            copy = Path(d)/"copy"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", ".venv", "private", "__pycache__"))
            with ThreadPoolExecutor(4) as pool:
                for (command, shown), r in zip(jobs.items(), pool.map(lambda c: run(c.split(), copy), jobs)):
                    self.assertEqual(r.returncode, 0, command+r.stderr)
                    for text in shown:
                        self.assertEqual(r.stdout.strip(), text, command)

    def test_error_messages(self):
        for command, message in {"compare_assets.py BTC-USD TSLA": "TSLA is not in this dataset", "compare_assets.py SPY SPY": "two different symbols", "relationship_matrix.py --date 2010-01-01": "The data starts on",
                                 "relationship_matrix.py --date hello": "is not a date", "relationship_history.py SPY GLD --days 0": "must be 1 or more", "find_similar_periods.py --date 2016-01-04": "Use a date from",
                                 "relationship_history.py SPY GLD --start 2030-01-01": "There is no data"}.items():
            r = run(["examples/"+command.split()[0], *command.split()[1:]])
            self.assertNotEqual(r.returncode, 0, command)
            self.assertIn(message, r.stderr, command)
            self.assertNotIn("Traceback", r.stderr)

    def test_readme_gives_value_first(self):
        text = (ROOT/"README.md").read_text()
        self.assertTrue(text.startswith("# Aurspire — Market Behavior Research\n\n**When has the market looked like this before?**"))
        self.assertLess(text.index("](research/"), text.index("pip install"))
        self.assertGreater(text.index("https://www.aurspire.com"), text.index("## 7. Live research"))


if __name__ == "__main__":
    unittest.main()
