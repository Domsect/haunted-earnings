import csv
import io
import unittest

from scripts.export_disclosures import export


def rows(tickers):
    output = io.StringIO(newline="")
    export({"tickers": tickers}, output)
    output.seek(0)
    return list(csv.reader(output, strict=True))


class DisclosureExportTests(unittest.TestCase):
    def test_quoted_text_round_trips_in_one_row(self):
        finding = {
            "quote": '“Sales” rose, then "fell"\r\nby €2.',
            "accession": "000123-26-001",
            "char_offset": 0,
            "section": "notes",
            "category": "leases",
            "finding": "Rent, net\nof fees",
            "claim_ids": ["a", "b"],
        }
        self.assertEqual(rows([{"ticker": "ABC", "findings": [finding]}]), [
            ["ticker", "category", "section", "finding", "quote", "accession", "char_offset"],
            ["ABC", "leases", "notes", finding["finding"], finding["quote"], "000123-26-001", "0"],
        ])

    def test_rows_stay_aligned_across_tickers(self):
        first = dict(category="debt", section="notes", finding="A", quote="one",
                     accession="001", char_offset=7)
        second = dict(first, finding="B", quote="two", char_offset=8)
        third = dict(first, finding="C", quote="three", accession="002", char_offset=1)
        result = rows([
            {"ticker": "Z", "findings": [first, second]},
            {"ticker": "EMPTY", "findings": []},
            {"ticker": "A", "findings": [third]},
        ])
        self.assertEqual(result[1:], [
            ["Z", "debt", "notes", "A", "one", "001", "7"],
            ["Z", "debt", "notes", "B", "two", "001", "8"],
            ["A", "debt", "notes", "C", "three", "002", "1"],
        ])
