import unittest

from scripts.issuer_concentration import concentration


def issuer(ticker, count):
    return {"ticker": ticker, "findings": [{} for _ in range(count)]}


class ConcentrationTests(unittest.TestCase):
    def test_tie_at_cutoff_uses_ticker_not_input_order(self):
        rows = [issuer("Z", 2), issuer("A", 2)]
        for order in (rows, rows[::-1]):
            report = concentration(order, limit=1)
            self.assertEqual(report.splitlines()[2:], ["A\t2\t50.00%\t50.00%"])

    def test_shares_include_unlisted_findings_not_scored_counts(self):
        rows = [issuer("A", 1), issuer("B", 2), issuer("C", 3)]
        rows[0]["findings_scored"] = 100
        report = concentration(rows, limit=2)
        self.assertEqual(report.splitlines()[2:], [
            "C\t3\t50.00%\t50.00%",
            "B\t2\t33.33%\t83.33%",
        ])

    def test_zero_denominator(self):
        self.assertEqual(concentration([issuer("A", 0)]), "No displayed findings.")
