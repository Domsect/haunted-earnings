"""Validation should not depend on ticker or disclosure order."""
import random
import unittest

from scripts.validate_data import validate, validate_removed


def make_tickers(count_key):
    tickers = []
    for symbol, count in (("AAA", 2), ("BBB", 3), ("CCC", 4)):
        findings = [
            {
                "finding": f"{symbol} sales rose {i}%",
                "category": "Sales",
                "quote": f"Sales increased by {i}%",
                "accession": f"sample-{symbol}",
                "char_offset": 100 * i,
                "numbers_covered": [f"{i}%"],
                "claim_ids": [f"{symbol}-{i}"],
            }
            for i in range(1, count + 1)
        ]
        tickers.append({"ticker": symbol, count_key: count, "findings": findings})
    return tickers


class DisclosureOrderTests(unittest.TestCase):
    def assert_order_invariant(self, validator, tickers, meta):
        data = {"tickers": tickers, "meta": meta}
        baseline = validator(data)
        self.assertEqual(baseline, [])

        rng = random.Random(1234)
        for trial in range(25):
            with self.subTest(trial=trial):
                rng.shuffle(tickers)
                for ticker in tickers:
                    rng.shuffle(ticker["findings"])
                self.assertEqual(validator(data), baseline)

    def test_current_disclosure_order(self):
        self.assert_order_invariant(
            validate, make_tickers("display_count"),
            {"display_tickers": 3, "display_findings": 9},
        )

    def test_removed_disclosure_order(self):
        tickers = make_tickers("removed_count")
        for ticker in tickers:
            for i, finding in enumerate(ticker["findings"]):
                finding["closest_current"] = None if i == 0 else {"finding": "Sales flat"}
        self.assert_order_invariant(
            validate_removed, tickers,
            {"removed_findings": 9, "no_counterpart": 3},
        )
