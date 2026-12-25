# Haunted Earnings — Kiroween 2026 Costume Contest

A Halloween-themed interactive dashboard for SEC 10-Q quarter-over-quarter
diffs. 449 quote-verified findings across 20 tickers, each with its verbatim
source quote, accession, and character offset. Static site — no backend, no
login, no API keys.

Live demo: https://homxh.github.io/haunted-earnings/

## Quick start

Built with Kiro. It is a static site with no build step: open `index.html` in
a browser, or serve the repo root with any static file server.

## What's in here

| Path | What it is |
| --- | --- |
| `data/findings.json` | Display dataset: 20 tickers, 449 findings (399 KB) |
| `data/DATA-README.md` | Provenance, coverage, categories, data rules |
| `.kiro/specs/haunted-earnings/requirements.md` | EARS-style requirements (6 requirements) |
| `.kiro/specs/haunted-earnings/design.md` | Architecture, data model, visual design, testing |
| `.kiro/specs/haunted-earnings/tasks.md` | Implementation plan, 8 sections, checkboxed |
| `.kiro/steering/product.md` | Product + data-integrity steering for Kiro |

## Search disclosure quotes offline

From the repo root, run this Python 3 standard-library example:

```sh
python3 scripts/search_quotes.py "Shanghai's employees"
python3 scripts/search_quotes.py '%'
```

The script loads ticker symbols and verbatim quotes from `data/findings.json`
into an in-memory SQLite table and prints matches in dataset order.
`WHERE instr(quote, ?) > 0` looks for a case-sensitive substring in the quote
only. The argument is bound as text, so apostrophes, `%` and `_` are literal.
No matches produce no output.

Footnote-diff data for research use — not investment advice.
