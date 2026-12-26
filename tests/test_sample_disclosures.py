import unittest

from scripts.sample_disclosures import sample_disclosures


def group(ticker, quotes):
    return {
        "ticker": ticker,
        "findings": [
            {"accession": "test", "char_offset": 12, "finding": "Change", "quote": q}
            for q in quotes
        ],
    }


class SamplingTests(unittest.TestCase):
    def test_reordering_tickers_and_tied_findings_preserves_sample(self):
        data = {"tickers": [group("A", "abc"), group("B", "def")]}
        reordered = {"tickers": [group("B", "fed"), group("A", "cba")]}
        sample = sample_disclosures(data, size=3, seed=7)
        self.assertEqual(sample, sample_disclosures(reordered, size=3, seed=7))
        self.assertEqual(len(set(sample)), 3)
        self.assertNotEqual(sample, sample_disclosures(data, size=3, seed=8))

    def test_small_and_empty_inputs(self):
        data = {"tickers": [group("A", ["Café"])]}
        self.assertEqual(sample_disclosures(data), [("A", "test", 12, "Change", "Café")])
        self.assertEqual(sample_disclosures(data, size=0), [])
        self.assertEqual(sample_disclosures({"tickers": []}), [])
        with self.assertRaises(ValueError):
            sample_disclosures(data, size=-1)
