"""Run the consumer guide's worked example directly from Markdown."""

import doctest
import unittest
from pathlib import Path


class DataGuideTest(unittest.TestCase):
    def test_disclosure_counts(self):
        guide = Path(__file__).resolve().parents[1] / "data" / "DATA-README.md"
        result = doctest.testfile(str(guide), module_relative=False, encoding="utf-8")
        self.assertGreater(result.attempted, 0)
        self.assertEqual(result.failed, 0)
