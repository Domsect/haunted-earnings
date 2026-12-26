"""Show how much of the display dataset comes from the five largest contributors."""

import json
from collections import Counter
from pathlib import Path


def concentration(tickers, limit=5):
    counts = Counter()
    for issuer in tickers:
        counts[issuer["ticker"]] += len(issuer["findings"])

    total = sum(counts.values())
    if not total:
        return "No displayed findings."

    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    lines = [f"Displayed findings: {total}", "Ticker\tFindings\tShare\tCumulative"]
    cumulative = 0
    for ticker, count in ranked[:limit]:
        cumulative += count
        lines.append(f"{ticker}\t{count}\t{count / total:.2%}\t{cumulative / total:.2%}")
    return "\n".join(lines)


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "data" / "findings.json"
    print(concentration(json.loads(path.read_text(encoding="utf-8"))["tickers"]))
