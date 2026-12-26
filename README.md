# Haunted Earnings — Kiroween 2026 Costume Contest

A Halloween-themed interactive dashboard for SEC 10-Q quarter-over-quarter
diffs. 449 quote-verified findings across 20 tickers, each with its verbatim
source quote, accession, and character offset. Static site — no backend, no
login, no API keys.

Live demo: https://homxh.github.io/haunted-earnings/

## Quick start

Built with Kiro. It is a static site with no build step: open `index.html` in
a browser, or serve the repo root with any static file server.

## Filing date vs. reporting period end

The **reporting period end** is the last day covered by the report. The
**filing date** is when the report was filed, not when the period ended or
when the filing was due. Reporting lag is **filing date − period end** in
calendar days, including weekends and holidays. For example, a synthetic
report for the period ending 2025-12-31 filed on 2026-02-06 has a 37-day lag.
A same-day filing is 0 days; a negative result flags date inputs to review.

Run `python3 scripts/reporting_lag.py` for synthetic examples. The display
dataset does not provide both date fields, so the example does not use it.
Run the offline tests with `python3 -B -m unittest discover -s tests -v`.

## What's in here

| Path | What it is |
| --- | --- |
| `data/findings.json` | Display dataset: 20 tickers, 449 findings (399 KB) |
| `data/DATA-README.md` | Provenance, coverage, categories, data rules |
| `.kiro/specs/haunted-earnings/requirements.md` | EARS-style requirements (6 requirements) |
| `.kiro/specs/haunted-earnings/design.md` | Architecture, data model, visual design, testing |
| `.kiro/specs/haunted-earnings/tasks.md` | Implementation plan, 8 sections, checkboxed |
| `.kiro/steering/product.md` | Product + data-integrity steering for Kiro |

Footnote-diff data for research use — not investment advice.
