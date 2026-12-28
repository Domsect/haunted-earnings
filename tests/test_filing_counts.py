import unittest

from scripts.filing_counts import filing_counts


class FilingCountsTests(unittest.TestCase):
    def test_counts_rows_by_accession_not_ticker_or_claim(self):
        first = "0000000001-26-000001"
        second = "0000000001-26-000002"
        data = {"tickers": [
            {"ticker": "AAA", "findings": [
                {"accession": first, "claim_ids": ["a", "b"]},
                {"accession": second, "claim_ids": ["c"]},
                {"accession": first, "claim_ids": ["d"]},
            ]},
            {"ticker": "BBB", "findings": [
                {"accession": first, "claim_ids": ["e"]},
            ]},
        ]}
        self.assertEqual(filing_counts(data), {first: 3, second: 1})

    def test_no_findings(self):
        self.assertEqual(filing_counts({"tickers": [{"findings": []}]}), {})

    def test_invalid_accession_does_not_create_a_filing(self):
        for accession in (None, 123, "  "):
            with self.subTest(accession=accession), self.assertRaises(ValueError):
                filing_counts({"tickers": [{"findings": [{"accession": accession}]}]})
