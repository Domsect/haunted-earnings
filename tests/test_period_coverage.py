import json
import tempfile
import unittest
from pathlib import Path

from scripts.period_coverage import report


class PeriodCoverageTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def dataset(self, name, period, counts, removed=None):
        directory = self.root / name
        directory.mkdir()

        def write(filename, meta, sizes):
            tickers = [{"findings": [{}] * size} for size in sizes]
            data = {"meta": meta, "tickers": tickers}
            (directory / filename).write_text(json.dumps(data), encoding="utf-8")

        write("findings.json", {"coverage": period + " 10-Q vs prior-quarter"}, counts)
        if removed:
            note = f"prior-quarter disclosures that vanished in {removed}."
            write("removed.json", {"note": note}, [4])
        return directory

    def test_gap_is_not_an_observed_empty_set(self):
        late = self.dataset("late", "Q2 2026", [0])
        early = self.dataset("early", "Q4 2025", [2, 1])
        self.assertEqual(report([late, early]).splitlines()[1:-1], [
            "Q4 2025\t3\tunknown",
            "Q1 2026\tunknown\tunknown",
            "Q2 2026\t0\tunknown",
        ])

    def test_removed_is_separate_and_rolls_back_across_year(self):
        first = self.dataset("first", "Q4 2025", [1])
        second = self.dataset("second", "Q1 2026", [2], "Q1 2026")
        self.assertEqual(report([first, second]).splitlines()[1:-1], [
            "Q4 2025\t1\t4",
            "Q1 2026\t2\tunknown",
        ])

    def test_ambiguous_inputs_are_not_counted(self):
        data = self.dataset("first", "Q2 2026", [2])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            report([data, data])
        with self.assertRaisesRegex(ValueError, "expected Qn"):
            report([self.dataset("bad", "Q5 2026", [1])])
        with self.assertRaisesRegex(ValueError, "prior-quarter"):
            report([self.dataset("mixed", "Q2 2026", [1], "Q1 2026")])
