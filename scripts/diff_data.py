#!/usr/bin/env python3
"""Compare two local findings or removed snapshots by source location and claims."""
import argparse
import json
from collections import Counter
from pathlib import Path


def identities(snapshot):
    return Counter(
        (group["ticker"], row["accession"], row["char_offset"], tuple(sorted(row["claim_ids"])))
        for group in snapshot["tickers"]
        for row in group["findings"]
    )


def records(delta):
    return [
        dict(ticker=ticker, accession=accession, char_offset=offset, claim_ids=list(claims))
        for ticker, accession, offset, claims in sorted(delta.elements())
    ]


def diff(before, after):
    old = identities(before)
    new = identities(after)
    return {"added": records(new - old), "removed": records(old - new)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        before = json.loads(args.before.read_text(encoding="utf-8"))
        after = json.loads(args.after.read_text(encoding="utf-8"))
        result = diff(before, after)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(f"cannot compare snapshots: {error}")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
