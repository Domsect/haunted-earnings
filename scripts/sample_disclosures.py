"""Print a repeatable sample of current disclosures for manual review."""
import json
import random
import sys
from pathlib import Path

FINDINGS = Path(__file__).resolve().parent.parent / "data" / "findings.json"


def sample_disclosures(data, size=5, seed=42):
    if size < 0:
        raise ValueError("size must be non-negative")
    rows = sorted(
        (group["ticker"], item["accession"], item["char_offset"],
         item["finding"], item["quote"])
        for group in data["tickers"]
        for item in group["findings"]
    )
    return random.Random(seed).sample(rows, min(size, len(rows)))


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    data = json.loads(FINDINGS.read_text(encoding="utf-8"))
    for ticker, accession, offset, finding, quote in sample_disclosures(data):
        print(f"{ticker} | {accession} | offset {offset}\n{finding}\nQuote: {quote}\n")
