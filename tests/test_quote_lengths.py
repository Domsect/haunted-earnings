import unittest

from scripts.quote_lengths import quote_summary


class QuoteLengthTests(unittest.TestCase):
    def test_unicode_code_points_and_whitespace(self):
        data = {"tickers": [{"findings": [
            {"quote": "界🙂"}, {"quote": "e\u0301 "}, {"quote": "abcd"}
        ]}]}
        self.assertEqual(quote_summary(data), "3 quotes: median 3 characters, range 2–4 characters")

    def test_even_sample_across_tickers(self):
        data = {"tickers": [
            {"findings": [{"quote": "abcdef"}, {"quote": "ab"}, {"quote": "ab"}]},
            {"findings": [{"quote": "abc"}]},
        ]}
        self.assertEqual(quote_summary(data), "4 quotes: median 2.5 characters, range 2–6 characters")

    def test_empty_sample(self):
        self.assertEqual(quote_summary({"tickers": []}), "No display quotes.")
