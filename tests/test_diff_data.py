import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts import diff_data


def finding(offset, *claims):
    return {"accession": "filing", "char_offset": offset, "claim_ids": list(claims)}


def snapshot(*rows):
    return {"tickers": [{"ticker": "ABC", "findings": rows}]}


class DiffTest(unittest.TestCase):
    def test_ignores_row_order_claim_order_and_text_edits(self):
        before = snapshot(finding(1, "b", "a"), finding(2, "b"))
        after = snapshot(finding(2, "b"), dict(finding(1, "a", "b"), finding="edited"))
        self.assertEqual(diff_data.diff(before, after), {"added": [], "removed": []})

    def test_shared_offset_and_duplicate_occurrences(self):
        a, b = finding(1, "a"), finding(1, "b")
        self.assertEqual(
            diff_data.diff(snapshot(a, a), snapshot(a, b)),
            {"added": [dict(b, ticker="ABC")], "removed": [dict(a, ticker="ABC")]},
        )

    def test_cli_reports_sorted_additions_and_removal(self):
        a, b, c = (finding(i, "a") for i in range(3))
        with tempfile.TemporaryDirectory() as folder:
            old, new = Path(folder) / "old.json", Path(folder) / "new.json"
            old.write_text(json.dumps(snapshot(b)), encoding="utf-8")
            new.write_text(json.dumps(snapshot(c, a)), encoding="utf-8")
            output = subprocess.check_output(
                [sys.executable, diff_data.__file__, old, new], cwd=folder
            )
        self.assertEqual(json.loads(output), {
            "added": [dict(a, ticker="ABC"), dict(c, ticker="ABC")],
            "removed": [dict(b, ticker="ABC")],
        })
