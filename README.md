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

## Offline period coverage

Run `python3 scripts/period_coverage.py` for the bundled data, or pass one
directory per reporting quarter. Each needs a `findings.json` with a
`Qn YYYY` prefix in `meta.coverage`. A matching `removed.json` is optional;
its note must identify prior-quarter disclosures that vanished in that quarter.

The report counts finding rows, not all disclosures. It lists every quarter
between the earliest and latest covered periods. Removed rows belong to the
previous quarter and are only a subset of it. Don't add the columns together.
Missing sides show as `unknown`; only an observed empty set gets a zero.

Footnote-diff data for research use — not investment advice.
