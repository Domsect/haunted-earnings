"""Print one current disclosure as a Markdown research note."""

import argparse
import json
from pathlib import Path
from string import punctuation


DATA = Path(__file__).resolve().parents[1] / "data" / "findings.json"
ESCAPES = str.maketrans({char: "\\" + char for char in punctuation})


def inline(value):
    return " ".join(str(value).splitlines()).translate(ESCAPES)


def citation(ticker, finding):
    quote = "\n".join("> " + line.translate(ESCAPES) if line else ">"
                      for line in finding["quote"].splitlines())
    source = (
        f"{inline(ticker)} 10-Q, {inline(finding['section'])}, "
        f"accession {inline(finding['accession'])}, "
        f"character offset {inline(finding['char_offset'])}, "
        f"source: {inline(finding['quote_source'])}"
    )
    if finding["quote_claim_id"]:
        source += f", claim {inline(finding['quote_claim_id'])}"
    return f"**Finding:** {inline(finding['finding'])}\n\n{quote}\n\n— {source}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ticker_index", type=int, help="zero-based ticker position")
    parser.add_argument("finding_index", type=int, help="zero-based finding position")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    group = data["tickers"][args.ticker_index]
    print(citation(group["ticker"], group["findings"][args.finding_index]))


if __name__ == "__main__":
    main()
