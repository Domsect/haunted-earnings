"""Count disclosure rows by filing accession in one local dataset."""

import argparse
import json
from collections import Counter
from pathlib import Path


def filing_counts(data):
    counts = Counter()
    for ticker in data["tickers"]:
        for finding in ticker["findings"]:
            accession = finding["accession"]
            if not isinstance(accession, str) or not accession.strip():
                raise ValueError("expected a non-empty filing accession")
            counts[accession] += 1
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.dataset.read_text(encoding="utf-8"))
        print(json.dumps(filing_counts(data), sort_keys=True, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
