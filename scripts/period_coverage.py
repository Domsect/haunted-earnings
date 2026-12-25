"""Report quarterly coverage of local disclosure datasets, not filing totals.

Usage: python3 scripts/period_coverage.py [data-directory ...]
Each directory contains findings.json and optionally its matching removed.json.
"""
import argparse
import json
import re
from pathlib import Path


def quarter(label):
    match = re.match(r"Q([1-4]) ([0-9]{4})\b", label)
    if not match:
        raise ValueError(f"expected Qn YYYY coverage, got {label!r}")
    return int(match[2]) * 4 + int(match[1]) - 1


def count_rows(data):
    return sum(len(ticker["findings"]) for ticker in data["tickers"])


def report(directories):
    current = {}
    removed = {}
    for directory in directories:
        data = json.loads((directory / "findings.json").read_text(encoding="utf-8"))
        coverage = data["meta"]["coverage"]
        period = quarter(coverage)
        if period in current:
            raise ValueError(f"duplicate display period: {coverage}")
        current[period] = count_rows(data)

        path = directory / "removed.json"
        if path.exists():
            prior = json.loads(path.read_text(encoding="utf-8"))
            note = prior["meta"]["note"]
            match = re.search(
                r"prior-quarter disclosures? that vanished in (Q[1-4] [0-9]{4})\b", note
            )
            if not match or quarter(match[1]) != period:
                raise ValueError(f"{path}: expected prior-quarter removals for {coverage}")
            removed[period - 1] = count_rows(prior)

    periods = current.keys() | removed.keys()
    lines = ["Period\tDisplay findings\tRemoved (prior side)"]
    for period in range(min(periods), max(periods) + 1):
        year, offset = divmod(period, 4)
        display = current.get(period, "unknown")
        prior = removed.get(period, "unknown")
        lines.append(f"Q{offset + 1} {year}\t{display}\t{prior}")
    lines.append("unknown = no dataset for that side and period, not zero disclosures")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directories", nargs="*", type=Path,
                        default=[Path(__file__).resolve().parents[1] / "data"])
    args = parser.parse_args()
    try:
        print(report(args.directories))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
