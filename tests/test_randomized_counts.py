"""Seeded count consistency checks using only synthetic disclosures."""
import random
import unittest

from scripts.validate_data import validate, validate_removed


def make_tickers(rng, count_key):
    tickers = []
    for i in range(rng.randint(2, 6)):
        count = rng.randint(1, 8)
        findings = [
            dict(finding="Sales grew", category="Sales", quote="Sales rose 5%",
                 accession=f"sample-{i}", char_offset=j, numbers_covered=["5%"],
                 claim_ids=[f"C{i}-{j}"])
            for j in range(count)
        ]
        tickers.append({"ticker": f"T{i}", count_key: count, "findings": findings})
    return tickers


class RandomizedCounts(unittest.TestCase):
    def test_transfer_preserves_total_but_invalidates_both_ticker_counts(self):
        rng = random.Random(1234)
        for case in range(25):
            with self.subTest(case=case):
                tickers = make_tickers(rng, "display_count")
                meta = {"display_tickers": len(tickers),
                        "display_findings": sum(t["display_count"] for t in tickers)}
                data = {"tickers": tickers, "meta": meta}
                self.assertEqual(validate(data), [])

                src, dst = rng.sample(tickers, 2)
                dst["findings"].append(src["findings"].pop())
                self.assertCountEqual(validate(data), [
                    f"{t['ticker']}: display_count {t['display_count']} != {len(t['findings'])} findings"
                    for t in (src, dst)
                ])

    def test_matching_one_removed_disclosure_decreases_ghost_count(self):
        rng = random.Random(5678)
        for case in range(25):
            with self.subTest(case=case):
                tickers = make_tickers(rng, "removed_count")
                rows = [f for t in tickers for f in t["findings"]]
                rng.shuffle(rows)
                ghosts = rng.randint(1, len(rows))
                for i, row in enumerate(rows):
                    row["closest_current"] = None if i < ghosts else {"finding": "Sales flat"}
                meta = {"removed_findings": len(rows), "no_counterpart": ghosts}
                data = {"tickers": tickers, "meta": meta}
                self.assertEqual(validate_removed(data), [])

                rows[0]["closest_current"] = {"finding": "Sales fell"}
                self.assertEqual(validate_removed(data), [
                    f"removed meta: no_counterpart {ghosts} != {ghosts - 1} null closest_current"
                ])
                meta["no_counterpart"] -= 1
                self.assertEqual(validate_removed(data), [])
