#!/usr/bin/env python3
"""Write one CSV row per disclosure from a local findings or removed dataset."""
import argparse
import csv
import json
import sys
from pathlib import Path

DEFAULT = Path(__file__).resolve().parent.parent / "data" / "findings.json"
FIELDS = ("category", "section", "finding", "quote", "accession", "char_offset")


def export(data, output):
    writer = csv.writer(output)
    writer.writerow(("ticker", *FIELDS))
    for group in data["tickers"]:
        for finding in group["findings"]:
            writer.writerow([group["ticker"], *(finding[key] for key in FIELDS)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", nargs="?", type=Path, default=DEFAULT,
                        help="input JSON (default: data/findings.json)")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", newline="")
    export(json.loads(args.dataset.read_text(encoding="utf-8")), sys.stdout)
