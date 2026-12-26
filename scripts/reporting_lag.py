"""Compute calendar-day lag from a reporting period end to a filing date."""

from datetime import date


def reporting_lag_days(period_end: str, filing_date: str) -> int:
    """Subtract two date-only values written as YYYY-MM-DD."""
    return (date.fromisoformat(filing_date) - date.fromisoformat(period_end)).days


if __name__ == "__main__":
    synthetic_records = [
        {"period_end": "2025-12-31", "filing_date": "2026-02-06"},
        {"period_end": "2024-02-28", "filing_date": "2024-03-01"},
    ]
    print("Period end  Filing date  Lag (calendar days)")
    for record in synthetic_records:
        print(f"{record['period_end']}  {record['filing_date']}   {reporting_lag_days(**record)}")
