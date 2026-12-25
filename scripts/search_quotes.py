"""Search local disclosure quotes with SQLite."""

import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path


def search_quotes(data, text):
    rows = (
        (company["ticker"], finding["quote"])
        for company in data["tickers"]
        for finding in company["findings"]
    )
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE disclosures (ticker TEXT, quote TEXT)")
        db.executemany("INSERT INTO disclosures VALUES (?, ?)", rows)
        return db.execute(
            "SELECT ticker, quote FROM disclosures WHERE instr(quote, ?) > 0 ORDER BY rowid",
            (text,),
        ).fetchall()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 scripts/search_quotes.py TEXT")
    path = Path(__file__).resolve().parents[1] / "data" / "findings.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for ticker, quote in search_quotes(data, sys.argv[1]):
        print(f"{ticker}: {quote}")
