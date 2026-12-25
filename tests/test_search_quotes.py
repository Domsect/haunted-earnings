import unittest

from scripts.search_quotes import search_quotes


class QuoteSearchTests(unittest.TestCase):
    data = {
        "tickers": [
            {"ticker": "AAA", "findings": [{"quote": "Issuer's rate: 5%."}]},
            {"ticker": "BBB", "findings": [{"quote": "A_B"}, {"quote": "AxB"}]},
        ]
    }

    def test_punctuation(self):
        self.assertEqual(
            search_quotes(self.data, "Issuer's rate:"),
            [("AAA", "Issuer's rate: 5%.")],
        )

    def test_like_wildcards_are_literal(self):
        self.assertEqual(search_quotes(self.data, "%"), [("AAA", "Issuer's rate: 5%.")])
        self.assertEqual(search_quotes(self.data, "A_B"), [("BBB", "A_B")])

    def test_only_case_sensitive_quote_matches(self):
        self.assertEqual(search_quotes(self.data, "AAA"), [])
        self.assertEqual(search_quotes(self.data, "issuer"), [])
