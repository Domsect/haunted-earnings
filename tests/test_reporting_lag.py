import unittest

from scripts.reporting_lag import reporting_lag_days


class ReportingLagTests(unittest.TestCase):
    def test_calendar_day_lag(self):
        cases = [
            ("year boundary", "2025-12-31", "2026-02-06", 37),
            ("leap year", "2024-02-28", "2024-03-01", 2),
            ("common year", "2025-02-28", "2025-03-01", 1),
            ("weekend", "2026-01-02", "2026-01-05", 3),
            ("same day", "2026-01-05", "2026-01-05", 0),
            ("filing before period end", "2026-01-05", "2026-01-04", -1),
        ]
        for label, period_end, filing_date, expected in cases:
            with self.subTest(label=label):
                self.assertEqual(reporting_lag_days(period_end, filing_date), expected)
