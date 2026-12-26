#!/usr/bin/env python3
"""Summarize the lengths of display quotes offline."""
import json
from pathlib import Path
from statistics import median

FINDINGS = Path(__file__).resolve().parent.parent / "data" / "findings.json"


def quote_summary(data):
    lengths = [
        len(finding["quote"])
        for ticker in data["tickers"]
        for finding in ticker["findings"]
    ]
    if not lengths:
        return "No display quotes."
    return (
        f"{len(lengths)} quotes: median {median(lengths)} characters, "
        f"range {min(lengths)}–{max(lengths)} characters"
    )


if __name__ == "__main__":
    print(quote_summary(json.loads(FINDINGS.read_text(encoding="utf-8"))))
