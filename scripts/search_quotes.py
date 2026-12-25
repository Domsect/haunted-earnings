"""Search local disclosure quotes with SQLite."""

import argparse
import json
import sqlite3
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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text", help="literal, case-sensitive substring")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1] / "data" / "findings.json"
    for ticker, quote in search_quotes(json.loads(path.read_text(encoding="utf-8")), args.text):
        print(f"{ticker}: {quote}")
