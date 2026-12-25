import unittest

from scripts.source_inventory import inventory


class SourceInventoryTests(unittest.TestCase):
    def test_groups_hosts_and_counts_a_finding_once_per_group(self):
        a = {"source_url": "https://A.example:443/report"}
        b = {"source_url": "https://b.example/report"}
        other = {"source_url": "http://a.example/other"}
        result = inventory({"tickers": [
            {"findings": [{**b, "supporting_quotes": [a, a, other, b]}]},
            {"findings": [a]},
        ]})
        self.assertEqual(result["hosts"], [
            {"host": "a.example", "basis": "explicit", "records": 2,
             "sources": [other["source_url"], a["source_url"]]},
            {"host": "b.example", "basis": "explicit", "records": 1,
             "sources": [b["source_url"]]},
        ])

    def test_distinguishes_inferred_filings_from_explicit_links(self):
        filing = {"accession": "0000000001-26-000002"}
        url = "https://www.sec.gov/example"
        result = inventory({"tickers": [{"findings": [
            {**filing, "supporting_quotes": [filing]},
            filing,
            {**filing, "source_url": url},
            {"accession": "unknown", "quote": url},
        ]}]})
        self.assertEqual(result["unattributed_records"], 1)
        self.assertEqual(result["hosts"], [
            {"host": "www.sec.gov", "basis": "explicit", "records": 1,
             "sources": [url]},
            {"host": "www.sec.gov", "basis": "inferred", "records": 2,
             "sources": [filing["accession"]]},
        ])
