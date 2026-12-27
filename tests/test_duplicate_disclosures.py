import unittest

from scripts.validate_data import validate, validate_removed


def disclosure(**changes):
    row = dict(finding="Lease renewed", category="leases", quote="We renewed the lease.",
               accession="filing-A", char_offset=0, claim_ids=["A", "B"],
               numbers_covered=[], closest_current=None)
    return {**row, **changes}


def snapshot(*groups):
    tickers = [
        dict(ticker=symbol, findings=rows, display_count=len(rows), removed_count=len(rows))
        for symbol, rows in groups
    ]
    total = sum(len(t["findings"]) for t in tickers)
    meta = dict(display_tickers=len(tickers), display_findings=total,
                removed_findings=total, no_counterpart=total)
    return dict(tickers=tickers, meta=meta)


class DuplicateDisclosures(unittest.TestCase):
    def test_repeat_with_consistent_counts(self):
        data = snapshot(("ABC", [disclosure(), disclosure()]))
        self.assertEqual(validate(data), ["ABC A,B: duplicate disclosure at filing-A:0"])
        self.assertEqual(validate_removed(data), [
            "ABC A,B (removed): duplicate disclosure at filing-A:0"
        ])

    def test_claim_order_and_separate_ticker_blocks_do_not_hide_repeat(self):
        data = snapshot(("ABC", [disclosure()]),
                        ("ABC", [disclosure(claim_ids=["B", "A"])]))
        for check in (validate, validate_removed):
            with self.subTest(check=check.__name__):
                errors = check(data)
                self.assertEqual(len(errors), 1)
                self.assertIn("duplicate disclosure", errors[0])

    def test_shared_source_or_claims_alone_are_not_duplicates(self):
        data = snapshot(("ABC", [
            disclosure(), disclosure(accession="filing-B"),
            disclosure(char_offset=1), disclosure(claim_ids=["C"]),
        ]), ("XYZ", [disclosure()]))
        self.assertEqual(validate(data), [])
        self.assertEqual(validate_removed(data), [])
